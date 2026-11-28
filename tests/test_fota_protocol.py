import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.gcs.fota_protocol import (
    crc16_ccitt,
    encode_chunk,
    decode_chunk,
    simulate_fota_transfer,
    FOTA_PACKET_SIZE,
)
from src.gcs.telemetry import TelemetrySerializer


class TestFotaProtocolAndTelemetry(unittest.TestCase):
    def test_crc16_ccitt_standard_check_vector(self):
        # Standard CRC-16/CCITT-FALSE check value for ASCII "123456789" is 0x29B1
        self.assertEqual(crc16_ccitt(b"123456789"), 0x29B1)

    def test_fota_chunk_roundtrip_and_corruption_detection(self):
        payload = bytes(range(100))
        pkt = encode_chunk(7, payload)
        self.assertEqual(len(pkt), FOTA_PACKET_SIZE)

        ok, idx, out = decode_chunk(pkt)
        self.assertTrue(ok)
        self.assertEqual(idx, 7)
        self.assertEqual(out[:100], payload)
        self.assertEqual(out[100:], b"\xFF" * 28)

        # Flip 1 bit -> CRC must reject
        bad = bytearray(pkt)
        bad[5] ^= 0x01
        ok_bad, _, _ = decode_chunk(bytes(bad))
        self.assertFalse(ok_bad)

    def test_fota_transfer_recovers_from_corrupted_chunks(self):
        image = bytes((i * 37) % 256 for i in range(600))
        res = simulate_fota_transfer(image, corrupt_indices=(1, 3), max_retries=3)
        self.assertTrue(res["success"])
        self.assertEqual(res["chunks_total"], 5)
        self.assertEqual(res["retransmissions"], 2)
        self.assertEqual(res["reassembled_bytes"], image)

    def test_telemetry_serializer_crc_verification(self):
        ts = TelemetrySerializer(vehicle_id="SARA-TEST")
        frame = ts.serialize("CRUISE_50M", {"depth_m": 1.5, "pitch_deg": 2.0, "battery": 15.2})
        ok, decoded = TelemetrySerializer.verify_frame(frame)
        self.assertTrue(ok)
        self.assertEqual(decoded["v_id"], "SARA-TEST")
        self.assertEqual(decoded["data"]["depth_m"], 1.5)


if __name__ == "__main__":
    unittest.main()
