"""
STM32F407 <-> ESP32-S3 FOTA Wire-Level Chunk Protocol & CRC-16/CCITT-FALSE Codec
Matches `firmware/include/fota/fota_protocol.h` exact packed layout:
    struct FOTA_ChunkPacket_t {
        uint8_t  chunkIndex;
        uint8_t  payload[128];
        uint16_t crc16;
    } __attribute__((packed));
"""

import struct
from typing import List, Tuple, Dict, Any

FOTA_SYNC_BYTE = 0x7F
FOTA_ACK_BYTE = 0x06
FOTA_NACK_BYTE = 0x15
FOTA_CHUNK_SIZE = 128
FOTA_PACKET_FORMAT = f"<B{FOTA_CHUNK_SIZE}sH"
FOTA_PACKET_SIZE = struct.calcsize(FOTA_PACKET_FORMAT)  # 131 bytes


def crc16_ccitt(data: bytes, init: int = 0xFFFF) -> int:
    """Computes standard CRC-16/CCITT-FALSE (poly 0x1021, init 0xFFFF)."""
    crc = init
    for byte in data:
        crc ^= (byte << 8)
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
    return crc


def encode_chunk(chunk_index: int, payload: bytes) -> bytes:
    """Packs a single FOTA chunk padded with 0xFF (erased NOR Flash value) and appends CRC-16."""
    if len(payload) > FOTA_CHUNK_SIZE:
        raise ValueError(f"Payload exceeds {FOTA_CHUNK_SIZE} bytes")
    padded = payload.ljust(FOTA_CHUNK_SIZE, b"\xFF")
    idx = chunk_index & 0xFF
    header_and_payload = struct.pack(f"<B{FOTA_CHUNK_SIZE}s", idx, padded)
    crc = crc16_ccitt(header_and_payload)
    return struct.pack(FOTA_PACKET_FORMAT, idx, padded, crc)


def decode_chunk(packet: bytes) -> Tuple[bool, int, bytes]:
    """
    Validates and decodes a 131-byte FOTA_ChunkPacket_t.
    Returns (crc_valid, chunk_index, payload_128_bytes).
    """
    if len(packet) != FOTA_PACKET_SIZE:
        return False, -1, b""
    idx, payload, rx_crc = struct.unpack(FOTA_PACKET_FORMAT, packet)
    calc_crc = crc16_ccitt(packet[:-2])
    return (rx_crc == calc_crc), idx, payload


def slice_firmware_image(firmware_bytes: bytes) -> List[bytes]:
    """Slices a binary firmware image into wire-ready 131-byte FOTA packets."""
    packets: List[bytes] = []
    for i in range(0, len(firmware_bytes), FOTA_CHUNK_SIZE):
        chunk = firmware_bytes[i : i + FOTA_CHUNK_SIZE]
        packets.append(encode_chunk(len(packets), chunk))
    return packets


def simulate_fota_transfer(firmware_bytes: bytes,
                           corrupt_indices: Tuple[int, ...] = (),
                           max_retries: int = 3) -> Dict[str, Any]:
    """
    Simulates a stop-and-wait ACK/NACK FOTA transfer over USART6 with optional
    single-attempt bit-flip corruption to verify retry recovery.
    """
    packets = slice_firmware_image(firmware_bytes)
    corrupted_once = set(corrupt_indices)
    received_image = bytearray()
    retransmissions = 0

    for seq, pkt in enumerate(packets):
        accepted = False
        for attempt in range(max_retries):
            wire_pkt = bytearray(pkt)
            if seq in corrupted_once and attempt == 0:
                wire_pkt[10] ^= 0xFF  # Inject bit error on first try
                corrupted_once.remove(seq)

            ok, idx, payload = decode_chunk(bytes(wire_pkt))
            if ok and idx == (seq & 0xFF):
                received_image.extend(payload)
                accepted = True
                break
            retransmissions += 1

        if not accepted:
            return {
                "success": False,
                "chunks_total": len(packets),
                "retransmissions": retransmissions,
                "reassembled_bytes": bytes(received_image),
            }

    trimmed = bytes(received_image[: len(firmware_bytes)])
    return {
        "success": trimmed == firmware_bytes,
        "chunks_total": len(packets),
        "retransmissions": retransmissions,
        "reassembled_bytes": trimmed,
    }
