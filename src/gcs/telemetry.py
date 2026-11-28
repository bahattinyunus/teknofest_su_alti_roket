import json
import time
from typing import Dict, Any, Tuple

try:
    from src.gcs.fota_protocol import crc16_ccitt
except ImportError:
    from fota_protocol import crc16_ccitt


class TelemetrySerializer:
    """
    JSON + CRC-16/CCITT telemetry packet serializer for Ground Control Station links.
    Backwards-compatible with legacy rocket altitude fields while supporting full
    6-DoF underwater rocket telemetry.
    """

    def __init__(self, vehicle_id: str = "SARA-2026-01"):
        self.vehicle_id = vehicle_id
        self.seq = 0

    def serialize(self, state: str, sensor_data: Dict[str, Any]) -> str:
        self.seq += 1
        data_block: Dict[str, Any] = {
            "alt": round(float(sensor_data.get("altitude", 0.0)), 2),
            "vel_z": round(float(sensor_data.get("velocity_z", 0.0)), 2),
            "acc_z": round(float(sensor_data.get("accel_z", 0.0)), 2),
            "batt": round(float(sensor_data.get("battery", 0.0)), 1),
        }
        # Optional 6-DoF underwater telemetry fields
        for key in ("depth_m", "pitch_deg", "roll_deg", "yaw_deg", "surge_m_s", "safe_to_arm"):
            if key in sensor_data:
                data_block[key] = sensor_data[key]

        payload = {
            "v_id": self.vehicle_id,
            "seq": self.seq,
            "ts": round(time.time(), 3),
            "state": state,
            "data": data_block,
        }
        body = json.dumps(payload, separators=(",", ":"), sort_keys=True)
        checksum = crc16_ccitt(body.encode("utf-8"))
        payload["crc16"] = f"{checksum:04X}"
        return json.dumps(payload)

    @staticmethod
    def verify_frame(raw_json: str) -> Tuple[bool, Dict[str, Any]]:
        """Verifies CRC-16 checksum of a serialized telemetry frame."""
        obj = json.loads(raw_json)
        rx_crc = obj.pop("crc16", None)
        if rx_crc is None:
            return False, obj
        body = json.dumps(obj, separators=(",", ":"), sort_keys=True)
        expected = f"{crc16_ccitt(body.encode('utf-8')):04X}"
        return (rx_crc == expected), obj


if __name__ == "__main__":
    ts = TelemetrySerializer()
    mock_data = {
        "altitude": 0.0,
        "depth_m": 1.52,
        "pitch_deg": 34.5,
        "roll_deg": 1.2,
        "surge_m_s": 2.35,
        "battery": 15.1,
        "safe_to_arm": False,
    }
    frame = ts.serialize("YUNUSLAMA_PITCH_UP", mock_data)
    ok, _ = TelemetrySerializer.verify_frame(frame)
    print(f"Frame (CRC valid={ok}): {frame}")
