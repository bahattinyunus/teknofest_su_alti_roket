# 🔎 2026 Şartnamesi Odağında En Yakın Takımlar, Açık Kaynak Verileri ve Mühendislik Analizi

Bu doküman, **TEKNOFEST 2026 Su Altı Roket Yarışması Teknik Şartnamesi (V1.6)** kuralları temel alınarak, konsept ve mühendislik açısından projemize **en yakın ulusal ve uluslararası takımların** kamuya açık verilerini, tasarım tercihlerini ve kritik alt sistem çözümlerini analiz eder.

---

## 1. 📋 2026 Şartnamesi (V1.6) Kritik Tasarım Kısıtları ve Puanlama Özeti

Takım analizlerini doğru okuyabilmek için 2026 V1.6 şartnamesinin aracı şekillendiren en sert maddeleri:

| Kriter | 2026 V1.6 Şartname Kuralı | Tasarım / Mühendislik Etkisi |
| :--- | :--- | :--- |
| **Boyut & Ebat Bonusu** | Maks. $1000 \times 200\text{ mm}$ (zarf $1000\times350\times350\text{ mm}$). **Bonus (+30 puan):** Boy $\le 800\text{ mm}$ (+15) & Çap $\le 150\text{ mm}$ (+15). | Kompakt gövde (SUBOFF / Myring) + yüksek yoğunluklu aviyonik yerleşimi doğrudan +30 puan kazandırır. |
| **İtki & Net Tork Sıfırlama** | Kuyrukta pervane; **araç gövdesi üzerindeki net torku sıfırlayacak konfigürasyon** şart. 12 mm test çubuğu geçmeyen tel örgü/ızgara zorunlu. | Tek pervane roll momenti yaratır. Çözüm: **Eş eksenli ters yönlü çift pervane (coaxial counter-rotating)** veya stator + aktif roll telafisi. |
| **Kontrol Yüzeyleri** | Yalnızca kuyrukta, simetrik **4 kanatçık (`+` veya `X`)**. | Hovering yok; yalnızca ileri hızda ($v_x > 0$) kontrol momenti. X-rudder %40 daha fazla tork ve taban koruması sağlar. |
| **Basınç & Sızdırmazlık** | **10 m derinlik**, min. **1.5 Emniyet Katsayısı** (FEA/el hesabı KTR'de zorunlu). O-ring hesapları zorunlu; **3D plastiğe diş açmak yasak** (insert/helicoil şart). | Roket ateşlendikten sonra dahi batarya/elektronik bölmesi sızdırmaz kalmalı. Motor kabloları denizcilik epoksisiyle mühürlenmeli, dış bağlantılar IP68. |
| **Çift Buton & 60 sn Gecikme** | Ayrı **Ana Enerjilendirme** ve **Acil Durdurma** (fiziksel güç kesme) butonları ($50\times50\text{ mm}$ kırmızı etiket). Enerjilendirmeden **en az 60 sn sonra** motor aktif. | Donanımsal röle/MOSFET + fiziksel acil stop anahtarı şart. Pinger/Buzzer hareketten **10 sn önce** başlamalı. |
| **Aşama 1 (300 Puan, 3 dk)** | 2 m derinlik, 10 m gidiş (süre başlar) $\rightarrow$ min. 50 m $\rightarrow$ 180° dönüş $\rightarrow$ 10 m çizgisinde **enerjiyi kesip pozitif sephiye ile yüzeye çıkma** (90 puan). | **Hafif pozitif sephiye** şart! Motor durduğunda araç kendiliğinden yüzeye çıkmalı; seyirde hafif negatif pitch ile 2 m derinlik tutulmalı. |
| **Aşama 2 (400 + <80 Bonus, 1 dk)** | 30 m düz gidiş $\rightarrow$ güvenli bölgede **$+30^\circ$'den fazla yunuslama** ile yüzeye çıkış $\rightarrow$ enerjik madde olmadan mekanik kapak açma + otonom ateşleme. | Ödül sıralaması için **Aşama 2'den en az 300 puan** zorunlu. Hızlı tamamlama (<60 sn) ekstra 80 puana kadar bonus getirir. |

---

## 2. 🇹🇷 Doğrudan Rakipler: TEKNOFEST Su Altı Roket Takımları Analizi

> **Açık Kaynak Durumu Notu:** TEKNOFEST Su Altı Roket Yarışması (SARA) takımlarının neredeyse tamamı (yarışma etik kuralları ve gizlilik nedeniyle) kaynak kodlarını ve CAD dosyalarını GitHub'da özel (private) tutmaktadır. Aşağıdaki analiz; takımların resmi web siteleri, basın açıklamaları, ödül gerekçeleri, KTR/ÖTR kamuya açık özetleri ve üniversite duyurularından derlenen teknik verilere dayanmaktadır.

### 2.1. İTÜ Sungur Roket Takımı — *Hayalet* (2025: 3.lük | 2026: Şampiyon / 1.lik)
* **Ne Yaptılar?**
  * İki zorlu görevi (50 m gidiş-dönüş + 30 m seyir sonrası $+30^\circ$ yunuslama ve otonom roket ateşleme) **tam otonom** olarak tamamlayabilen öncü ekip oldu.
  * Su altında GPS olmamasını **IMU + basınç/derinlik sensörü + pusula** füzyonlu yerli otopilot yazılımıyla (dead-reckoning + ESKF yaklaşımı) çözdüler.
  * Modüler, sızdırmaz elektronik kutu (avionics bay) ve su üstü faz geçişinde zamanlaması doğrulanmış mekanik kapak + güvenli ateşleme kilidi kurguladılar.
* **Bizim İçin Çıkarım:**
  * Başarının anahtarı egzotik donanım değil; **saha dayanıklılığı, sensör füzyonu (drift yönetimi), su-hava geçiş anındaki Safe-to-Arm zamanlaması ve hızlı tekrarlanabilir havuz/deniz test döngüsüdür** (bizim mimarideki FOTA + Blackbox burada büyük avantaj sağlar).

### 2.2. BELUGA FoF (Adana Alparslan Türkeş Bilim ve Teknoloji Üni.) — *SEDASEF* (En Özgün Tasarım Ödülü)
* **Ne Yaptılar?**
  * **Biyomimetik Tüberkül Kanatçıklar:** Kambur balina yüzgeçlerindeki tüberkül çıkıntılarını kontrol kanatçıklarına uygulayarak yüksek hücum açılarında akış ayrılmasını (stall) geciktirdiler ve girdap sürüklenmesini azalttılar.
  * **Toroidal Pervane:** Klasik pervane yerine halka formlu (toroidal) pervane kullanarak kavitasyonu, uç girdap kayıplarını ve akış direncini düşürdüler.
* **Bizim İçin Çıkarım:**
  * 2026 puanlamasında **Özgünlük (15 Puan)** ve **Yerlilik (15 Puan)** toplamda 30 puan ediyor (Ebat bonusuyla eşit!). Tüberkül hücum kenarlı X-rudder kanatçıklar veya optimize edilmiş eş eksenli/toroidal itki tasarımı hem yüksek yunuslama açısında ($>30^\circ$) stall riskini azaltır hem de özgünlük puanını maksimize eder.

### 2.3. KGM Kuara SAR (Gazi Üniversitesi) — *Mavzer V2.0* (En İyi Takım Ruhu Ödülü)
* **Ne Yaptılar?**
  * Mekanik ve "navtronik" (deniz elektroniği) şeklinde iki ana alt ekip yapılanmasıyla **3D baskı odaklı hızlı prototipleme** stratejisi izlediler; maliyetleri düşük tutup iterasyon hızını artırdılar.
* **Bizim İçin Çıkarım:**
  * 2026 V1.6 şartnamesi **3D plastik baskı malzemelere doğrudan diş açılmasını yasaklıyor**. 3D baskı burun/kuyruk parçaları kullanılacaksa mutlaka **pirinç ısıtmalı insert / Helicoil**, epoksi yüzey kaplama (gözenek sızdırmazlığı için) ve alüminyum/akrilik ana basınç tüpüyle hibrit mekanik kurgu yapılmalıdır.

### 2.4. BTÜ MATRO — *Zemheri* (2026 KTR Türkiye 4.sü, Final 9.su) & GAÜN *Tulpar* (2025-2026 Finalist)
* **Ne Yaptılar?**
  * **Zemheri:** KTR aşamasında Türkiye 4.sü olmalarını sağlayan güçlü yönleri; sistematik gövde/burun/kanatçık hidrodinamik analizleri (SUBOFF benzeri form + ANSYS Fluent/Static Structural), derinlik basınç mukavemeti kanıtları ve atış sonrası menzil/yörünge veri toplama mimarisi.
  * **Tulpar:** Kendi test havuzları olmamasına rağmen 2 yıl üst üste finale kalarak, simülasyon + saha disipliniyle kısıtlı imkânlarda dahi yüksek güvenilirlikli sistem çıkarılabileceğini gösterdiler.
* **Bizim İçin Çıkarım:**
  * **Rapor + Teknik Değerlendirme = 270 Puan** (toplam puanın %27'si!). KTR'de FEA (10 m derinlik, $SF \ge 1.5$), O-ring sıkıştırma hesabı, CG/CB moment dengesi ve IP68 datasheet'lerini eksiksiz sunmak podyumun ön koşuludur.

---

## 3. 🌍 Bize En Yakın Açık Kaynak Kodlu Uluslararası Takımlar & Sistemler

Doğrudan SARA takımlarının kodları kapalı olduğu için, **mimari olarak SARA'nın birebir ikizi olan** ve kodları tamamen açık kaynak yayınlanan en yakın 4 uluslararası proje aşağıda analiz edilmiştir:

### 3.1. SMaRC — **SAM AUV** (KTH Royal Institute of Technology, İsveç)
* **Repo:** [github.com/smarc-project](https://github.com/smarc-project) (`smarc_msgs`, `smarc_control`, `smarc_modelling`)
* **Neden Bize En Yakın?**
  * İnce, silindirik **torpido formlu**, az tahrikli (*underactuated*) ve yüksek manevralı (*hydrobatic*) bir su altı aracıdır.
* **Ne Yapmışlar?**
  * **Eş Eksenli Ters Yönlü Çift Pervane (Counter-Rotating Propellers):** 2026 şartnamesindeki *"net torku sıfırlayacak itici sistem"* kuralının birebir endüstriyel çözümü!
  * **LCG (Boylamasına Ağırlık Merkezi) Kaydırma:** Batarya paketini gövde içinde ileri-geri kaydırarak statik pitch açısı üretiyorlar. (SARA'da 30°+ yunuslamayı desteklemek veya trim ayarı yapmak için ilham verici).
  * **Stonefish Simülasyon Entegrasyonu:** Gerçek Baltık Denizi testlerinden önce tüm hidrodinamik ve kontrol döngülerini Stonefish'te doğruluyorlar.

### 3.2. Thor I. Fossen — **REMUS-100 / Torpedo GNC** (NTNU, Norveç)
* **Repo:** [cybergalactic/PythonVehicleSimulator](https://github.com/cybergalactic/PythonVehicleSimulator) (`torpedo.py`, `remus100.py`)
* **Neden Bize En Yakın?**
  * Tek kuyruk pervanesi + 4 kuyruk kanatçığı (dümen & derinlik dümeni) ile çalışan klasik torpido AUV'nin **eksiksiz 6-DoF doğrusal olmayan modeli**dir.
* **Ne Yapmışlar?**
  * Ek kütle ($M_A$), Coriolis ($C(\nu)$), doğrusal/kuadratik sönümleme ($D(\nu)$) ve hidrostatik restorasyon ($g(\eta)$) matrislerini doğrudan Python'da kodlayıp, **Line-of-Sight (LOS)** rota takibi ve derinlik/yunuslama PID kontrolcüleriyle birleştirmişler.
* **Bizim İçin Çıkarım:** `sim/six_dof_dynamics.py` dosyamızı doğrudan `remus100.py` ve Prestero (MIT 2001) katsayılarıyla çapraz doğrulayabiliriz.

### 3.3. CATS Systems — **CATS Vega Uçuş Bilgisayarı** (ETH Zürich ARIS Kökenli)
* **Repo:** [catsystems/cats-embedded](https://github.com/catsystems/cats-embedded)
* **Neden Bize En Yakın?**
  * Bizim donanım mimarimizle neredeyse birebir aynı: **STM32 + FreeRTOS + C/C++ + Sensör Füzyonu + Durum Makinesi (FSM) + Piroteknik Ateşleme + Blackbox**.
* **Ne Yapmışlar?**
  * Yanlış ateşlemeyi (false trigger) önleyen çok aşamalı güvenlik doğrulama (arming/interlock), yüksek hızlı flash kara kutu kaydı ve deterministik RTOS görev zamanlaması.
* **Bizim İçin Çıkarım:** Aşama 2'deki *"enerjilendirmeden 60 sn bekleme + su yüzeyinde >30° pitch doğrulama + kapak açma + roket ateşleme"* durum makinesi için en temiz açık kaynak gömülü yazılım şablonudur.

### 3.4. İTÜ AUV & İTÜ ROV (Türkiye'nin En Güçlü Açık Kaynak Su Altı Ekipleri)
* **Repolar:** [github.com/itu-auv](https://github.com/itu-auv) (`teknofest-simulator`, `uuv-simulator-guide`) & [github.com/iturov](https://github.com/iturov)
* **Ne Yapmışlar?**
  * Türkiye'de TEKNOFEST su altı yarışmaları için Gazebo/ROS simülasyon altyapısını, URDF araç tanımlarını ve su altı donanım/sızdırmazlık pratiklerini açık kaynak olarak paylaşan öncü takımlar.

---

## 4. 🎯 Karşılaştırmalı Stratejik Özet (Biz Nerede Fark Yaratabiliriz?)

| Alan | Rakiplerin Yaygın Yaklaşımı | Bizim Referans Mimari Avantajımız & 2026 Hedefimiz |
| :--- | :--- | :--- |
| **Gövde Boyutu** | 900–1000 mm boy, 160–200 mm çap | **$\le 800\text{ mm}$ boy & $\le 150\text{ mm}$ çap** ile **+30 Ebat Bonusu** almak. |
| **İtki & Net Tork** | Tek pervane (roll kaçışı yaratır) | **Eş eksenli ters yönlü çift pervane** veya stator kanatlı toroidal nozül + 12 mm ızgara. |
| **Kontrol Yüzeyi** | Haç (`+`) konfigürasyon | **X-Rudder** (+ tüberkül hücum kenarı opsiyonu) ile %40 fazla yunuslama torku ve sığ su koruması. |
| **Saha Test Hızı** | Her kod değişikliğinde gövdeyi sökme | **ESP32-S3 Wi-Fi FOTA + PSRAM Blackbox** ile sızdırmazlığı bozmadan saniyeler içinde yazılım güncelleme. |
| **Seyrüsefer (Dead Reckoning)** | Basit tamamlayıcı filtre / ham IMU | **Zero-Allocation C++ Template ESKF (CMSIS-DSP)** + I2C 9-Clock Bus Lock Kurtarma. |
| **Aşama 1 Güvenli Bitiş** | Nötr/negatif sephiye riski | **Hafif pozitif sephiye** + 60 sn gecikmeli donanımsal çift buton emniyeti ile 90 puan garanti. |
