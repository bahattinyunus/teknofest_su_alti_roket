# 🌊 Simülasyon Ortamı (Simulation & SIL)

<div align="center">
  <img src="../media/diagrams/stage1_stage2_6dof_trajectory.svg" alt="6-DoF Kapalı Çevrim Görev Yörüngeleri" width="100%">
</div>

Bu dizin, TEKNOFEST 2026 Su Altı Roketi için açık döngü ve kapalı döngü (SIL — Software-in-the-Loop) fizik simülatörlerini barındırır.

## Modüller

1. **`six_dof_dynamics.py`**: Fossen (2011) 6-DoF doğrusal olmayan su altı hareket denklemleri; rijit gövde + ilave kütle ($\mathbf{M}_{RB} + \mathbf{M}_A$), skew-symmetric Coriolis-merkezcil matrisi ($\mathbf{C}_{RB} + \mathbf{C}_A$), doğrusal/kuadratik sönümleme, hidrostatik restorasyon, okyanus/havuz akıntısı ($\nu_r = \nu - \nu_c$), kanatçık stall modeli ve **RK4** integrasyonu.
2. **`closed_loop_6dof_sim.py`**: `SixDoFUnderwaterRocket`, 3D **ILOS** (Integral Line-of-Sight) güdüm, kaskad **PID** kontrolcüler, arıza toleranslı **X-Rudder** kontrol dağıtımı (tek kanatçık sıkışmasında 3 kanatçıkla yeniden dağıtım) ve **2026 V1.6 Safe-to-Arm** emniyet kilidini birleştiren kapalı çevrim görev simülatörü.
3. **`mission_simulator.py`**: Hızlı prototipleme için hafif kinematik Görev 1 & Görev 2 simülatörü.

## Çalıştırma

```bash
python sim/six_dof_dynamics.py
python sim/closed_loop_6dof_sim.py
python sim/mission_simulator.py
```
