<!-- TEKNOFEST-REPOSITORY-NAME:START -->
> **Canonical repository:** `teknofest-su-alti-roketi-yildirim`
<!-- TEKNOFEST-REPOSITORY-NAME:END -->

<p align="center">
  <a href="https://www.teknofest.org/">
    <img src="https://img.shields.io/badge/TEKNOFEST_PROJECT-ARAT_DYNAMICS-0B3D91?style=for-the-badge" alt="TEKNOFEST Project by Arat Dynamics" />
  </a>
</p>

<div align="center">
  <img src="media/brand/banner_v2.png" alt="Su Altı Roketi Açık Kaynak Rehberi" width="100%">
  <br>
  <img src="media/brand/logo.png" alt="Logo" width="120">
  
  # 🌊 TEKNOFEST SU ALTI ROKETİ
  ### *Açık Kaynak Geliştirici Rehberi, Rakip Analizi ve Referans Aviyonik Mimarisi*
  ### *Advanced Autonomous Underwater Rocket Framework for All Teams*
  
  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
  [![CI Pipeline](https://github.com/bahattinyunus/teknofest-su-alti-roketi-yildirim/actions/workflows/ci.yml/badge.svg)](https://github.com/bahattinyunus/teknofest-su-alti-roketi-yildirim/actions/workflows/ci.yml)
  [![Platform: STM32F407](https://img.shields.io/badge/MCU-STM32F407VG%20%28ARM%20Cortex--M4F%29-007ACC?style=flat-square&logo=stmicroelectronics)](electronics/pinout.md)
  [![RTOS: FreeRTOS](https://img.shields.io/badge/RTOS-FreeRTOS%20%2B%20DMA-00A98F?style=flat-square)](docs/ENGINEERING_ANATOMY.md)
  [![FOTA: ESP32-S3](https://img.shields.io/badge/FOTA-ESP32--S3%20%28Web%20%26%20Blackbox%29-E94E32?style=flat-square)](docs/ENGINEERING_ANATOMY.md#5-kablosuz-güncelleme-mimarisi-esp32-s3-ile-fota-ve-kara-kutu-blackbox)
  [![Filter: ESKF](https://img.shields.io/badge/Filter-Zero--Allocation%20ESKF%20%28CMSIS--DSP%29-orange?style=flat-square)](docs/ENGINEERING_ANATOMY.md#c-template-tabanlı-kalman-filtresi-eskf)
  [![Target: All Teams](https://img.shields.io/badge/Audience-All%20TEKNOFEST%20Teams-success?style=flat-square)](#-bu-deponun-amacı-ve-açık-kaynak-vizyonu)

  ---
  
  **TEKNOFEST ve Roketsan Su Altı Roketi Yarışması**'na katılan tüm üniversite ve lise takımlarına, araştırmacılara ve mühendis adaylarına rehberlik etmek üzere kurulmuş **bağımsız ve açık kaynaklı bir referans geliştirme platformudur.**
</div>

---

## 📌 İçindekiler
1. [Bu Deponun Amacı ve Açık Kaynak Vizyonu](#-bu-deponun-amacı-ve-açık-kaynak-vizyonu)
2. [Kapsamlı Mühendislik Rehberi ve Vaka Analizi](#-kapsamlı-mühendislik-rehberi-ve-vaka-analizi)
3. [Öne Çıkan Referans Mimari Özellikleri](#-öne-çıkan-referans-mimari-özellikleri)
4. [Yarışma Konsepti, 2026 V1.6 Şartname Kısıtları ve Görev Profilleri](#-yarışma-konsepti-2026-v16-şartname-kısıtları-ve-görev-profilleri)
5. [🇹🇷 Yerel/Ulusal & 🌍 Küresel Yarışmalar ve Rakip Takımlar Analizi](#-yerelulusal--küresel-yarışmalar-ve-rakip-takımlar-analizi)
6. [🔍 Karşılaştırmalı Rakip ve Sistem Mimarisi Matrisi](#-karşılaştırmalı-rakip-ve-sistem-mimarisi-matrisi)
7. [💻 Açık Kaynak Global & Ulusal Referans Kod Depoları Kütüphanesi](#-açık-kaynak-global--ulusal-referans-kod-depoları-kütüphanesi)
8. [📐 Torpido Hidrodinamiği ve Kontrol Kanatçığı Analizi: Haç (+) vs X-Rudder (X)](#-torpido-hidrodinamiği-ve-kontrol-kanatçığı-analizi-haç--vs-x-rudder-x)
9. [🚀 Su-Hava Faz Geçişi ve Balistik Roket Ateşleme Fiziği](#-su-hava-faz-geçişi-ve-balistik-roket-ateşleme-fiziği)
10. [🔌 Referans Donanım ve Aviyonik Topolojisi](#-referans-donanım-ve-aviyonik-topolojisi)
11. [📡 FOTA (Firmware Over-The-Air) & Kara Kutu Akışı](#-fota-firmware-over-the-air--kara-kutu-akışı)
12. [⚙️ Modern Geliştirme Ortamı (VS Code + CMake + Ninja)](#️-modern-geliştirme-ortamı-vs-code--cmake--ninja)
13. [📂 Proje Dizin Yapısı](#-proje-dizin-yapısı)
14. [🏆 Mühendislik Karnesi (Tüm Takımlar İçin Do's & Don'ts)](#-mühendislik-karnesi-tüm-takımlar-için-dos--donts)
15. [💻 Simülasyon ve Testleri Çalıştırma](#-simülasyon-ve-testleri-çalıştırma)
16. [🤝 Katkıda Bulunma ve Lisans](#-katkıda-bulunma-ve-lisans)

---

## 💡 Bu Deponun Amacı ve Açık Kaynak Vizyonu

Su altı roketi konsepti; geleneksel ROV (Remotely Operated Vehicle) sistemlerinden, havuz tabanlı AUV'lerden ve klasik atmosferik model roketlerden köklü biçimde ayrılan, çok disiplinli ve hidrodinamik kısıtları son derece sert bir mühendislik sahasıdır. Dünyada ve Türkiye'de bu özgün konsepte yönelik açık kaynaklı mimari doküman, referans gömülü yazılım şablonu ve saha tecrübesi eksikliğini gidermek amacıyla bu bağımsız depo hayata geçirilmiştir.

> 🏆 **Vaka Analizi & Doğrulanmış Mimari:**  
> Depo içeriğindeki donanım topolojileri, FreeRTOS görev kurguları, FOTA kablosuz güncelleme protokolü ve C++ Template ESKF seyrüsefer algoritmaları; Roketsan Su Altı Roketi Yarışması'nda **Türkiye Birinciliği (Şampiyonluk)** elde eden İTÜ Sungur Takımı'nın ve sahada başarı gösteren diğer öncü ekiplerin gerçek saha tecrübeleri baz alınarak genelleştirilmiş ve tüm yarışmacı takımların kullanımına sunulmuştur.

---

## 📖 Kapsamlı Mühendislik Rehberi, Kaynak Kütüphanesi ve Vaka Analizi

> 🔗 Donanım tasarımından FreeRTOS DMA yapılandırmasına, I2C Bus Lock kriz yönetiminden FOTA mimarisine kadar tüm teknik ayrıntılar için ana raporu inceleyin:  
> **👉 [Şampiyon Roketin Mühendislik Anatomisi: STM32, FreeRTOS ve FOTA ile Su Altı Otonomisi](docs/ENGINEERING_ANATOMY.md)**
>
> 🌐 **110+ Doğrulanmış Mühendislik Kaynağı, Datasheet, Makale ve Açık Kaynak Repo Kütüphanesi:**  
> **👉 [TEKNOFEST 2026 Açık Kaynak Kütüphanesi ve Doğrulanmış Linkler](docs/OPEN_SOURCE_RESOURCES_AND_LINKS.md)**

<div align="center">
  <img src="media/brand/auv_rocket_cutaway.jpg" alt="800mm x 150mm Myring Su Altı Roketi Teknik Kesit Mimarisi" width="100%">
  <br>
  <em>800 mm × 150 mm Myring Torpido Gövde, Kuru Roket Haznesi, STM32F407 + ESP32-S3 Aviyonik, Balast ve X-Rudder 4 Kanatçık Mimarisi</em>
</div>

---

## 🚀 Öne Çıkan Referans Mimari Özellikleri

- **STM32F407VG Ana Uçuş Kontrolcüsü (FC):** 168 MHz ARM Cortex-M4F, donanımsal FPU ve CMSIS-DSP statik kütüphaneleriyle optimize edilmiş deterministik uçuş kontrol çekirdeği.
- **ESP32-S3 ile FOTA & Blackbox:** Gövde sızdırmazlığını bozmadan Wi-Fi üzerinden 128-byte chunk'larla kablosuz STM32 yazılım güncellemesi ve 8MB PSRAM üzerinde yüksek frekanslı kara kutu telemetri kaydı.
- **FreeRTOS & DMA Gatekeeper Mimarisi:** HAL kütüphanesinin bloklayan çağrılarını devre dışı bırakan, UART erişimlerini atomik ve thread-safe hale getiren Gatekeeper Task & Queue yapısı.
- **Zero-Allocation C++ Template ESKF:** Heap tahsisini sıfırlayan, heap fragmentation riskini yok eden Error State Kalman Filter (CMSIS-DSP destekli).
- **I2C Bus Lock Recovery (Saha Dayanıklılığı):** Tuzlu su ve elektriksel gürültü kaynaklı I2C kilitlenmelerinde SCL hattına 9 clock vurarak köle sensörün SDA hattını serbest bırakan donanımsal kurtarma mekanizması.
- **OS-Agnostic Sürücü Katmanı:** Hem FreeRTOS altında hem de bootloader/startup aşamasında tek kod tabanıyla çalışan function pointer delay callback mimarisi.
- **Yunuslama ve Roket Ateşleme Döngüsü:** 4 adet aerodinamik kontrol kanatçığıyla pitch-up (yunuslama) manevrası, su yüzeyine çıkış, mekanik kapak açılışı ve model roket otonom ateşleme sekansı.

---

## 🎯 Yarışma Konsepti, 2026 V1.6 Şartname Kısıtları ve Görev Profilleri

ROKETSAN yürütücülüğündeki **TEKNOFEST 2026 Su Altı Roket Yarışması (V1.6)**; standart ROV sistemlerinden farklı olarak kapsül atım ve torpido dinamiğine dayanır. Yan iticiler veya hovering yasaktır; yönelim kuyruktaki **4 simetrik kontrol kanatçığıyla** (`+` veya `X`), itki ise **net torku sıfırlayan** kuyruk pervane konfigürasyonuyla sağlanır.

### 2026 V1.6 Kritik Teknik ve Güvenlik Kısıtları
* **Boyut & Ebat Bonusu (30 Puan):** Maks. $1000\text{ mm}$ boy, $200\text{ mm}$ çap ($1000\times350\times350\text{ mm}$ yüzey zarfı). **Boy $\le 800\text{ mm}$ (+15 puan)** ve **Çap $\le 150\text{ mm}$ (+15 puan)**.
* **Basınç & Sızdırmazlık:** **10 m derinlik**, min. **1.5 Emniyet Katsayısı** (FEA/el hesabı KTR'de zorunlu), IP68 dış bağlantılar, motor kablolarında denizcilik epoksisi, 3D plastiğe diş açma yasağı (insert/helicoil şart).
* **İtki & Güvenlik:** 12 mm test çubuğu geçmeyecek pervane ızgarası, **ayrı Enerjilendirme ve Acil Durdurma butonları** ($50\times50\text{ mm}$ kırmızı etiket), enerjilendirmeden **en az 60 sn sonra** motor aktivasyonu, hareketten **10 sn önce** başlayan su altı pinger/buzzer, enerjik maddesiz mekanik kapak ayırma.
* **Puanlama (Toplam 1000 + <80 Bonus):** Rapor & Teknik Değerlendirme (**270**), Ebat (**30**), Aşama 1 (**300**, baraj: 150), Aşama 2 (**400** + <80 süre bonusu; ödül sıralaması için min. 300 puan şartı).

```mermaid
flowchart TD
    subgraph "Aşama 1: Otonom Seyir & Geri Dönüş (300 Puan / 3 dk)"
        G1_A["Başlangıç (2m Derinlik)"] -->|10m Düz Seyir → Süre Başlar| G1_B["50m+ Uzaklaşma"]
        G1_B -->|180° Dönüş Manevrası| G1_C["10m Bitiş Çizgisine Dönüş"]
        G1_C -->|Enerji Kes + Pozitif Sephiye| G1_D["Yüzeye Çıkış & Kurtarma (90 Puan)"]
    end

    subgraph "Aşama 2: Yunuslama & Roket Ateşleme (400+80 Puan / 1 dk)"
        G2_A["30m Kıyıya Dik Seyir"] -->|Güvenli Atış Bölgesi| G2_B["Yunuslama (> +30° Pitch)"]
        G2_B -->|Satha Güvenli Çıkış| G2_C["Enerjik Maddesiz Kapak Açma"]
        G2_C -->|Otonom Ateşleme| G2_D["Model Roket Fırlatılışı + Sızdırmazlık 🚀"]
    end
```

---

## 🇹🇷 Yerel/Ulusal & 🌍 Küresel Yarışmalar ve Rakip Takımlar Analizi

> 🔎 **2026 Şartnamesine Göre Detaylı Takım & Açık Kaynak Vaka Analizi için:**  
> 👉 **[docs/COMPETITOR_ANALYSIS_2026.md](docs/COMPETITOR_ANALYSIS_2026.md)**

### 1. 🇹🇷 Yerel ve Ulusal Yarışmalar ile Öne Çıkan Türk Takımları
* **TEKNOFEST & ROKETSAN Su Altı Roket Yarışması (Mavi Vatan):**
  * **İTÜ Sungur Roket Takımı (*Hayalet*):** 2025 Türkiye 3.sü, **2026 Türkiye 1.si** — iki görevi tam otonom tamamlayıp $+30^\circ$ yunuslama ile roket ateşleyen öncü ekip.
  * **BELUGA FoF (Adana ATÜ — *SEDASEF*):** **En Özgün Tasarım Ödülü** — balina yüzgeci tüberkül kanatçık ve toroidal pervane tasarımı.
  * **KGM Kuara SAR (Gazi Üni. — *Mavzer V2.0*):** **En İyi Takım Ruhu Ödülü** — 3D baskı odaklı hızlı prototipleme ve navtronik mimarisi.
  * **BTÜ MATRO (*Zemheri*)** (2026 KTR Türkiye 4.sü, Final 9.su), **GAÜN *Tulpar*** (2025-2026 üst üste finalist), **SARATECH**, **Genç Kalyon SAR**, **Kapsül Mavi Roket**, **Falcon SAR**.
* **TEKNOFEST İnsansız Su Altı Sistemleri (İSS / ASELSAN):**
  * **2025 İleri Kategori Podyum:** 1. *Kapsül Raclab Nova* (Konya Teknik), 2. *Kılavuz Aura AUV* (Kocaeli Üni.), 3. *Taluy Dynamics* (İTÜ).
  * **Köklü Üniversite Ekipleri:** **İTÜ AUV** (*Taluy*, *Turkuaz*), **İTÜ ROV** (*Pruva* — MATE ROV tecrübeli), **YTÜ** (*Velaryon* serisi), **ODTÜ** su altı takımları.
* **Çapraz Mühendislik Yarışmaları:** **TEKNOFEST Roket Yarışması** (piroteknik ateşleme, aviyonik, yer istasyonu) ve **TEKNOFEST İnsansız Deniz Aracı (İDA)** (deniz sızdırmazlığı, LOS güdüm).

### 2. 🌍 Uluslararası Benzer Yarışmalar
* **RoboSub (RoboNation / ONR, ABD):** 6-8 iticili açık çerçeveli AUV'ler; akustik pinger, görüntü işleme ve küçük torpido atımı. Öncü takımlar: *CUAUV (Cornell)*, *Stanford-AUV*, *BumblebeeAS (NUS)*, *AUV-IITB*, *DukeRobotics*, *UF-MIL*, *Vortex NTNU*.
* **SAUVC (IEEE OES, Singapur):** Kompakt, düşük maliyetli AUV'ler (*Hydronautics*, *OpenMantaClaus*).
* **RAMI (NATO CMRE, İtalya) & TAC Challenge (Norveç):** Gerçek açık deniz/fiyort koşullarında otonom denetim ve kenetlenme (*LABUST*, *Vortex NTNU*).
* **MATE ROV & International Submarine Races (ISR):** Yüksek güvenilirlikli su altı elektroniği (*Cabrillo*, *Murex*, *İTÜ ROV*) ve saf torpido gövde hidrodinamiği (*UMiami ASME*).

---

## 🔍 Karşılaştırmalı Rakip ve Sistem Mimarisi Matrisi

| Kriter | TEKNOFEST Su Altı Roketi | Klasik RoboSub AUV | SAUVC Robotları | Standart Endüstriyel ROV |
| :--- | :--- | :--- | :--- | :--- |
| **Gövde Formu** | **Torpido (Eksenel Simetrik)** | Açık İskelet (Kutu/Box-frame) | Kompakt Kutu / Katamaran | Ağır Çerçeve & Şamandıra Bloğu |
| **İtki Sistemi** | **1x BLDC Motor (Tek Yön)** | 6 - 8x Fırçasız İtici (Vektörel) | 4 - 6x İtici | 4 - 8x Güçlü İtici (Kablolu) |
| **Yönelim Kontrolü** | **4x Kanatçık (+ veya X Fin)** | İtici Diferansiyel Hızları | İtici Diferansiyel Hızları | İtici Diferansiyel Hızları |
| **Sürtünme Katsayısı ($C_d$)** | **$0.15 - 0.22$ (Çok Düşük)** | $0.80 - 1.30$ (Çok Yüksek) | $0.60 - 0.90$ (Yüksek) | $1.00 - 1.50$ (Aşırı Yüksek) |
| **Hovering (Askıda Kalma)** | **YASAK (Sıfır Hızda Kontrol Yok)** | Var (6-DoF Tam Kontrol) | Var (Derinlik Sabitleme) | Var (Kablolu Sürekli Güç) |
| **Seyir Hızı** | **$2.0 - 3.5\text{ m/s}$ (Yüksek Hız)** | $0.5 - 1.2\text{ m/s}$ | $0.4 - 0.8\text{ m/s}$ | $0.5 - 1.5\text{ m/s}$ |
| **Yunuslama (Pitching) Manevrası** | **Zorunlu ($30^\circ - 50^\circ$ Dinamik)** | Opsiyonel / Düz Eğim | Nadir | Yok (Daima Yatay) |
| **Faz Geçişi (Su $\rightarrow$ Hava)** | **Var (Yüzey Gerilimi Yırtma)** | Yok | Yok | Yok |
| **Faydalı Yük** | **Kuru Hazneli Model Roket** | Pnömatik Torpido / Marker | Plastik Top Bırakma | Hidrolik/Elektrik Manipülatör |
| **Uçuş Kontrolcüsü (FC)** | **STM32F407 (Hard Real-Time RTOS)** | Jetson / NUC + Pixhawk/Teensy | Raspberry Pi + Arduino | Topside PC + PLC / STM32 |
| **Zamanlama Determinizmi** | **Mikrosaniye Seviyesi (FreeRTOS)** | Milisaniye (ROS/ROS 2 Linux) | Milisaniye (ROS / Linux) | Milisaniye Seviyesi |
| **Kablosuz Saha Bakımı** | **FOTA (Wi-Fi 128-byte chunk)** | Ethernet Kablosu / SSH | Wi-Fi / SSH | Fiber Optik / Bakır Tether |

---

## 💻 Açık Kaynak Global & Ulusal Referans Kod Depoları Kütüphanesi

Dünya genelinde ve Türkiye'de üniversite takımlarının, araştırma enstitülerinin ve açık kaynak topluluklarının yayımladığı, su altı roketi geliştirme sürecinde doğrudan referans alınabilecek seçkin depolar:

### 1. Torpido Formlu AUV, 6-DoF Hidrodinamik ve GNC (En Doğrudan Referanslar)
* **[cybergalactic/PythonVehicleSimulator](https://github.com/cybergalactic/PythonVehicleSimulator) & [FossenHandbook](https://github.com/cybergalactic/FossenHandbook):** Thor I. Fossen (NTNU) tarafından hazırlanan, içerisinde doğrudan **`torpedo.py`** ve **`remus100.py`** 6-DoF doğrusal olmayan hidrodinamik ve kanatçık kontrol modellerini barındıran altın standart kütüphane.
* **[smarc-project](https://github.com/smarc-project) (KTH İsveç — SAM & Lolo AUV):** Torpido formlu, eş eksenli ters yönlü çift pervaneli ve LCG/TCG trim kontrollü SAM AUV'nin ROS/ROS 2 kontrol ve Stonefish simülasyon depoları.
* **[MBARI LRAUV](https://github.com/mbari-org) & [MOOS-IvP](https://github.com/moos-ivp) (MIT):** Uzun menzilli torpido AUV'ler (Tethys, REMUS, Bluefin) için C++ otonomi ve güdüm mimarileri.
* **[dsor-isr](https://github.com/dsor-isr) & [COLA2 (UdG)](https://github.com/udg-cirs):** Akış çizgili AUV'ler için katmanlı GNC yığınları.
* **[shahab199271/Modeling-and-Simulation-of-an-Autonomous-Underwater-Vehicle--Matlab-and-Python](https://github.com/shahab199271/Modeling-and-Simulation-of-an-Autonomous-Underwater-Vehicle--Matlab-and-Python):** MATLAB/Python 6-DoF AUV hidrodinamik ve kontrolcü modellemesi.

### 2. Gömülü Uçuş Bilgisayarı (STM32/C++), ESKF ve Roket Ateşleme/Balistik
* **[catsystems/cats-embedded](https://github.com/catsystems/cats-embedded):** ETH Zürich ARIS kökenli STM32 + FreeRTOS tabanlı roket uçuş bilgisayarı firmware'i, durum makinesi (FSM), piroteknik ateşleme ve kara kutu kaydı.
* **[AltusMetrum/altos](https://github.com/AltusMetrum/altos):** Yüksek güçlü roketler için açık kaynak işletim sistemi ve güvenli ateşleme mantığı.
* **[PX4/PX4-ECL](https://github.com/PX4/PX4-ECL):** Donanımdan bağımsız C++ EKF2/ESKF sensör füzyonu kütüphanesi.
* **[RocketPy-Team/RocketPy](https://github.com/RocketPy-Team/RocketPy) & [OpenRocket/openrocket](https://github.com/OpenRocket/openrocket):** Su yüzeyinden çıkış sonrası model roketin 6-DoF yörünge, kararlılık (CG/CP) ve Monte Carlo analizi.
* **[koesan/Teknofest_roket_ana_aviyonik_kodu](https://github.com/koesan/Teknofest_roket_ana_aviyonik_kodu) & [atalayroket/atalay_aviyoniksistem](https://github.com/atalayroket/atalay_aviyoniksistem):** TEKNOFEST Roket Yarışması aviyonik ve yer istasyonu örnekleri.

### 3. Su Altı Fizik Simülatörleri
* **[patrykcieslak/stonefish](https://github.com/patrykcieslak/stonefish) & [stonefish_ros2](https://github.com/patrykcieslak/stonefish_ros2):** C++ / Bullet tabanlı gerçekçi hidrodinamik ve optik simülatörü.
* **[BYU-HoloOcean](https://github.com/BYU-HoloOcean) & [Field-Robotics-Lab/dave](https://github.com/Field-Robotics-Lab/dave):** Unreal Engine ve Gazebo tabanlı yüksek doğruluklu AUV simülasyon ortamları.
* **[uuvsimulator/uuv_simulator](https://github.com/uuvsimulator/uuv_simulator) & [mathworks-robotics/RoboSub-Virtual-Environment](https://github.com/mathworks-robotics/RoboSub-Virtual-Environment):** Gazebo/ROS ve MATLAB/Simulink 6-DoF simülasyonları.

### 4. 🇹🇷 Türkiye'den Açık Kaynak Su Altı & TEKNOFEST Depoları
* **[itu-auv/teknofest-simulator](https://github.com/itu-auv/teknofest-simulator) & [uuv-simulator-guide](https://github.com/itu-auv/uuv-simulator-guide):** İTÜ AUV'nin TEKNOFEST su altı simülatörü ve rehberi.
* **[iturov](https://github.com/iturov):** İTÜ ROV takımının MATE ROV araç yazılım depoları.
* **[ersozberk/underwater-robotics-research](https://github.com/ersozberk/underwater-robotics-research) & [Mehmet6300/AUV-Hardware-Architecture](https://github.com/Mehmet6300/AUV-Hardware-Architecture):** Görüntü işleme, sensör füzyonu ve TEKNOFEST AUV güç/donanım mimarisi.
* **[SeferCinar/awasome-teknofest](https://github.com/SeferCinar/awasome-teknofest) & [T3 Gemstone Docs](https://t3-foundation.github.io/gemstone-docs/):** TEKNOFEST açık kaynak derlemeleri ve yerli donanım dokümantasyonu.

### 5. Akustik Konumlandırma (Hidrofon/TDOA) & Uluslararası Yarışma Takımları
* **Akustik & Navigasyon:** [rsasaki0109/aqua_localization](https://github.com/rsasaki0109/aqua_localization) (ROS 2 DVL+IMU+Derinlik), [JohnZacharyNash/HAL-Hydrophone-Acoustic-Localisation](https://github.com/JohnZacharyNash/HAL-Hydrophone-Acoustic-Localisation), [Abhicoder1999/TDOA-Hydrophones](https://github.com/Abhicoder1999/TDOA-Hydrophones), [VarunPwr/Hydrophone](https://github.com/VarunPwr/Hydrophone) (C MUSIC DOA), [ucnl/WAYU](https://github.com/ucnl/WAYU).
* **RoboSub / SAUVC / MATE / RAMI Takımları:** [cuauv/software](https://github.com/cuauv/software) (Cornell), [Stanford-AUV/robosub](https://github.com/Stanford-AUV/robosub), [DukeRobotics/robosub-ros2](https://github.com/DukeRobotics/robosub-ros2), [gt-marine-robotics-group/Pontus](https://github.com/gt-marine-robotics-group/Pontus), [auv-iitb](https://github.com/auv-iitb), [BumblebeeAS](https://github.com/BumblebeeAS) (NUS), [mcgill-robotics/auv-embedded-2026](https://github.com/mcgill-robotics/auv-embedded-2026), [uf-mil/mil](https://github.com/uf-mil/mil), [osu-uwrt/riptide_release](https://github.com/osu-uwrt/riptide_release), [vortexntnu/vortex-auv](https://github.com/vortexntnu/vortex-auv), [hydronautics-team/stingray](https://github.com/hydronautics-team/stingray), [OpenMantaClaus](https://github.com/OpenMantaClaus), [murexrobotics/murex-2024](https://github.com/murexrobotics/murex-2024), [labust/rami-marine-deployment](https://github.com/labust/rami-marine-deployment), [ArduSub](https://github.com/ArduPilot/ardupilot/tree/master/ArduSub).

---

## 📐 Torpido Hidrodinamiği ve Kontrol Kanatçığı Analizi: Haç (+) vs X-Rudder (X)

<div align="center">
  <img src="media/diagrams/x_rudder_vs_cruciform.svg" alt="Haç (+) vs X-Rudder (X) Kontrol Kanatçığı Mimarisi" width="100%">
</div>

Torpido gövdeli araçlarda kontrol momentleri, kanatçıklar üzerinden geçen akışkan hızının ürettiği kaldırma kuvveti ($L$) ile oluşturulur:

$$L = \frac{1}{2} \rho v_x^2 A_{fin} C_L(\alpha)$$

Burada $v_x$ aracın ileri hızı, $A_{fin}$ kanatçık ıslak alanı, $\alpha$ ise hücum açısıdır. Araç dururken ($v_x = 0$) kaldırma kuvveti sıfırdır; bu nedenle torpido formunda yönelim ancak araç hareket halindeyken mümkündür.

```text
       HAÇ (+) KONFİGÜRASYONU                 X-RUDDER (X) KONFİGÜRASYONU
       
               [Fin 1] (Üst Dümen)               \ (Fin 1)     / (Fin 2)
                 |                                \           /
    [Fin 3] ---- + ---- [Fin 4]                     \       /
    (Yatay)      |      (Yatay)                       \   /
               [Fin 2] (Alt Dümen)                      X
                                                      /   \
                                                    /       \
                                                  /           \
                                                / (Fin 3)     \ (Fin 4)
```

### Derinlemesine Karşılaştırma:

| Özellik | Haç (+) Konfigürasyonu | X-Rudder (X) Konfigürasyonu |
| :--- | :--- | :--- |
| **Eksen Bağımsızlığı** | Tamamen Bağımsız (Yatay finler $\rightarrow$ Pitch, Dikey finler $\rightarrow$ Yaw). | Kuple (Her fin aynı anda hem Pitch hem Yaw momenti üretir). |
| **Kontrol Algoritması** | Doğrudan PID (Basit ve Ayrık). | Kontrol Dağıtım Matrisi (Control Allocation Matrix) gerektirir. |
| **Maksimum Dönüş Otoritesi** | Yalnızca 2 fin ilgili eksende tork üretir. | **4 finin tamamı** aynı anda tek eksende tork üretebilir (%40 daha yüksek tork). |
| **Kanat Alanı Tasarrufu** | Daha büyük fin alanı gerektirir ($C_d$ sürtünmesi artar). | Yaklaşık %10-15 daha küçük finlerle aynı manevra kabiliyeti. |
| **Arıza Toleransı (FDI)** | Bir dikey fin sıkışırsa dümen hakimiyeti neredeyse biter. | **Bir fin bozulsa dahi**, kalan 3 fin matematiksel olarak aracı güvenle yönetir. |
| **Havuz Tabanı Çarpma Riski** | Yüksek (Alt dikey fin sığ suda tabana çarpabilir). | **Düşük** (Diyagonal yerleşim sayesinde alt merkez boştur). |
| **İstenmeyen Roll Kuplajı** | Yok denecek kadar azdır. | Manevra anında gövdede istenmeyen dönme (roll) momenti oluşabilir. |

### X-Rudder Kontrol Dağıtım Matrisi (Control Allocation)

X konfigürasyonunda kontrolcünün ürettiği sanal momentler ($\tau_{pitch}, \tau_{yaw}, \tau_{roll}$), her bir kanatçığın sapma açısına ($\delta_1, \delta_2, \delta_3, \delta_4$) şu dönüşüm matrisi ile aktarılır:

$$\begin{bmatrix} \delta_1 \\ \delta_2 \\ \delta_3 \\ \delta_4 \end{bmatrix} = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & -1 & 1 \\ 1 & 1 & -1 \\ -1 & -1 & -1 \\ -1 & 1 & 1 \end{bmatrix} \begin{bmatrix} \tau_{pitch} \\ \tau_{yaw} \\ \tau_{roll} \end{bmatrix}$$

---

## 🚀 Su-Hava Faz Geçişi ve Balistik Roket Ateşleme Fiziği

<div align="center">
  <img src="media/brand/stage2_yunuslama_launch.jpg" alt="Aşama-2 Yunuslama Su-Hava Faz Geçişi ve Roket Ateşleme" width="100%">
  <br>
  <em>Aşama-2 Yunuslama (+38° Pitch) ile Su Yüzeyinden Çıkış ve Model Roket Otonom Ateşleme Sekansı</em>
</div>

Yarışmanın en kritik etabı olan **Görev 2 (Yunuslama ve Model Roket Ateşleme)**, akışkanlar mekaniği ile atmosferik balistik faz geçişinin kesiştiği alandır:

```mermaid
sequenceDiagram
    participant SARA as Su Altı Roketi
    participant KAPAK as Mekanik Kapak
    participant ROKET as Model Roket Motoru
    
    Note over SARA: 30m Su Altı Seyri (1.5m Derinlik)
    SARA->>SARA: Finler Pitch-Up Açısına Çekilir (+25°)
    Note over SARA: Yunuslama Hareketi (Su Sathına Doğru Tırmanış)
    SARA->>SARA: Yüzey Gerilimi Yırtılır & Burun Su Üstüne Çıkar
    SARA->>SARA: Ana Motor Kapatılır (Trim Açısı: 35°-45°)
    SARA->>KAPAK: Servo Tetiklenir (Sızdırmaz Kapak Açılır)
    Note over SARA: Kuru Hazne Doğrulaması (Safe-to-Arm Interlock)
    SARA->>ROKET: Elektronik Ateşleyiciye (E-Match) Akım Verilir
    ROKET->>ROKET: Katı Yakıt Ateşlenir ve Roket Gökyüzüne Fırlar! 🚀
```

### Kritik Fiziksel Parametreler:
1. **Ağırlık Merkezi (CG) ve Sephiye Merkezi (CB) Dengesi:**
   Aracın su altındaki dikey stabilitesi hidrostatik düzeltme torkuna bağlıdır:
   $$M_{restoring} = \rho_{su} \cdot V \cdot g \cdot \overline{BG} \cdot \sin(\theta)$$
   Burada $\overline{BG}$, sephiye merkezi ($CB$) ile ağırlık merkezi ($CG$) arasındaki dikey mesafedir. Aracın alabora olmaması için $CB$'nin daima $CG$'nin üzerinde ($z_{CB} < z_{CG}$) olması şarttır.
2. **Yüzey Gerilimi ve İlave Kütle (Added Mass) Ayrılması:**
   Burun konisi su sathını terk ederken anlık hidrodinamik direnç değişimi yaşanır. Aracın geri tepmemesi için yunuslama manevrasına pozitif bir hız momentumuyla ($v_x \ge 1.8\text{ m/s}$) girilmelidir.
3. **Safe-to-Arm Güvenlik Kilidi:**
   Model roket motorunun su altındayken yanlışlıkla ateşlenmesini önlemek için uçuş yazılımında çift aşamalı yazılımsal güvenlik kilidi bulunur:
   * Basınç sensöründen okunan derinlik değeri $< 0.05\text{ m}$ olmalıdır.
   * IMU pitch yönelimi $30^\circ \le \theta \le 55^\circ$ aralığında kararlı kalmalıdır.

---

## 🔌 Referans Donanım, Marin PCB ve Basınç Gövdesi Topolojisi

<div align="center">
  <img src="media/brand/marine_avionics_pcb_stack.jpg" alt="4 Katmanlı Marin Aviyonik PCB Yığını ve Akrilik Basınç Gövdesi" width="49%">
  <img src="media/brand/subsea_pressure_hull_exploded.jpg" alt="150mm Çift O-Ring Basınç Gövdesi Patlatılmış CAD Görünümü" width="49%">
  <br>
  <em>Sol: Akrilik basınç tüpü içinde 4 katmanlı marin PCB yığını (STM32 + ESP32 + IMU) &nbsp;|&nbsp; Sağ: Çift Viton O-Ring ve WetLink penetratörlü alüminyum kapak patlatılmış CAD görünümü</em>
</div>

<div align="center">
  <br>
  <img src="media/diagrams/stm32_freertos_fota_architecture.svg" alt="STM32F407 FreeRTOS ESP32-S3 FOTA ve 2026 V1.6 Güvenlik Mimarisi" width="100%">
</div>

Tüm takımlar için önerilen Uçuş Kontrol Kartı (FC) topolojisi; sahada karşılaşılabilecek tüm kriz senaryolarına karşı yedekli donanımsal hatlar ve izole güç katmanı ile kurgulanmalıdır.

```mermaid
graph TD
    subgraph "Güç Katmanı"
        BATT[Li-Po Batarya 4S] --> BMS[BMS & Akım Sensörü]
        BMS --> REG_5V[5V İzole LDO / Buck]
        BMS --> REG_PWR[ESC & Servo Güç Rayı]
    end

    subgraph "Aviyonik Kontrol Kartı (Referans Mimari)"
        STM32[STM32F407VG - Ana İşlemci 168MHz]
        ESP32[ESP32-S3 - FOTA & Blackbox]
        IMU[BNO055 9-DoF IMU]
        PRESS[MS5837 Basınç / Derinlik]
        MAESTRO[Maestro UART-to-PWM Entegresi]
        REDUNDANT[Yedek UART / I2C / SWD / DFU]
    end

    subgraph "Eyleyiciler (Actuators)"
        SERVOS[4x Kontrol Kanatçığı Servoları]
        BLDC[Ana Fırçasız Motor & ESC]
        HATCH[Kapak Açma Servosu]
        IGNITER[Roket Ateşleme Rölesi]
    end

    REG_5V --> STM32
    REG_5V --> ESP32
    ESP32 <-->|UART USART6 & nRESET| STM32
    STM32 <-->|I2C1 DMA + 9-Clock Recovery| IMU
    STM32 <-->|I2C1 DMA + 9-Clock Recovery| PRESS
    STM32 -->|UART1 DMA / Gatekeeper Queue| MAESTRO
    MAESTRO --> SERVOS
    MAESTRO --> BLDC
    STM32 --> HATCH
    STM32 --> IGNITER
```

Detaylı pin konfigürasyonu ve donanım hatları için [electronics/pinout.md](electronics/pinout.md) dosyasına göz atın.

---

## 📡 FOTA (Firmware Over-The-Air) & Kara Kutu Akışı

Saha testlerinde gövde sızdırmazlık vidalarını açmadan saniyeler içinde yeni yazılım yüklenmesini sağlayan mimari:

```mermaid
sequenceDiagram
    participant PC as Mühendislik Bilgisayarı
    participant ESP as ESP32-S3 (AP & Web Server)
    participant STM as STM32F407VG (Bootloader)

    PC->>ESP: Wi-Fi üzerinden .bin yükle
    ESP->>ESP: CRC32 Doğrulaması yap
    ESP->>STM: nRESET pinini LOW'a çek (Donanımsal Reset)
    STM->>STM: 0x08000000 Custom Bootloader Başlat
    ESP->>STM: 0x7F Senkronizasyon Baytı (USART6)
    loop 128-Byte Parçalar (Chunks)
        ESP->>STM: 128 Byte Payload
        STM->>STM: Flash Belleğe Yaz (0x08010000+)
        STM-->>ESP: ACK (0x06) Baytı
    end
    STM->>STM: VTOR Kaydır & 0x08010000 App Adresine Zıpla
```

---

## ⚙️ Modern Geliştirme Ortamı (VS Code + CMake + Ninja)

STM32CubeIDE'nin hantallığını aşmak için takımlara tavsiye edilen modern gömülü araç zinciri:

* **Derleyici:** ARM GNU Toolchain (`arm-none-eabi-gcc` / `g++`)
* **Derleme Sistemi:** CMake + Ninja (3 kat daha hızlı artımlı derleme)
* **Intellisense:** Clangd (`compile_commands.json` ile `#ifdef` dostu sembol çözümleme)
* **Canlı Hata Ayıklama:** Cortex-Debug + SVD (System View Description) üzerinden anlık register takibi
* **Profilleme:** Segger SystemView & RTT ile FreeRTOS context-switching ve ISR jitter analizi

```bash
# Firmware yapılandırma (PCB donanım hedefi ile)
cd firmware
cmake -B build -G Ninja -DTARGET_HARDWARE=PCB

# Derleme
ninja -C build
```

---

## 🖥️ Yer Kontrol İstasyonu (GCS) ve Telemetri Dashboard'u

Takımların havuz ve deniz testlerinde aracı gerçek zamanlı izleyebilmesi veya görev sonrası kara kutu (Blackbox) loglarını oynatabilmesi için sıfır harici bağımlılıkla çalışan havacılık standardında bir Web GCS paneli geliştirilmiştir:

* **Yapay Ufuk Göstergesi (ADI):** Pitch ve Roll yönelimini anlık $50\text{ Hz}$ hızla görselleştiren HTML5 Canvas göstergesi.
* **Manyetik Pusula & Derinlik:** Seyir yönelimi (Heading) ve milimetrik derinlik sütunu.
* **X-Rudder Aktüatör İzleyici:** 4 kanatçığın sapma açıları ($\delta_1, \delta_2, \delta_3, \delta_4$) ve PWM mikrosaniye sinyalleri.
* **Safe-to-Arm Emniyet Kilidi:** Basınç ve yönelim çift koşulu sağlandığında yeşile dönen görsel ateşleme kilidi göstergesi.

```bash
# Web tabanlı GCS Dashboard'unu başlatma (http://localhost:8080)
python src/gcs/dashboard.py
```

---

## 🌊 6-DoF Doğrusal Olmayan Hidrodinamik Simülasyon, Balistik & Yapısal Analiz

<div align="center">
  <img src="media/diagrams/stage1_stage2_6dof_trajectory.svg" alt="Kapalı Çevrim 6-DoF Aşama-1 ve Aşama-2 Görev Yörüngeleri" width="100%">
  <br><br>
  <img src="media/diagrams/rocket_ballistics_and_hull_safety.svg" alt="Aşama-2 Model Roket Balistik Yörüngeleri ve 10m Basınç Gövdesi Emniyet Katsayıları" width="100%">
</div>

Naval mimaride uluslararası standart olan **Fossen (2011)** su altı hareket denklemleri temel alınarak 6 serbestlik dereceli (Surge, Sway, Heave, Roll, Pitch, Yaw) simülasyon ortamı kurgulanmıştır:

$$\mathbf{M}_{total} \dot{\mathbf{\nu}} + \mathbf{C}(\mathbf{\nu})\mathbf{\nu} + \mathbf{D}(\mathbf{\nu})\mathbf{\nu} + \mathbf{g}(\mathbf{\eta}) = \mathbf{\tau}$$

* **İlave Kütle ($\mathbf{M}_A$):** Deplasman suyunun atalet etkileri ($X_{\dot{u}}, Y_{\dot{v}}, Z_{\dot{w}}, K_{\dot{p}}, M_{\dot{q}}, N_{\dot{r}}$).
* **Hidrostatik Restorasyon:** Ağırlık ($W$) ile Sephiye ($B$) merkezleri arasındaki dikey stabilite ($z_g > z_b$).
* **Kuple X-Rudder Dinamiği:** İleri hız ($u$) dinamik basıncına bağlı olarak 4 kanatçığın ürettiği Pitch, Yaw ve Roll momentleri.

```bash
python sim/six_dof_dynamics.py
```

---

## 📂 Proje Dizin Yapısı

```text
teknofest-su-alti-roketi-yildirim/
├── .github/
│   └── workflows/ci.yml         # GitHub Actions otomatik test ve CI/CD hattı
├── docs/
│   ├── ENGINEERING_ANATOMY.md           # Şampiyon Roketin Mühendislik Anatomisi (Detaylı Vaka Raporu)
│   ├── COMPETITOR_ANALYSIS_2026.md      # 2026 V1.6 Şartnamesi Odağında En Yakın Takımlar & Açık Kaynak Analizi
│   ├── OPEN_SOURCE_RESOURCES_AND_LINKS.md # 110+ Doğrulanmış Datasheet, Makale, Simülatör ve GitHub Link Kütüphanesi
│   ├── specs/                           # Yarışma şartnameleri (Roketsan 2026 V1.6)
│   └── reports/                         # OTR, KTR ve Final tasarım rapor şablonları
├── firmware/                    # STM32F407VG + FreeRTOS + FOTA Üretim Kodları
│   ├── include/                 # Header dosyaları (ESKF, Control Allocation, PID, Sürücüler)
│   ├── src/                     # C/C++ kaynak kodları (Gatekeeper, Görev Yöneticisi)
│   ├── esp32_s3_firmware/       # ESP32-S3 FOTA Wi-Fi Server & PSRAM Blackbox
│   └── CMakeLists.txt           # Modüler derleme mimarisi
├── electronics/
│   ├── BOM.md                   # Kapsamlı Aviyonik Malzeme Listesi (Fiyat, Kılıf, Parça Kodları)
│   ├── pinout.md                # STM32F407 & ESP32-S3 referans pin haritası
│   ├── schematics/              # Güç dağıtımı, opto-izolasyon ve filtre devreleri
│   └── pcb/                     # 4 katmanlı marin PCB tasarım ve üretim kılavuzu
├── design/
│   ├── MECHANICAL_DESIGN_GUIDE.md # Myring torpido geometrisi ve O-Ring conta kanalı hesabı
│   └── HATCH_AND_ROCKET_POD.md    # Kuru roket bölmesi, mekanik kapak ve ateşleme güvenliği
├── analysis/                    # Mühendislik Analiz ve Hesaplama Araçları
│   ├── ballistics/              # Aşama 2 su-hava faz geçişi ve model roket yörünge/stabilite analizi
│   ├── hydrostatics/            # Sephiye, CG/CB metasantrik kararlılık ve balast trim hesabı
│   ├── scoring/                 # 2026 V1.6 resmi puanlama, ebat bonusu ve baraj hesaplayıcı
│   ├── propulsion/              # İtki-sürüklenme eşleşmesi ve Li-Po enerji bütçesi
│   ├── structural/              # Basınç gövdesi gerilme ve elastik burkulma analizi
│   └── cfd/                     # Kontrol kanatçığı kaldırma/sürüklenme poları & servo torku
├── scripts/                     # Geliştirici ve Saha Operasyon Betikleri
│   ├── build_firmware.py        # Çapraz platform CubeIDE/Ninja otomatik derleyici
│   └── flash_fota.py            # Wi-Fi üzerinden kablosuz FOTA ve kara kutu indirme aracı
├── sim/
│   ├── mission_simulator.py     # Görev 1 & Görev 2 kinematik görev simülatörü
│   ├── six_dof_dynamics.py      # 6-DoF Fossen (RK4 + Coriolis + akıntı + stall) dinamik modeli
│   ├── closed_loop_6dof_sim.py  # Kapalı çevrim 6-DoF SIL simülatörü (ILOS + PID + X-Rudder + Interlock)
│   └── monte_carlo_runner.py    # Akıntı, itki sapması ve kanatçık arızası için Monte Carlo doğrulama
├── src/
│   ├── navigation/              # ESKF, PID, ILOS Güdüm, Arıza Toleranslı X-Rudder, Safe-to-Arm, Akustik
│   └── gcs/                     # Web GCS Dashboard (--6dof), CRC-16 FOTA Protokolü ve Blackbox parser
└── tests/                       # 46 Python birim testi + Yerel C/C++ Firmware Host Testleri (100% Pass)
```

---

## 🏆 Mühendislik Karnesi (Tüm Takımlar İçin Do's & Don'ts)

| Yapılması Gerekenler (Do's) | Kaçınılması Gerekenler (Don'ts) |
| :--- | :--- |
| **Sensör Birleştirme:** Tüm sensörleri tek bir IO task'ı altında toplayıp Getter/Setter ile dağıtmak. | **Over-Tasking:** Her sensör için ayrı Task açıp işlemciyi Context Switch yüküne boğmak. |
| **Thread-Safe Haberleşme:** Görevler arası veri aktarımında Queue ve Semaphore kullanmak. | **Kritik Bölge Suistimali:** Değişken paylaşımlarında `portENTER_CRITICAL()` ile kesmeleri kapatmak. |
| **Bütünleşik Watchdog:** Task sağlıklarını 100 ms yenileme pencereli Software Watchdog ile izlemek. | **Teşhis Eksikliği:** HardFault handler'ları boş bırakmak ve register dökümünü ihmal etmek. |
| **Modern C++:** Tüm katmanları baştan C++ OOP, RAII ve Template yapılarıyla kurgulamak. | **Sabit dt Varsayımı:** `vTaskDelay` sürelerinin mükemmel sabitliğine güvenmek (Donanımsal Timer ile dt ölçülmeli). |

---

## 💻 Simülasyon, Analiz ve Testleri Çalıştırma

```bash
# Tüm Python birim testlerini koşturma (46 test, 100% Pass)
python -m unittest discover tests -v

# Monte Carlo 6-DoF gürbüzlük doğrulaması (akıntı + itki sapması + tek kanatçık arızası)
python sim/monte_carlo_runner.py

# Hidrostatik sephiye, CG/CB metasantrik kararlılık ve balast trim analizi
python analysis/hydrostatics/buoyancy_and_trim.py

# Web tabanlı GCS Telemetri Paneli (http://localhost:8080) — canlı 6-DoF fizik modu için --6dof ekleyin
python src/gcs/dashboard.py --6dof

# Kapalı Çevrim 6-DoF Otonom Görev Simülasyonu (ILOS + PID + X-Rudder + 2026 V1.6 Interlock)
python sim/closed_loop_6dof_sim.py

# 6-DoF Tam Hidrodinamik Simülasyon (RK4 + Coriolis + Akıntı)
python sim/six_dof_dynamics.py

# Hidrodinamik görev simülasyonunu çalıştırma (Görev 1 ve Görev 2)
python sim/mission_simulator.py

# Aşama 2 Su-Hava Faz Geçişi ve Model Roket Balistik Yörünge Analizi
python analysis/ballistics/water_exit_and_rocket_trajectory.py

# TEKNOFEST 2026 V1.6 Resmi Puanlama ve Ebat Bonusu Hesaplayıcı
python analysis/scoring/competition_score_calculator.py

# Akustik Pinger Yönelim Tespiti (TDoA)
python src/navigation/acoustic_homing.py

# İtki ve sürüklenme analizi
python analysis/propulsion/thrust_drag_matching.py

# Basınç gövdesi et kalınlığı ve burkulma analizi
python analysis/structural/pressure_hull_thickness.py

# Kontrol kanatçığı hidrodinamik poları ve servo torku
python analysis/cfd/fin_lift_drag_polar.py
```

---

## 🤝 Katkıda Bulunma ve Lisans
Bu açık kaynaklı repo, su altı otonomisi ve roket teknolojileri üzerine çalışan tüm araştırmacıların ve yarışmacı takımların ortak kullanımına ve gelişimine açıktır. Katkı sağlamak için lütfen bir Pull Request (PR) açın veya Issue/Tartışma başlatın.

Bu proje **[MIT Lisansı](LICENSE)** altında lisanslanmıştır.

---
<div align="center">
  <b>Designed for Reliability, Engineered for the Deep.</b><br>
  Tüm <b>TEKNOFEST & Roketsan Su Altı Roketi</b> Takımlarına Başarılar Dileriz! 🚀🌊
</div>

<p align="center">
  <img src="https://img.shields.io/badge/TEKNOFEST-2026-0B3D91?style=for-the-badge&logoColor=white" alt="TEKNOFEST 2026" />
  <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-111827?style=for-the-badge" alt="Arat Dynamics Engineering" />
</p>

<h3 align="center">TEKNOFEST Projesi</h3>

<p align="center">
  <strong>İnovasyon · Mühendislik · Geleceğin Teknolojileri</strong><br/>
  <sub>Designed &amp; engineered by <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a></sub><br/>
  <sub>Bahattin Yunus ÇETİN</sub>
</p>

<p align="center">
  <a href="https://www.teknofest.org/">TEKNOFEST</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/ARAT-DYNAMICS">Arat Dynamics</a>
</p>
