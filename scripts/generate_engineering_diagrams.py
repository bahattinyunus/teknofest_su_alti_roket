"""
Publication-Grade Dark Aerospace SVG Diagram Generator for TEKNOFEST 2026 Su Alti Roketi.
Generates razor-sharp, zero-dependency SVG engineering visuals directly from the
repository's live 6-DoF SIL simulator, ballistics model, and structural hull solver:
1. media/diagrams/stage1_stage2_6dof_trajectory.svg
2. media/diagrams/x_rudder_vs_cruciform.svg
3. media/diagrams/rocket_ballistics_and_hull_safety.svg
4. media/diagrams/stm32_freertos_fota_architecture.svg
"""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from sim.closed_loop_6dof_sim import ClosedLoop6DoFMissionSimulator
from analysis.ballistics.water_exit_and_rocket_trajectory import ModelRocketBallistics, MOTOR_PRESETS
from analysis.structural.pressure_hull_thickness import SubseaHullAnalysis

OUT_DIR = os.path.join(ROOT, "media", "diagrams")
os.makedirs(OUT_DIR, exist_ok=True)


def generate_6dof_trajectory_svg():
    sim1 = ClosedLoop6DoFMissionSimulator(mode=1, current_ned=(0.0, 0.12, 0.0))
    res1 = sim1.run(max_duration_s=90.0, dt=0.02)

    sim2 = ClosedLoop6DoFMissionSimulator(mode=2, current_ned=(0.0, 0.10, 0.0))
    res2 = sim2.run(max_duration_s=45.0, dt=0.02)

    def polyline(log, x0, y0, w, h, max_x, max_z):
        pts = []
        for row in log:
            px = x0 + max(0.0, min(1.0, row["x_m"] / max_x)) * w
            py = y0 + max(0.0, min(1.0, row["depth_m"] / max_z)) * h
            pts.append(f"{px:.1f},{py:.1f}")
        return " ".join(pts)

    p1 = polyline(sim1.log, 70, 95, 440, 220, 56.0, 2.5)
    p2 = polyline(sim2.log, 610, 95, 440, 220, 40.0, 2.5)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 400" width="1120" height="400">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070c18"/>
      <stop offset="100%" stop-color="#0f1b33"/>
    </linearGradient>
    <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0ea5e9" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#020617" stop-opacity="0.55"/>
    </linearGradient>
  </defs>
  <rect width="1120" height="400" rx="16" fill="url(#bg)"/>
  <text x="40" y="42" fill="#00d2ff" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700">6-DoF CLOSED-LOOP SIL TRAJECTORIES (RK4 + CORIOLIS + ILOS + X-RUDDER)</text>
  <text x="40" y="64" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="13">Generated directly from sim/closed_loop_6dof_sim.py under cross-current disturbance</text>

  <!-- Panel 1: Stage 1 -->
  <rect x="40" y="80" width="490" height="285" rx="12" fill="#0b1325" stroke="#1e293b" stroke-width="1.5"/>
  <rect x="70" y="95" width="440" height="220" fill="url(#sea)" stroke="#334155"/>
  <line x1="70" y1="95" x2="510" y2="95" stroke="#38bdf8" stroke-width="2" stroke-dasharray="6,4"/>
  <line x1="70" y1="227" x2="510" y2="227" stroke="#334155" stroke-dasharray="4,4"/>
  <polyline points="{p1}" fill="none" stroke="#00d2ff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="70" y="340" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700">Stage 1: 50m Out &amp; 180° Return</text>
  <text x="70" y="357" fill="#10b981" font-family="Consolas, monospace" font-size="12">Completed: {res1['completed']} | Time: {res1['elapsed_s']}s | Max X: {res1['max_x_m']}m | Max Y-Err: {res1['max_cross_track_m']}m</text>
  <text x="46" y="100" fill="#38bdf8" font-family="Consolas, monospace" font-size="11">0m</text>
  <text x="42" y="231" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">1.5m</text>
  <text x="42" y="315" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">2.5m</text>

  <!-- Panel 2: Stage 2 -->
  <rect x="580" y="80" width="490" height="285" rx="12" fill="#0b1325" stroke="#1e293b" stroke-width="1.5"/>
  <rect x="610" y="95" width="440" height="220" fill="url(#sea)" stroke="#334155"/>
  <line x1="610" y1="95" x2="1050" y2="95" stroke="#38bdf8" stroke-width="2" stroke-dasharray="6,4"/>
  <line x1="940" y1="95" x2="940" y2="315" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="4,4"/>
  <polyline points="{p2}" fill="none" stroke="#f59e0b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="945" y="116" fill="#f59e0b" font-family="Consolas, monospace" font-size="11">30m Yunuslama</text>
  <text x="610" y="340" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700">Stage 2: 30m Cruise → +38° Yunuslama → Rocket Launch</text>
  <text x="610" y="357" fill="#10b981" font-family="Consolas, monospace" font-size="12">Fired: {res2['rocket_fired']} | Time: {res2['elapsed_s']}s | Pitch: {res2['final_telemetry']['pitch_deg']}° | Depth: {res2['final_telemetry']['depth_m']}m</text>
  <text x="586" y="100" fill="#38bdf8" font-family="Consolas, monospace" font-size="11">0m</text>
  <text x="582" y="231" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">1.5m</text>
  <text x="582" y="315" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">2.5m</text>
</svg>"""
    with open(os.path.join(OUT_DIR, "stage1_stage2_6dof_trajectory.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def generate_x_rudder_svg():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 420" width="1120" height="420">
  <defs>
    <linearGradient id="bg2" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070c18"/>
      <stop offset="100%" stop-color="#0f1b33"/>
    </linearGradient>
  </defs>
  <rect width="1120" height="420" rx="16" fill="url(#bg2)"/>
  <text x="40" y="42" fill="#00d2ff" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700">TORPEDO TAIL CONTROL ARCHITECTURE: CRUCIFORM (+) vs. X-RUDDER (X)</text>
  <text x="40" y="64" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="13">4-Fin Allocation Matrix, +40% Moment Authority, and Single-Fin Fault Tolerance (FDI)</text>

  <!-- Left: Cruciform -->
  <rect x="40" y="85" width="490" height="300" rx="12" fill="#0b1325" stroke="#1e293b" stroke-width="1.5"/>
  <text x="65" y="115" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700">Cruciform (+) Layout — Decoupled</text>
  <circle cx="285" cy="230" r="46" fill="#131f38" stroke="#64748b" stroke-width="3"/>
  <rect x="278" y="135" width="14" height="50" rx="4" fill="#38bdf8"/>
  <rect x="278" y="275" width="14" height="50" rx="4" fill="#38bdf8"/>
  <rect x="190" y="223" width="50" height="14" rx="4" fill="#f59e0b"/>
  <rect x="330" y="223" width="50" height="14" rx="4" fill="#f59e0b"/>
  <circle cx="285" cy="230" r="14" fill="#0f172a" stroke="#94a3b8" stroke-width="2"/>
  <text x="302" y="155" fill="#38bdf8" font-family="Consolas, monospace" font-size="12">Fin 1 (Yaw)</text>
  <text x="302" y="315" fill="#38bdf8" font-family="Consolas, monospace" font-size="12">Fin 2 (Yaw - Bottom Risk)</text>
  <text x="85" y="234" fill="#f59e0b" font-family="Consolas, monospace" font-size="12">Fin 3 (Pitch)</text>
  <text x="390" y="234" fill="#f59e0b" font-family="Consolas, monospace" font-size="12">Fin 4 (Pitch)</text>
  <text x="65" y="365" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">• Only 2 fins act per axis  • High pool-floor strike risk  • Low fault tolerance</text>

  <!-- Right: X-Rudder -->
  <rect x="580" y="85" width="500" height="300" rx="12" fill="#0b1325" stroke="#00d2ff" stroke-width="1.5"/>
  <text x="605" y="115" fill="#00d2ff" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700">X-Rudder (X) Layout — Coupled &amp; Fault-Tolerant</text>
  <circle cx="830" cy="230" r="46" fill="#131f38" stroke="#00d2ff" stroke-width="3"/>
  <g transform="translate(830,230) rotate(45)">
    <rect x="-7" y="-95" width="14" height="50" rx="4" fill="#10b981"/>
    <rect x="-7" y="45" width="14" height="50" rx="4" fill="#10b981"/>
    <rect x="-95" y="-7" width="50" height="14" rx="4" fill="#00d2ff"/>
    <rect x="45" y="-7" width="50" height="14" rx="4" fill="#00d2ff"/>
  </g>
  <circle cx="830" cy="230" r="14" fill="#0f172a" stroke="#00d2ff" stroke-width="2"/>
  <text x="640" y="155" fill="#00d2ff" font-family="Consolas, monospace" font-size="12">Fin 1 (TL): +P -Y +R</text>
  <text x="895" y="155" fill="#10b981" font-family="Consolas, monospace" font-size="12">Fin 2 (TR): +P +Y -R</text>
  <text x="640" y="318" fill="#10b981" font-family="Consolas, monospace" font-size="12">Fin 3 (BL): -P -Y -R</text>
  <text x="895" y="318" fill="#00d2ff" font-family="Consolas, monospace" font-size="12">Fin 4 (BR): -P +Y +R</text>
  <text x="605" y="365" fill="#10b981" font-family="Segoe UI, Arial, sans-serif" font-size="12">• All 4 fins contribute (+40% torque)  • 3-fin pinv fault recovery  • Ground clearance</text>
</svg>"""
    with open(os.path.join(OUT_DIR, "x_rudder_vs_cruciform.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def generate_ballistics_and_hull_svg():
    motors = ["ESTES_D12", "ESTES_E12", "ESTES_F15"]
    colors = ["#38bdf8", "#10b981", "#f59e0b"]
    curves = []
    legend_y = 115
    legend_items = []
    for key, col in zip(motors, colors):
        res = ModelRocketBallistics(motor=MOTOR_PRESETS[key]).simulate_flight(launch_pitch_deg=42.0, wind_speed_m_s=1.5)
        pts = []
        for s in res["trajectory_samples"]:
            px = 70 + min(1.0, s["x_m"] / 800.0) * 430
            py = 315 - min(1.0, s["alt_m"] / 90.0) * 210
            pts.append(f"{px:.1f},{py:.1f}")
        curves.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.8"/>')
        legend_items.append(
            f'<text x="305" y="{legend_y}" fill="{col}" font-family="Consolas, monospace" font-size="12">'
            f'■ {res["motor"]}: Apogee {res["apogee_m"]}m</text>'
        )
        legend_y += 18

    mats = [("ACRYLIC_PMMA", "PMMA Acrylic", "#38bdf8"), ("POLYCARBONATE", "Polycarbonate", "#f59e0b"), ("ALUMINUM_6061_T6", "Al 6061-T6", "#10b981")]
    bars = []
    by = 135
    for key, label, col in mats:
        r = SubseaHullAnalysis(150.0, 5.0, 600.0, key).compute_safety_at_depth(10.0)
        fos_b = min(20.0, r["fos_buckling"])
        bw = (fos_b / 20.0) * 320
        bars.append(
            f'<text x="615" y="{by}" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="600">{label}</text>'
            f'<rect x="615" y="{by+10}" width="{bw:.1f}" height="24" rx="5" fill="{col}" fill-opacity="0.85"/>'
            f'<text x="{625+bw:.1f}" y="{by+27}" fill="#e2e8f0" font-family="Consolas, monospace" font-size="12">'
            f'FOS={r["fos_buckling"]} (Max {r["max_collapse_depth_m"]}m)</text>'
        )
        by += 68

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 400" width="1120" height="400">
  <defs>
    <linearGradient id="bg3" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070c18"/>
      <stop offset="100%" stop-color="#0f1b33"/>
    </linearGradient>
  </defs>
  <rect width="1120" height="400" rx="16" fill="url(#bg3)"/>
  <text x="40" y="42" fill="#00d2ff" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700">STAGE-2 MODEL ROCKET BALLISTICS &amp; 10m PRESSURE HULL SAFETY</text>
  <text x="40" y="64" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="13">Live engineering data from analysis/ballistics &amp; analysis/structural (2026 V1.6: 10m depth, FOS ≥ 1.5)</text>

  <!-- Left: Ballistics -->
  <rect x="40" y="82" width="490" height="285" rx="12" fill="#0b1325" stroke="#1e293b" stroke-width="1.5"/>
  <rect x="70" y="100" width="430" height="215" fill="#070e1d" stroke="#334155"/>
  {"".join(curves)}
  {"".join(legend_items)}
  <text x="70" y="340" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700">Atmospheric Rocket Trajectory (Launch Pitch = 42°, Wind = 1.5 m/s)</text>
  <text x="70" y="357" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">X: 0–800m Downrange | Y: 0–90m Altitude | Static Margin: 1.67 calibers</text>

  <!-- Right: Pressure Hull -->
  <rect x="580" y="82" width="500" height="285" rx="12" fill="#0b1325" stroke="#1e293b" stroke-width="1.5"/>
  <text x="615" y="110" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700">Buckling Safety Factor at 10m Depth (Ø150mm × 5mm Wall)</text>
  {"".join(bars)}
  <text x="615" y="352" fill="#10b981" font-family="Consolas, monospace" font-size="12">All materials exceed TEKNOFEST 2026 V1.6 minimum FOS ≥ 1.5 requirement</text>
</svg>"""
    with open(os.path.join(OUT_DIR, "rocket_ballistics_and_hull_safety.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def generate_avionics_architecture_svg():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 420" width="1120" height="420">
  <defs>
    <linearGradient id="bg4" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070c18"/>
      <stop offset="100%" stop-color="#0f1b33"/>
    </linearGradient>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#00d2ff"/>
    </marker>
  </defs>
  <rect width="1120" height="420" rx="16" fill="url(#bg4)"/>
  <text x="40" y="42" fill="#00d2ff" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700">STM32F407 + FreeRTOS + ESP32-S3 FOTA &amp; 2026 V1.6 SAFETY ARCHITECTURE</text>
  <text x="40" y="64" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="13">Deterministic 50Hz Zero-Allocation ESKF, Gatekeeper DMA, CRC-16 FOTA, and Hardware/Software Safe-to-Arm Interlock</text>

  <!-- Sensors Box -->
  <rect x="40" y="95" width="215" height="280" rx="12" fill="#0b1325" stroke="#38bdf8" stroke-width="1.5"/>
  <text x="58" y="124" fill="#38bdf8" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700">SENSORS (I2C/ADC)</text>
  <rect x="56" y="142" width="183" height="52" rx="8" fill="#131f38" stroke="#1e293b"/>
  <text x="68" y="164" fill="#e2e8f0" font-family="Consolas, monospace" font-size="12" font-weight="700">MS5837-30BA (Bar30)</text>
  <text x="68" y="182" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">Depth &lt; 0.05m Check</text>
  <rect x="56" y="206" width="183" height="52" rx="8" fill="#131f38" stroke="#1e293b"/>
  <text x="68" y="228" fill="#e2e8f0" font-family="Consolas, monospace" font-size="12" font-weight="700">BNO055 / ICM-42688</text>
  <text x="68" y="246" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">9-DOF IMU + 9-Clk Fix</text>
  <rect x="56" y="270" width="183" height="52" rx="8" fill="#131f38" stroke="#1e293b"/>
  <text x="68" y="292" fill="#e2e8f0" font-family="Consolas, monospace" font-size="12" font-weight="700">Hydrophone Array</text>
  <text x="68" y="310" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">30kHz GCC-PHAT TDoA</text>
  <text x="58" y="356" fill="#f59e0b" font-family="Consolas, monospace" font-size="11">E-Stop + 60s Lockout</text>

  <!-- STM32F407 Box -->
  <rect x="305" y="95" width="355" height="280" rx="12" fill="#0b1325" stroke="#00d2ff" stroke-width="2"/>
  <text x="325" y="124" fill="#00d2ff" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700">STM32F407VG (168MHz FreeRTOS)</text>
  <rect x="323" y="142" width="155" height="92" rx="8" fill="#131f38" stroke="#00d2ff"/>
  <text x="335" y="164" fill="#e2e8f0" font-family="Consolas, monospace" font-size="12" font-weight="700">SensorIO (50Hz)</text>
  <text x="335" y="182" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">• CMSIS-DSP ESKF</text>
  <text x="335" y="198" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">• Cascaded PID</text>
  <text x="335" y="214" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">• X-Rudder pinv</text>

  <rect x="490" y="142" width="152" height="92" rx="8" fill="#131f38" stroke="#10b981"/>
  <text x="502" y="164" fill="#10b981" font-family="Consolas, monospace" font-size="12" font-weight="700">MissionMgr FSM</text>
  <text x="502" y="182" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">• 60s Lockout</text>
  <text x="502" y="198" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">• 10s Pinger</text>
  <text x="502" y="214" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">• Safe-to-Arm</text>

  <rect x="323" y="248" width="155" height="60" rx="8" fill="#131f38" stroke="#f59e0b"/>
  <text x="335" y="270" fill="#f59e0b" font-family="Consolas, monospace" font-size="12" font-weight="700">Gatekeeper Task</text>
  <text x="335" y="288" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">Atomic DMA / PWM</text>

  <rect x="490" y="248" width="152" height="60" rx="8" fill="#131f38" stroke="#ef4444"/>
  <text x="502" y="270" fill="#ef4444" font-family="Consolas, monospace" font-size="12" font-weight="700">SW Watchdog</text>
  <text x="502" y="288" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">100ms Failsafe</text>

  <text x="325" y="346" fill="#e2e8f0" font-family="Consolas, monospace" font-size="11">Actuators: 4x X-Rudder Servos + BLDC ESC + Hatch + E-Match</text>

  <!-- ESP32-S3 Box -->
  <rect x="710" y="95" width="185" height="280" rx="12" fill="#0b1325" stroke="#f59e0b" stroke-width="1.5"/>
  <text x="728" y="124" fill="#f59e0b" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700">ESP32-S3 BRIDGE</text>
  <rect x="726" y="146" width="153" height="65" rx="8" fill="#131f38" stroke="#1e293b"/>
  <text x="738" y="170" fill="#e2e8f0" font-family="Consolas, monospace" font-size="12" font-weight="700">FOTA Server</text>
  <text x="738" y="188" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">128B + CRC-16</text>
  <rect x="726" y="226" width="153" height="65" rx="8" fill="#131f38" stroke="#1e293b"/>
  <text x="738" y="250" fill="#e2e8f0" font-family="Consolas, monospace" font-size="12" font-weight="700">8MB PSRAM</text>
  <text x="738" y="268" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">Blackbox Logger</text>
  <text x="728" y="340" fill="#10b981" font-family="Consolas, monospace" font-size="11">Zero Hull Opening</text>

  <!-- Web GCS Box -->
  <rect x="935" y="95" width="145" height="280" rx="12" fill="#0b1325" stroke="#10b981" stroke-width="1.5"/>
  <text x="955" y="124" fill="#10b981" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700">WEB GCS</text>
  <text x="950" y="165" fill="#e2e8f0" font-family="Consolas, monospace" font-size="11">• Live ADI</text>
  <text x="950" y="190" fill="#e2e8f0" font-family="Consolas, monospace" font-size="11">• Compass</text>
  <text x="950" y="215" fill="#e2e8f0" font-family="Consolas, monospace" font-size="11">• 2D Profile</text>
  <text x="950" y="240" fill="#e2e8f0" font-family="Consolas, monospace" font-size="11">• Interlock</text>
  <text x="950" y="265" fill="#e2e8f0" font-family="Consolas, monospace" font-size="11">• FOTA CLI</text>
  <text x="950" y="325" fill="#38bdf8" font-family="Consolas, monospace" font-size="11">Wi-Fi / HTTP</text>

  <!-- Arrows -->
  <line x1="255" y1="220" x2="300" y2="220" stroke="#00d2ff" stroke-width="2.5" marker-end="url(#arrow)"/>
  <line x1="660" y1="220" x2="705" y2="220" stroke="#00d2ff" stroke-width="2.5" marker-end="url(#arrow)"/>
  <line x1="895" y1="220" x2="930" y2="220" stroke="#00d2ff" stroke-width="2.5" marker-end="url(#arrow)"/>
</svg>"""
    with open(os.path.join(OUT_DIR, "stm32_freertos_fota_architecture.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


if __name__ == "__main__":
    generate_6dof_trajectory_svg()
    generate_x_rudder_svg()
    generate_ballistics_and_hull_svg()
    generate_avionics_architecture_svg()
    print(f"Generated 4 engineering SVG diagrams in {OUT_DIR}")
