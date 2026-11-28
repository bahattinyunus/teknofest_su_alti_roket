"""
Interactive Ground Control Station (GCS) Dashboard & Real-Time Telemetry Monitor
Serves a responsive aerospace-style web interface at http://localhost:8080 with zero external dependencies.
Features:
- Artificial Horizon (ADI) & Heading Compass
- Live 2D Depth-vs-Distance Mission Trajectory Plot
- X-Rudder Actuator Deflections & Main BLDC Motor Telemetry
- TEKNOFEST 2026 V1.6 Safe-to-Arm Interlock Checklist
- Optional `--6dof` mode backed by the real 6-DoF Nonlinear Closed-Loop Simulator
"""

import http.server
import socketserver
import threading
import json
import time
import math
import webbrowser
import os
import sys
from collections import deque
from typing import Dict, Any, Deque

PORT = 8080

# Shared state between telemetry feed and HTTP server
s_currentTelemetry: Dict[str, Any] = {
    "timestamp": time.time(),
    "x_m": 0.0,
    "depth_m": 1.50,
    "pitch_deg": 0.0,
    "roll_deg": 0.0,
    "heading_deg": 90.0,
    "surge_m_s": 2.20,
    "motor_pwm": 1750,
    "fin1_deg": 0.0,
    "fin2_deg": 0.0,
    "fin3_deg": 0.0,
    "fin4_deg": 0.0,
    "mission_state": "CRUISE_50M",
    "hatch_open": False,
    "safe_to_arm": False,
    "interlock": {
        "depth_ok": False,
        "pitch_ok": False,
        "roll_ok": True,
        "hatch_open": False,
        "lockout_60s_ok": True,
    },
    "battery_v": 15.2,
    "cpu_load_pct": 18,
}

s_trajectoryHistory: Deque[Dict[str, float]] = deque(maxlen=300)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>TEKNOFEST SARA GCS — Autonomous Underwater Rocket Telemetry</title>
  <style>
    :root {
      --bg: #0b0f19;
      --card-bg: #131b2e;
      --border: #1e293b;
      --accent: #00d2ff;
      --success: #10b981;
      --danger: #ef4444;
      --warning: #f59e0b;
      --text: #f1f5f9;
      --muted: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      padding: 16px;
    }
    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border);
      margin-bottom: 16px;
    }
    h1 { font-size: 1.25rem; font-weight: 700; color: var(--accent); letter-spacing: 0.5px; }
    .badge {
      padding: 4px 10px;
      border-radius: 9999px;
      font-size: 0.75rem;
      font-weight: 600;
      text-transform: uppercase;
      background: #1e293b;
    }
    .badge.active { background: rgba(16, 185, 129, 0.2); color: var(--success); border: 1px solid var(--success); }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
      gap: 16px;
    }
    .card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
      display: flex;
      flex-direction: column;
    }
    .card.wide { grid-column: 1 / -1; }
    .card h2 {
      font-size: 0.85rem;
      text-transform: uppercase;
      color: var(--muted);
      letter-spacing: 1px;
      margin-bottom: 12px;
    }
    .canvas-container {
      display: flex;
      justify-content: center;
      align-items: center;
      margin: auto;
      width: 100%;
    }
    .metric-row {
      display: flex;
      justify-content: space-between;
      padding: 6px 0;
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
      font-size: 0.9rem;
    }
    .metric-row:last-child { border: none; }
    .metric-val { font-weight: 600; font-family: monospace; color: var(--accent); }
    .fin-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
    .fin-box {
      background: #0f172a;
      padding: 10px;
      border-radius: 8px;
      text-align: center;
      border: 1px solid var(--border);
    }
    .fin-label { font-size: 0.75rem; color: var(--muted); }
    .fin-val { font-size: 1.1rem; font-weight: bold; color: var(--accent); margin-top: 4px; }
    .safe-badge {
      display: inline-block;
      text-align: center;
      padding: 10px;
      border-radius: 8px;
      font-weight: bold;
      letter-spacing: 0.5px;
      margin-top: 8px;
    }
    .check-list { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
    .chk {
      font-size: 0.72rem;
      padding: 3px 8px;
      border-radius: 6px;
      background: rgba(239, 68, 68, 0.15);
      color: var(--danger);
      border: 1px solid rgba(239, 68, 68, 0.4);
    }
    .chk.ok {
      background: rgba(16, 185, 129, 0.15);
      color: var(--success);
      border-color: rgba(16, 185, 129, 0.4);
    }
  </style>
</head>
<body>
  <header>
    <div>
      <h1>🚀 TEKNOFEST SU ALTI ROKETİ GCS (2026 V1.6)</h1>
      <p style="font-size: 0.8rem; color: var(--muted);">Real-Time 6-DoF Avionics, Trajectory & Safe-to-Arm Flight Monitor</p>
    </div>
    <div style="display: flex; gap: 8px; align-items: center;">
      <span id="stateBadge" class="badge active">STANDBY</span>
      <span id="connBadge" class="badge active">LIVE 10Hz</span>
    </div>
  </header>

  <div class="grid">
    <div class="card">
      <h2>Attitude Director (ADI)</h2>
      <div class="canvas-container">
        <canvas id="adiCanvas" width="220" height="220"></canvas>
      </div>
      <div class="metric-row" style="margin-top: 10px;">
        <span>Pitch Angle:</span><span id="pitchVal" class="metric-val">0.0°</span>
      </div>
      <div class="metric-row">
        <span>Roll Angle:</span><span id="rollVal" class="metric-val">0.0°</span>
      </div>
    </div>

    <div class="card">
      <h2>Depth & Heading Compass</h2>
      <div class="canvas-container">
        <canvas id="compassCanvas" width="220" height="145"></canvas>
      </div>
      <div class="metric-row">
        <span>Hydrostatic Depth:</span>
        <span id="depthVal" class="metric-val" style="font-size: 1.15rem; color: #10b981;">0.00 m</span>
      </div>
      <div class="metric-row">
        <span>Downrange (X):</span><span id="xVal" class="metric-val">0.0 m</span>
      </div>
      <div class="metric-row">
        <span>Forward Velocity (Surge):</span><span id="speedVal" class="metric-val">0.0 m/s</span>
      </div>
      <div class="metric-row">
        <span>Compass Heading:</span><span id="headingVal" class="metric-val">000°</span>
      </div>
    </div>

    <div class="card">
      <h2>X-Rudder Actuators</h2>
      <div class="fin-grid">
        <div class="fin-box"><div class="fin-label">FIN 1 (Top-Left)</div><div id="fin1Val" class="fin-val">0.0°</div></div>
        <div class="fin-box"><div class="fin-label">FIN 2 (Top-Right)</div><div id="fin2Val" class="fin-val">0.0°</div></div>
        <div class="fin-box"><div class="fin-label">FIN 3 (Bottom-Left)</div><div id="fin3Val" class="fin-val">0.0°</div></div>
        <div class="fin-box"><div class="fin-label">FIN 4 (Bottom-Right)</div><div id="fin4Val" class="fin-val">0.0°</div></div>
      </div>
      <div class="metric-row" style="margin-top: 12px;">
        <span>Main BLDC Motor:</span><span id="motorVal" class="metric-val">1500 µs</span>
      </div>
    </div>

    <div class="card">
      <h2>2026 V1.6 Safe-to-Arm Interlock</h2>
      <div class="metric-row"><span>Mission State:</span><span id="missionVal" class="metric-val">IDLE</span></div>
      <div class="metric-row"><span>Battery (4S Li-Po):</span><span id="battVal" class="metric-val">15.2 V</span></div>
      <div class="metric-row"><span>FreeRTOS Core Load:</span><span id="cpuVal" class="metric-val">18 %</span></div>
      <div class="check-list">
        <span id="chkLockout" class="chk">60s Lockout</span>
        <span id="chkDepth" class="chk">Depth &lt; 0.05m</span>
        <span id="chkPitch" class="chk">Pitch &ge; 30°</span>
        <span id="chkRoll" class="chk">|Roll| &le; 25°</span>
        <span id="chkHatch" class="chk">Hatch Open</span>
      </div>
      <div id="armStatus" class="safe-badge" style="background: rgba(239, 68, 68, 0.2); color: var(--danger); border: 1px solid var(--danger);">
        🔒 SAFE-TO-ARM: LOCKED
      </div>
    </div>

    <div class="card wide">
      <h2>Live Mission Profile (Depth vs. Downrange X)</h2>
      <div class="canvas-container">
        <canvas id="trajCanvas" width="900" height="170" style="width: 100%; max-width: 900px;"></canvas>
      </div>
    </div>
  </div>

  <script>
    function drawADI(pitch, roll) {
      const c = document.getElementById("adiCanvas");
      const ctx = c.getContext("2d");
      const cx = c.width / 2, cy = c.height / 2, r = 90;
      ctx.clearRect(0, 0, c.width, c.height);
      ctx.save();
      ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.clip();
      ctx.translate(cx, cy);
      ctx.rotate(roll * Math.PI / 180);
      const pitchOffset = Math.max(-r, Math.min(r, pitch * 2.5));
      ctx.fillStyle = "#1e3a8a"; ctx.fillRect(-r*2, -r*2 + pitchOffset, r*4, r*2);
      ctx.fillStyle = "#854d0e"; ctx.fillRect(-r*2, pitchOffset, r*4, r*2);
      ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(-r, pitchOffset); ctx.lineTo(r, pitchOffset); ctx.stroke();
      ctx.restore();
      ctx.strokeStyle = "#00d2ff"; ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(cx - 30, cy); ctx.lineTo(cx - 10, cy);
      ctx.moveTo(cx + 10, cy); ctx.lineTo(cx + 30, cy);
      ctx.moveTo(cx, cy - 10); ctx.lineTo(cx, cy + 10);
      ctx.stroke();
      ctx.strokeStyle = "#334155"; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
    }

    function drawCompass(heading) {
      const c = document.getElementById("compassCanvas");
      const ctx = c.getContext("2d");
      ctx.clearRect(0, 0, c.width, c.height);
      const cx = c.width / 2, cy = 70, r = 50;
      ctx.strokeStyle = "#334155"; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
      ctx.save();
      ctx.translate(cx, cy);
      ctx.rotate(-heading * Math.PI / 180);
      ctx.fillStyle = "#ef4444";
      ctx.beginPath(); ctx.moveTo(0, -r + 8); ctx.lineTo(-8, 0); ctx.lineTo(8, 0); ctx.fill();
      ctx.fillStyle = "#94a3b8";
      ctx.beginPath(); ctx.moveTo(0, r - 8); ctx.lineTo(-8, 0); ctx.lineTo(8, 0); ctx.fill();
      ctx.restore();
    }

    function drawTrajectory(points) {
      const c = document.getElementById("trajCanvas");
      const ctx = c.getContext("2d");
      ctx.clearRect(0, 0, c.width, c.height);
      const padL = 45, padR = 20, padT = 18, padB = 26;
      const w = c.width - padL - padR, h = c.height - padT - padB;
      const maxX = 55, maxZ = 2.5;

      // Water surface line (z = 0)
      ctx.strokeStyle = "#38bdf8"; ctx.lineWidth = 1.5; ctx.setLineDash([6, 4]);
      ctx.beginPath(); ctx.moveTo(padL, padT); ctx.lineTo(padL + w, padT); ctx.stroke();
      ctx.setLineDash([]);

      // Axes
      ctx.strokeStyle = "#334155"; ctx.lineWidth = 1;
      ctx.strokeRect(padL, padT, w, h);
      ctx.fillStyle = "#94a3b8"; ctx.font = "11px monospace";
      ctx.fillText("0m", 10, padT + 4);
      ctx.fillText("2.5m", 6, padT + h);
      ctx.fillText("0m", padL, c.height - 6);
      ctx.fillText("30m (Stage2)", padL + (30 / maxX) * w - 28, c.height - 6);
      ctx.fillText("50m (Stage1)", padL + (50 / maxX) * w - 30, c.height - 6);

      if (!points || points.length < 2) return;
      ctx.strokeStyle = "#00d2ff"; ctx.lineWidth = 2.5;
      ctx.beginPath();
      points.forEach((pt, idx) => {
        const px = padL + Math.max(0, Math.min(1, pt.x_m / maxX)) * w;
        const py = padT + Math.max(0, Math.min(1, pt.depth_m / maxZ)) * h;
        if (idx === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      });
      ctx.stroke();

      const last = points[points.length - 1];
      const lx = padL + Math.max(0, Math.min(1, last.x_m / maxX)) * w;
      const ly = padT + Math.max(0, Math.min(1, last.depth_m / maxZ)) * h;
      ctx.fillStyle = "#10b981";
      ctx.beginPath(); ctx.arc(lx, ly, 5, 0, Math.PI * 2); ctx.fill();
    }

    function setCheck(id, ok) {
      const el = document.getElementById(id);
      if (ok) el.classList.add("ok"); else el.classList.remove("ok");
    }

    async function pollTelemetry() {
      try {
        const [resT, resP] = await Promise.all([fetch("/api/telemetry"), fetch("/api/trajectory")]);
        const data = await resT.json();
        const traj = await resP.json();

        document.getElementById("pitchVal").innerText = data.pitch_deg.toFixed(1) + "°";
        document.getElementById("rollVal").innerText = data.roll_deg.toFixed(1) + "°";
        document.getElementById("depthVal").innerText = data.depth_m.toFixed(2) + " m";
        document.getElementById("xVal").innerText = (data.x_m || 0).toFixed(1) + " m";
        document.getElementById("speedVal").innerText = data.surge_m_s.toFixed(2) + " m/s";
        document.getElementById("headingVal").innerText = Math.round(data.heading_deg).toString().padStart(3, "0") + "°";
        document.getElementById("stateBadge").innerText = data.mission_state;
        document.getElementById("missionVal").innerText = data.mission_state;
        document.getElementById("motorVal").innerText = data.motor_pwm + " µs";
        document.getElementById("battVal").innerText = data.battery_v.toFixed(1) + " V";
        document.getElementById("cpuVal").innerText = data.cpu_load_pct + " %";
        document.getElementById("fin1Val").innerText = data.fin1_deg.toFixed(1) + "°";
        document.getElementById("fin2Val").innerText = data.fin2_deg.toFixed(1) + "°";
        document.getElementById("fin3Val").innerText = data.fin3_deg.toFixed(1) + "°";
        document.getElementById("fin4Val").innerText = data.fin4_deg.toFixed(1) + "°";

        const il = data.interlock || {};
        setCheck("chkLockout", !!il.lockout_60s_ok);
        setCheck("chkDepth", !!il.depth_ok);
        setCheck("chkPitch", !!il.pitch_ok);
        setCheck("chkRoll", !!il.roll_ok);
        setCheck("chkHatch", !!il.hatch_open);

        const armEl = document.getElementById("armStatus");
        if (data.safe_to_arm) {
          armEl.style.background = "rgba(16, 185, 129, 0.2)";
          armEl.style.color = "var(--success)";
          armEl.style.borderColor = "var(--success)";
          armEl.innerText = "🚀 SAFE-TO-ARM: ARMED (READY TO FIRE)";
        } else {
          armEl.style.background = "rgba(239, 68, 68, 0.2)";
          armEl.style.color = "var(--danger)";
          armEl.style.borderColor = "var(--danger)";
          armEl.innerText = "🔒 SAFE-TO-ARM: LOCKED";
        }

        drawADI(data.pitch_deg, data.roll_deg);
        drawCompass(data.heading_deg);
        drawTrajectory(traj.points);
      } catch (err) {
      }
    }
    setInterval(pollTelemetry, 100);
  </script>
</body>
</html>
"""


class GCSRequestHandler(http.server.SimpleHTTPRequestHandler):
    def _send_json(self, payload: Dict[str, Any], status: int = 200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode("utf-8"))

    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode("utf-8"))
        elif self.path == "/api/telemetry":
            self._send_json(s_currentTelemetry)
        elif self.path == "/api/trajectory":
            self._send_json({"points": list(s_trajectoryHistory)})
        elif self.path == "/api/health":
            self._send_json({"status": "ok", "timestamp": time.time(), "points_buffered": len(s_trajectoryHistory)})
        else:
            self.send_error(404, "Not Found")

    def log_message(self, format, *args):
        pass


def _update_interlock_fields():
    depth_ok = s_currentTelemetry["depth_m"] < 0.05
    pitch_ok = s_currentTelemetry["pitch_deg"] >= 30.0
    roll_ok = abs(s_currentTelemetry["roll_deg"]) <= 25.0
    hatch_ok = bool(s_currentTelemetry["hatch_open"])
    s_currentTelemetry["interlock"] = {
        "depth_ok": depth_ok,
        "pitch_ok": pitch_ok,
        "roll_ok": roll_ok,
        "hatch_open": hatch_ok,
        "lockout_60s_ok": True,
    }
    s_currentTelemetry["safe_to_arm"] = depth_ok and pitch_ok and roll_ok and hatch_ok


def run_telemetry_simulation(use_6dof: bool = False):
    """Generates a live autonomous mission telemetry feed (scripted or 6-DoF physics)."""
    if use_6dof:
        root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        if root not in sys.path:
            sys.path.insert(0, root)
        from sim.closed_loop_6dof_sim import ClosedLoop6DoFMissionSimulator
        while True:
            s_trajectoryHistory.clear()
            sim = ClosedLoop6DoFMissionSimulator(mode=2)
            sim.run(max_duration_s=45.0, dt=0.02)
            for row in sim.log:
                s_currentTelemetry["timestamp"] = time.time()
                s_currentTelemetry["x_m"] = row["x_m"]
                s_currentTelemetry["depth_m"] = row["depth_m"]
                s_currentTelemetry["pitch_deg"] = row["pitch_deg"]
                s_currentTelemetry["roll_deg"] = row["roll_deg"]
                s_currentTelemetry["heading_deg"] = row["yaw_deg"] % 360.0
                s_currentTelemetry["surge_m_s"] = row["u_surge_m_s"]
                s_currentTelemetry["motor_pwm"] = int(1500 + min(450, row["thrust_n"] * 5.0))
                s_currentTelemetry["fin1_deg"] = row["fin_angles_deg"][0]
                s_currentTelemetry["fin2_deg"] = row["fin_angles_deg"][1]
                s_currentTelemetry["fin3_deg"] = row["fin_angles_deg"][2]
                s_currentTelemetry["fin4_deg"] = row["fin_angles_deg"][3]
                s_currentTelemetry["mission_state"] = row["stage"]
                s_currentTelemetry["hatch_open"] = row["hatch_open"]
                _update_interlock_fields()
                s_trajectoryHistory.append({"x_m": row["x_m"], "depth_m": row["depth_m"]})
                time.sleep(0.1)
            time.sleep(2.0)

    t0 = time.time()
    while True:
        elapsed = time.time() - t0
        s_currentTelemetry["timestamp"] = time.time()
        if elapsed < 8.0:
            s_currentTelemetry["mission_state"] = "DIVING_1.5M"
            s_currentTelemetry["x_m"] = round(elapsed * 1.8, 2)
            s_currentTelemetry["depth_m"] = min(1.50, elapsed * 0.19)
            s_currentTelemetry["pitch_deg"] = -12.0
            s_currentTelemetry["motor_pwm"] = 1750
            s_currentTelemetry["surge_m_s"] = 2.1
            s_currentTelemetry["hatch_open"] = False
        elif elapsed < 22.0:
            s_currentTelemetry["mission_state"] = "CRUISE_30M"
            s_currentTelemetry["x_m"] = round(14.4 + (elapsed - 8.0) * 2.2, 2)
            s_currentTelemetry["depth_m"] = 1.50 + 0.04 * math.sin(elapsed)
            s_currentTelemetry["pitch_deg"] = 0.5 * math.sin(elapsed)
            s_currentTelemetry["motor_pwm"] = 1800
            s_currentTelemetry["hatch_open"] = False
        elif elapsed < 32.0:
            s_currentTelemetry["mission_state"] = "YUNUSLAMA_SURFACE"
            surf_progress = (elapsed - 22.0) / 8.0
            s_currentTelemetry["x_m"] = round(45.2 + (elapsed - 22.0) * 0.8, 2)
            s_currentTelemetry["depth_m"] = max(0.0, 1.50 * (1.0 - surf_progress))
            s_currentTelemetry["pitch_deg"] = 38.0
            s_currentTelemetry["fin1_deg"] = 15.0
            s_currentTelemetry["fin2_deg"] = 15.0
            s_currentTelemetry["fin3_deg"] = -15.0
            s_currentTelemetry["fin4_deg"] = -15.0
            if s_currentTelemetry["depth_m"] <= 0.04:
                s_currentTelemetry["hatch_open"] = True
                s_currentTelemetry["mission_state"] = "ROCKET_ARMED_FIRE"
        else:
            t0 = time.time()
            s_trajectoryHistory.clear()

        _update_interlock_fields()
        s_trajectoryHistory.append({
            "x_m": s_currentTelemetry["x_m"],
            "depth_m": s_currentTelemetry["depth_m"],
        })
        time.sleep(0.1)


def start_server(open_browser: bool = False, use_6dof: bool = False):
    socketserver.TCPServer.allow_reuse_address = True
    server = socketserver.TCPServer(("", PORT), GCSRequestHandler)

    t_sim = threading.Thread(target=run_telemetry_simulation, kwargs={"use_6dof": use_6dof}, daemon=True)
    t_sim.start()

    print("=== TEKNOFEST SU ALTI ROKETI GCS SERVER STARTED ===")
    print(f"Listening on: http://localhost:{PORT} (mode={'6-DoF Physics' if use_6dof else 'Demo'})")
    print("Press Ctrl+C to stop.")

    if open_browser:
        webbrowser.open(f"http://localhost:{PORT}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping GCS server...")
        server.shutdown()


if __name__ == "__main__":
    auto_open = "--no-browser" not in sys.argv
    use_6dof_mode = "--6dof" in sys.argv
    start_server(open_browser=auto_open, use_6dof=use_6dof_mode)
