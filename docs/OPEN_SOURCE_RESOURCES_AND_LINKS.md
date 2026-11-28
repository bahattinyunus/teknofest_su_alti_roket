# 📚 TEKNOFEST 2026 Su Altı Roketi — Açık Kaynak Kütüphanesi ve Doğrulanmış Mühendislik Linkleri

> Bu kütüphane; **TEKNOFEST & Roketsan Su Altı Roketi Yarışması**'na hazırlanan tüm takımlar için 4 paralel araştırma ajanı tarafından web üzerinden doğrulanmış **110+ resmi doküman, veri sayfası (datasheet), akademik makale, HAD/simülasyon aracı ve açık kaynak GitHub deposunu** tek bir çatı altında toplar.

<div align="center">
  <img src="../media/brand/auv_rocket_cutaway.jpg" alt="TEKNOFEST 2026 Su Altı Roketi Teknik Kesit Mimarisi" width="100%">
  <br>
  <em>800 mm × 150 mm Myring Torpido Gövde, Kuru Roket Haznesi, STM32F407 + ESP32-S3 Aviyonik ve X-Rudder 4 Kanatçık Mimarisi</em>
</div>

---

## 📌 Hızlı Erişim
1. [TEKNOFEST, Roketsan ve Türkiye Açık Kaynak Ekosistemi](#1--teknofest-roketsan-ve-türkiye-açık-kaynak-ekosistemi)
2. [Uluslararası Su Altı Robotik Yarışmaları ve Takım Depoları](#2--uluslararası-su-altı-robotik-yarışmaları-ve-takım-depoları)
3. [Torpido AUV Hidrodinamiği, Fossen, X-Rudder & 6-DoF Simülatörler](#3--torpido-auv-hidrodinamiği-fossen-x-rudder--6-dof-simülatörler)
4. [Hidrofoil ve HAD (CFD) Analiz Araçları](#4--hidrofoil-ve-had-cfd-analiz-araçları)
5. [STM32F407, FreeRTOS, CMSIS-DSP ve ESP32-S3 Aviyonik](#5--stm32f407-freertos-cmsis-dsp-ve-esp32-s3-aviyonik)
6. [Su Altı Sensörleri, Sensör Füzyonu (EKF/ESKF) ve Akustik (TDoA)](#6--su-altı-sensörleri-sensör-füzyonu-ekfeskf-ve-akustik-tdoa)
7. [Sızdırmazlık, O-Ring, Basınç Gövdesi ve KiCad PCB Tasarımı](#7--sızdırmazlık-o-ring-basınç-gövdesi-ve-kicad-pcb-tasarımı)
8. [Model Roket Balistiği, Uçuş Bilgisayarları ve Sudan Çıkış (Water-Exit) Fiziği](#8--model-roket-balistiği-uçuş-bilgisayarları-ve-sudan-çıkış-water-exit-fiziği)

---

## 1. 🇹🇷 TEKNOFEST, Roketsan ve Türkiye Açık Kaynak Ekosistemi

### Resmi Yarışma ve Savunma Sanayii Referansları
* **[TEKNOFEST Su Altı Roket Yarışması](https://www.teknofest.org/tr/yarismalar/su-alti-roket-yarismasi)** — Roketsan yürütücülüğünde düzenlenen yarışmanın resmi başvuru ve şartname sayfası.
* **[TEKNOFEST İnsansız Su Altı Sistemleri (İSS)](https://www.teknofest.org/tr/yarismalar/insansiz-su-alti-sistemleri-yarismasi/)** — Otonom (AUV) ve uzaktan kumandalı (ROV) su altı araçları yarışmasının resmi portalı.
* **[TEKNOFEST Roket Yarışması](https://www.teknofest.org/tr/yarismalar/roket-yarismasi)** — Roketsan ve TÜBİTAK SAGE yürütücülüğündeki roket aviyonik ve ateşleme referansları.
* **[Roketsan DSH (Denizaltı Savunma Harbi) Roketi](https://www.roketsan.com.tr/tr/urunler/dsh)** — Su altı hedeflerine yönelik roket ve atıcı sisteminin resmi teknik sayfası.
* **[Roketsan AKYA Ağır Sınıf Torpido](https://www.roketsan.com.tr/tr/urunler/akya-yeni-nesil-agir-sinif-torpido)** — Su altı itki, sızdırmazlık ve güdüm mimarisinde ulusal referans torpido sistemi.
* **[TEKNOFEST-YARISMALAR (GitHub)](https://github.com/TEKNOFEST-YARISMALAR)** — TEKNOFEST yarışmalarına ait resmi açık kaynak kodlar ve başlangıç kaynakları.

### Türkiye Açık Kaynak Su Altı, Roket ve Yerli Donanım Depoları
* **[İTÜ AUV (GitHub Org)](https://github.com/itu-auv)** — İstanbul Teknik Üniversitesi Otonom Sualtı Sistemleri Takımı yazılım ve simülasyon depoları.
* **[İTÜ AUV TEKNOFEST Simulator](https://github.com/itu-auv/teknofest-simulator)** — TEKNOFEST su altı yarışmaları için ROS/Gazebo tabanlı açık kaynak simülasyon ortamı.
* **[İTÜ ROV (GitHub Org)](https://github.com/iturov)** — İTÜ ROV Takımı su altı aracı gömülü kontrol ve yazılım depoları.
* **[SeferCinar/awasome-teknofest](https://github.com/SeferCinar/awasome-teknofest)** — TEKNOFEST şartnameleri, simülatörleri, otopilot ve su altı kaynakları derlemesi.
* **[T3 Gemstone Resmi Dokümantasyonu](https://docs.t3gemstone.org)** — T3 Vakfı & Baykar yerli T3 Gemstone tek kart bilgisayarı SDK, ArduPilot ve ROS kurulum rehberi.
* **[T3 Gemstone (GitHub Org)](https://github.com/t3gemstone)** — Yerli donanım dosyaları, işletim sistemi imajları ve ROS robotik örnekleri.
* **[creatiny-team/teknofest-rov-gudu](https://github.com/creatiny-team/teknofest-rov-gudu)** — TEKNOFEST su altı yarışmaları için açık kaynaklı güdüm ve kontrol deposu.
* **[Mehmet6300/AUV-Hardware-Architecture](https://github.com/Mehmet6300/AUV-Hardware-Architecture)** — TEKNOFEST AUV/ROV sistemleri için açık kaynaklı güç dağıtımı ve elektronik şema deposu.
* **[koesan/Teknofest_roket_ana_aviyonik_kodu](https://github.com/koesan/Teknofest_roket_ana_aviyonik_kodu)** — MPU9250, BME280, GPS ve LoRa tabanlı TEKNOFEST roket uçuş bilgisayarı kodu.
* **[bahattinyunus/Teknofest_roket_Yer_istasyonu_yazilimi](https://github.com/bahattinyunus/Teknofest_roket_Yer_istasyonu_yazilimi)** — TEKNOFEST telemetri protokolüne uyumlu PyQt5 tabanlı gerçek zamanlı yer istasyonu.

---

## 2. 🌍 Uluslararası Su Altı Robotik Yarışmaları ve Takım Depoları

* **[RoboSub (RoboNation)](https://robonation.org/program/robosub/)** — Dünyanın en köklü üniversite düzeyindeki otonom su altı aracı yarışması.
* **[SAUVC (Singapur)](https://sauvc.org)** — Singapur Otonom Su Altı Aracı Yarışması kural setleri ve görev tanımları.
* **[RAMI (EU METRICS / NATO CMRE)](https://metricsproject.eu/rami-competition/)** — Açık deniz otonom su altı denetim ve müdahale robotiği yarışması.
* **[TAC Challenge (Norveç)](https://tacchallenge.com)** — Fiyort/açık deniz koşullarında otonom AUV/USV görev yarışması.
* **[MATE ROV Competition](https://materovcompetition.org)** — Marine Technology Society uluslararası su altı mühendisliği yarışması.
* **[International Submarine Races (ISR)](https://www.subrace.org)** — Saf torpido gövde hidrodinamiği ve düşük sürükleme optimizasyonu yarışması.
* **[ArduSub Resmi Dokümantasyonu](https://ardupilot.org/sub/)** — Su altı araçları için 6-DoF kontrol ve otonom görev otopilot dokümantasyonu.
* **[ArduPilot (GitHub)](https://github.com/ArduPilot/ardupilot)** — ArduSub çekirdek kontrol döngüleri ve EKF sensör füzyonu kaynak kodu.
* **[Cornell CUAUV Software](https://github.com/cuauv/software)** — Cornell Üniversitesi RoboSub takımının açık kaynak otonomi yığını.
* **[NTNU Vortex AUV](https://github.com/vortexntnu/vortex-auv)** — NTNU Vortex takımının ROS 2 tabanlı GNC (güdüm, seyrüsefer, kontrol) deposu.
* **[NUS Bumblebee AUV](https://github.com/bumblebeeauv)** — Singapur Ulusal Üniversitesi otonom su altı ve yüzey aracı yazılım organizasyonu.
* **[Duke Robotics RoboSub ROS](https://github.com/DukeRobotics/robosub-ros)** — Duke Üniversitesi AUV kontrol ve su altı görüntü işleme deposu.
* **[Stanford AUV (GitHub Org)](https://github.com/Stanford-AUV)** — Stanford Üniversitesi otonom su altı aracı yazılım ve donanım projeleri.

---

## 3. 🌊 Torpido AUV Hidrodinamiği, Fossen, X-Rudder & 6-DoF Simülatörler

### Temel Hidrodinamik, Myring Gövde ve Kontrol Teorisi
* **[Fossen – Marine Craft Hydrodynamics & Motion Control](https://wiley.fossen.biz)** — Thor I. Fossen'in 6-DoF deniz aracı dinamiği ve hareket kontrolü ders notları.
* **[Marine Systems Simulator (MSS)](https://github.com/cybergalactic/MSS)** — Fossen'in MATLAB/Octave uyumlu 6-DoF AUV modelleri ve GNC kütüphanesi.
* **[MSS-Capytaine](https://github.com/cybergalactic/MSS-Capytaine)** — Potansiyel akış çözücüsü ile ek kütle (*added mass*) ve sönümleme katsayısı hesaplayıcı.
* **[MIT OCW 2.20 / 13.021 Marine Hydrodynamics](https://ocw.mit.edu/courses/2-20-marine-hydrodynamics-13-021-spring-2005/)** — Potansiyel akış, sınır tabakası, ilave kütle ve kaldırma yüzeyi açık ders notları.
* **[Prestero (2001) – REMUS 100 6-DoF Tezi (MIT/WHOI)](https://hdl.handle.net/1721.1/65068)** — Torpido tipi AUV için 6-DoF doğrusal olmayan modelleme ve deniz testi doğrulama tezi.
* **[Myring (1976) – Eksenel Simetrik Gövde Makalesi](https://doi.org/10.1017/S000192590000768X)** — Düşük sürüklemeli torpido burun/gövde/kuyruk denklemlerinin özgün yayını.
* **[CANARDS/Myring-Hull](https://github.com/CANARDS/Myring-Hull)** — Myring gövde profili `(x, y)` koordinat üreteci.
* **[X-Rudder AUV Hareket Kontrolü ve Dağıtımı (Ocean Eng., 2017)](https://doi.org/10.1016/j.oceaneng.2017.03.053)** — X-dümen dinamik modeli ve 4 kanatçığa sanal moment dağıtımı.
* **[X-Rudder Hata Toleranslı Kontrol Dağıtımı (JPCS, 2023)](https://doi.org/10.1088/1742-6596/2674/1/012037)** — Kanatçık sıkışmasında kalan 3 yüzeye tork yeniden dağıtım yöntemi.
* **[ROS 2 AUV Controllers (`auv_controllers`)](https://github.com/Robotic-Decision-Making-Lab/auv_controllers)** — `ros2_control` uyumlu özel X-dümen kontrol dağıtım paketi.
* **[Fossen & Lekkas (2015) – Adaptif ILOS Güdüm](https://doi.org/10.1002/acs.2550)** — Okyanus akıntılarına karşı adaptif Integral Line-of-Sight (ILOS) yörünge takibi.
* **[Lekkas & Fossen (2014) – Eğrisel Yörüngeler İçin ILOS](https://doi.org/10.1109/TCST.2014.2306774)** — Kübik Hermite spline rotalarda kararlı ILOS güdüm yasası.

### 6-DoF AUV Simülatörleri ve Torpido Referans Depoları
* **[cybergalactic/PythonVehicleSimulator](https://github.com/cybergalactic/PythonVehicleSimulator)** — REMUS 100 ve torpido 6-DoF Python modelleri, PID/LOS güdüm ve 3B animasyon.
* **[patrykcieslak/stonefish](https://github.com/patrykcieslak/stonefish)** — C++ tabanlı gerçekçi hidrodinamik, optik ve sonar simülatörü.
* **[byu-holoocean/HoloOcean](https://github.com/byu-holoocean/HoloOcean)** — Unreal Engine üzerinde DVL, IMU, kamera ve sonar destekli su altı otonomi simülatörü.
* **[Field-Robotics-Lab/dave](https://github.com/Field-Robotics-Lab/dave)** — ROS/Gazebo tabanlı otonom su altı navigasyon ve test ortamı.
* **[uuvsimulator/uuv_simulator](https://github.com/uuvsimulator/uuv_simulator)** — Gazebo için standart Fossen hidrodinamik ve kanatçık eklentileri.
* **[smarc-project (KTH İsveç)](https://github.com/smarc-project)** — Torpido formlu SAM AUV simülasyonları ve GTSAM tabanlı durum kestirimi.
* **[MBARI LRAUV](https://www.mbari.org/technology/lrauv/)** & **[osrf/lrauv Gazebo Simülatörü](https://github.com/osrf/lrauv)** — Uzun menzilli torpido AUV mimarisi ve Gazebo fizik modelleri.
* **[MOOS-IvP Resmi Sitesi](https://www.moos-ivp.org/)** & **[MOOS-IvP GitHub](https://github.com/moos-ivp/moos-ivp)** — MIT LAMSS davranış tabanlı su altı otonomi çerçevesi.

---

## 4. 📐 Hidrofoil ve HAD (CFD) Analiz Araçları

* **[OpenFOAM](https://www.openfoam.com)** — Gövde direnci, kavitasyon ve kanatçık akış analizleri için açık kaynaklı HAD/CFD çözücüsü.
* **[XFOIL (MIT)](http://web.mit.edu/drela/Public/web/xfoil/)** — 2B panel yöntemiyle kanatçık kaldırma/sürükleme polar analizi.
* **[Airfoil Tools – NACA 0012](http://airfoiltools.com/airfoil/details?airfoil=n0012-il)** & **[NACA 0015](http://airfoiltools.com/airfoil/details?airfoil=naca0015-il)** — Torpido kontrol kanatçıkları için standart simetrik hidrofoil koordinat ve polarları.
* **[Airfoil Tools – NACA 4-Digit Generator](http://airfoiltools.com/airfoil/naca4digit)** — Özel kalınlık ve kamburluk oranlı NACA hidrofoil kesit üreticisi.
* **[QBlade](https://qblade.org)** — XFOIL + BEM (Blade Element Momentum) pervane ve kanatçık tasarım aracı.
* **[ParaView](https://www.paraview.org)** — OpenFOAM basınç dağılımı, akım çizgisi ve hız alanı 3B görselleştirme aracı.

---

## 5. ⚡ STM32F407, FreeRTOS, CMSIS-DSP ve ESP32-S3 Aviyonik

* **[STM32F407VG Datasheet (PDF)](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf)** — Pin dizilimi, bellek haritası ve elektriksel sınırlar.
* **[STM32F407 Reference Manual (RM0090)](https://www.st.com/resource/en/reference_manual/rm0090)** — Timer, DMA, SPI, I2C ve FPU kayıtçı (*register*) düzeyinde resmi kılavuz.
* **[ARM CMSIS-DSP (GitHub)](https://github.com/ARM-software/CMSIS-DSP)** & **[Resmi Dokümantasyon](https://arm-software.github.io/CMSIS-DSP/latest/index.html)** — Cortex-M4F donanımsal FPU hızlandırmalı matris, filtre ve FFT kütüphanesi.
* **[FreeRTOS Dokümantasyon Portalı](https://www.freertos.org/Documentation/)** & **[FreeRTOS-Kernel (GitHub)](https://github.com/FreeRTOS/FreeRTOS-Kernel)** — Deterministik gerçek zamanlı görev yönetimi, kuyruk (*Queue*) ve semafor mimarisi.
* **[ESP32-S3 Datasheet (PDF)](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf)** & **[Technical Reference Manual (PDF)](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)** — FOTA Wi-Fi köprüsü ve PSRAM kara kutu için resmi donanım belgeleri.
* **[ESP-IDF Programlama Rehberi (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/)** — Resmi ESP-IDF sürücü API'leri ve derleme araçları.

---

## 6. 🧭 Su Altı Sensörleri, Sensör Füzyonu (EKF/ESKF) ve Akustik (TDoA)

* **[Blue Robotics Bar30 Derinlik Sensörü Rehberi](https://bluerobotics.com/learn/bar-depth-pressure-sensor-guide/)** & **[MS5837-30BA Datasheet (PDF)](https://bluerobotics.com/wp-content/uploads/2016/01/Data-Sheet-MS5837-30BA.pdf)** — Basınç-sıcaklık kompanzasyon denklemleri ve I2C haberleşme detayları.
* **[BlueRobotics MS5837 C++ Kütüphanesi](https://github.com/bluerobotics/BlueRobotics_MS5837_Library)**, **[Python Kütüphanesi](https://github.com/bluerobotics/ms5837-python)** & **[Bar30 Açık Donanım](https://github.com/bluerobotics/Bar30-Pressure-Sensor)**.
* **[Bosch BNO055 Resmi Sayfası](https://www.bosch-sensortec.com/products/smart-sensors/bno055/)** & **[BNO055 SensorAPI (C)](https://github.com/boschsensortec/BNO055_SensorAPI)** — 9-eksenli akıllı IMU sürücü ve kuaterniyon/Euler füzyon kütüphanesi.
* **[TDK InvenSense ICM-42688-P Datasheet (PDF)](https://product.tdk.com/system/files/dam/doc/product/sensor/mortion-inertial/imu/data_sheet/ds-000347-icm-42688-p-v1.6.pdf)** — Ultra düşük gürültülü 6-eksenli yüksek frekanslı MEMS IMU.
* **[PX4-ECL (Estimation & Control Library)](https://github.com/PX4/PX4-ECL)** & **[PX4 EKF2 Ayar Kılavuzu](https://docs.px4.io/main/en/advanced_config/tuning_the_ecl_ekf.html)** — Platformdan bağımsız C++ EKF2/ESKF sensör füzyonu referansı.
* **[tannu64/Hydrophone-TDOA-Analysis](https://github.com/tannu64/Hydrophone-TDOA-Analysis)** — Hidrofon kalibrasyonu ve 3B TDoA akustik kaynak konumlandırma.
* **[JohnZacharyNash/HAL-Hydrophone-Acoustic-Localisation](https://github.com/JohnZacharyNash/HAL-Hydrophone-Acoustic-Localisation)** — AUV çoklu hidrofon dizisi ROS 2 lokalizasyon paketi.
* **[Abhicoder1999/TDOA-Hydrophones](https://github.com/Abhicoder1999/TDOA-Hydrophones)** — Su altı pinger tespiti için TDoA sinyal işleme deposu.

---

## 7. 🛡️ Sızdırmazlık, O-Ring, Basınç Gövdesi ve KiCad PCB Tasarımı

* **[Parker O-Ring Handbook (ORD 5700 PDF)](http://www.parker.com/literature/ORD%205700%20Parker_O-Ring_Handbook.pdf)** — Statik/dinamik O-ring kanal toleransları, sıkıştırma oranları ve elastomer seçimi altın standart kılavuzu.
* **[Blue Robotics WetLink Penetrator Kılavuzu](https://bluerobotics.com/learn/wetlink-penetrator-assembly-guide/)** — Epoksisiz, yüksek basınca dayanıklı su altı kablo geçiş montaj rehberi.
* **[Blue Robotics Su Geçirmez Gövde (WTE) Kılavuzu](https://bluerobotics.com/learn/watertight-enclosure)** — Basınç tüpü O-ring bakımı, vakum testi ve basınç tahliye valfi kullanımı.
* **[Blue Robotics Buoyancy Calculator](https://bluerobotics.com/learn/buoyancy-calculator/)** — Tatlı ve tuzlu suda etkileşimli sephiye hesaplama aracı.
* **[KiCad 9.0 Başlangıç](https://docs.kicad.org/9.0/en/getting_started_in_kicad/)**, **[Pcbnew](https://docs.kicad.org/9.0/en/pcbnew/)**, **[Eeschema](https://docs.kicad.org/9.0/en/eeschema/)** & **[PCB Calculator](https://docs.kicad.org/9.0/en/pcb_calculator/)** — 4 katmanlı marin aviyonik PCB şematik, yerleşim ve yol genişliği hesap kılavuzları.

---

## 8. 🚀 Model Roket Balistiği, Uçuş Bilgisayarları ve Sudan Çıkış (Water-Exit) Fiziği

<div align="center">
  <img src="../media/brand/stage2_yunuslama_launch.jpg" alt="Aşama-2 Yunuslama Su-Hava Faz Geçişi ve Model Roket Fırlatılışı" width="100%">
  <br>
  <em>Aşama-2 Yunuslama (+38° Pitch) ile Serbest Su Yüzeyini Terk Etme ve Kuru Hazneden Model Roket Ateşleme Faz Geçişi</em>
</div>

### Model Roket Simülasyonu, Kararlılık ve Motor Veritabanları
* **[OpenRocket](https://openrocket.info/)** & **[OpenRocket GitHub](https://github.com/openrocket/openrocket)** — Barrowman kararlılık analizi ve 6-DoF model roket uçuş simülatörü.
* **[RocketPy Dokümantasyon](https://docs.rocketpy.org/)** & **[RocketPy GitHub](https://github.com/RocketPy-Team/RocketPy)** — Python tabanlı yüksek doğruluklu 6-DoF yörünge ve Monte Carlo dağılım kütüphanesi.
* **[ThrustCurve.org](https://www.thrustcurve.org/)** — Estes ve Cesaroni dahil ticari motor itki eğrileri (`.eng`/`.rse`).
* **[NASA NTRS – Barrowman Kararlılık Denklemleri (PDF)](https://ntrs.nasa.gov/api/citations/20010047838/downloads/20010047838.pdf)** — Roketlerde basınç merkezi (CP) hesabının temel NASA teknik raporu (`NASA/TM-2001-209983`).
* **[NAR Model Rocket Safety Code](https://www.nar.org/safety-information/model-rocket-safety-code/)** & **[NAR HPR Safety Code](https://www.nar.org/safety-information/high-power-rocket-safety-code/)** — Ateşleme, misfire bekleme ve fırlatma sahası güvenlik standartları.
* **[Estes Rockets](https://estesrockets.com)** & **[Cesaroni Technology (CTI)](https://cesaroni.net)** — D/E/F/G sınıfı model roket motorları üretici teknik verileri.

### Açık Kaynak Roket Uçuş Bilgisayarları
* **[CATS Embedded (ETH / ARIS)](https://github.com/catsystems/cats-embedded)** & **[CATS Hardware](https://github.com/catsystems/cats-hardware)** — STM32 + FreeRTOS roket uçuş bilgisayarı yazılımı, piroteknik kontrol ve açık PCB şemaları.
* **[Altus Metrum](https://www.altusmetrum.org/)** & **[AltOS / AltosUI](https://altusmetrum.org/AltOS)** — Çift açılımlı (*dual-deploy*) açık donanım/yazılım roket işletim sistemi ve yer istasyonu.
* **[BPS.space Signal R2](https://bps.space/build-signal-r2)** & **[BPS.space Wiki](https://bps-space.github.io/)** — Roket kontrol teorisi, PID ve piroteknik ateşleme tasarım rehberi.
* **[SparkyVT HPR Flight Computer](https://github.com/SparkyVT/HPR-Rocket-Flight-Computer)** — Süreklilik kontrollü 4 piroteknik çıkışlı ve LoRa telemetrili açık kaynak uçuş bilgisayarı.

### Sudan Çıkış (Water-Exit) & Faz Geçişi Akademik Referansları
* **[Overview of Theory, Simulation, and Experiment of the Water Exit Problem (MDPI JMSE)](https://doi.org/10.3390/jmse12101764)** — Denizaltıdan fırlatılan füzelerin sudan çıkışında VOF/LES CFD ve deneysel etkileşimler.
* **[Energy-Optimal Control of a Submarine-Launched Cruise Missile (arXiv:2008.08068)](https://arxiv.org/abs/2008.08068)** — Su altı fırlatma ve sudan çıkış fazları için 6-DoF hareket ve enerji-optimal kontrol.
* **[Water Entry and Exit of 2D and Axisymmetric Bodies (arXiv:2103.15132)](https://arxiv.org/abs/2103.15132)** — Eksenel simetrik gövdelerin su-hava arayüzey geçişindeki doğrusal olmayan hidrodinamik yükleri.
* **[Closed-Loop Control of a Delta-Wing Aerial-Aquatic Vehicle (arXiv:1906.01532)](https://arxiv.org/abs/1906.01532)** — Sudan havaya geçiş (*trans-medium*) araçlarında durum kestirimi ve kapalı çevrim kontrol.
* **[NASA NTRS](https://ntrs.nasa.gov/)** & **[DTIC Teknik Raporlar Arşivi](https://apps.dtic.mil/)** — Sudan çıkış hidrodinamiği ve kavitasyon üzerine tasnif dışı açık rapor arşivleri.
