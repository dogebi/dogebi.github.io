---
title: "Argus · Hızlı, modern ve bilgi dolu Windows görev yöneticisi"
description: "Argus, Windows için açık kaynaklı bir görev yöneticisidir: GPU ile çizilen yerel arayüz, ekranın yenileme hızında akan eğriler, bağlantı noktaları, dosya kilitleri, işlem başına disk I/O, disk sağlığı ve 30 günlük geçmiş."
url: "https://argustask.com/tr/"
---

# Hızlı, modern, bilgi dolu Windows görev yöneticisi

Görev Yöneticisi'nin yerini alır `Ctrl` `Shift` `Esc` Argus'u açar

Argus, Windows'u doğrudan Rust ile okur ve penceresini GPU üzerinde çizer. İşlemler, performans, hizmetler, başlangıç uygulamaları, ağ bağlantıları ve dosya kilitleri tek bir akıcı pencerede buluşur.

[Windows için indir](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Taşınabilir sürüm ve sağlama toplamları](https://argustask.com/argus/tr/download/)

[**v0.9.2** Yayımlandı: 21 Ara 2026 · Yenilikler](https://argustask.com/tr/changelog/#v0.9.2)

Windows 10 / 11 · x64 · ARM64 · yükleyici 15.3 MiB · Açık kaynak · AGPL-3.0

Sponsorlar [Sponsor olun →](mailto:contact@argustask.com)

[Real official LLM APIs, clear pricing.](https://zhenapi.ai/p/argus)

## Arayüz demosu

- ![İşlemler sayfası uygulamalar görünümünden işlem ağacına geçiyor; ardından code araması yalnızca Visual Studio Code ve alt işlemlerini bırakıyor](https://argustask.com/assets/feature-stills/processes-tr-light.svg)![İşlemler sayfası uygulamalar görünümünden işlem ağacına geçiyor; ardından code araması yalnızca Visual Studio Code ve alt işlemlerini bırakıyor](https://argustask.com/assets/feature-stills/processes-tr-dark.svg)
  **İşlemler**: uygulamaya, işlem ağacına, listeye veya dağılıma göre göz atın; arayın, sıralayın ve tüm ağacı sonlandırın. Birden fazla işlemi birlikte sonlandırın veya önceliklerini değiştirin, CPU çekirdeklerini seçin, tanıtıcıları, modülleri ve iş parçacıklarını inceleyin. Adın yanındaki işaretler 32 bit, imzasız ve yanıt vermeyen programları ve olası kaynak sızıntılarını gösterir.
- ![Performans sayfası CPU kullanımını, hızını, sıcaklığını ve gücünü, her P çekirdeği ve E çekirdeği için ayrı grafikle gösteriyor](https://argustask.com/assets/feature-stills/performance-tr-light.svg)![Performans sayfası CPU kullanımını, hızını, sıcaklığını ve gücünü, her P çekirdeği ve E çekirdeği için ayrı grafikle gösteriyor](https://argustask.com/assets/feature-stills/performance-tr-dark.svg)
  **Performans**: çekirdek başına CPU yükü, hızı, sıcaklığı ve gücü, ağ trafiği ile bellek, disk (SMART) ve GPU ayrıntıları
- ![Geçmiş sayfasında zaman aralığı listesinden 3 gün seçiliyor, ardından grafikteki iki dönem sırayla tıklanıyor ve her birindeki en yoğun işlemler aşağıda listeleniyor](https://argustask.com/assets/feature-stills/history-tr-light.svg)![Geçmiş sayfasında zaman aralığı listesinden 3 gün seçiliyor, ardından grafikteki iki dönem sırayla tıklanıyor ve her birindeki en yoğun işlemler aşağıda listeleniyor](https://argustask.com/assets/feature-stills/history-tr-dark.svg)
  **Geçmiş**: bir zaman aralığı seçin ve grafikteki herhangi bir ana tıklayarak o andaki en yoğun işlemleri görün
- ![Bir elektronik tablo pencereye bırakılıyor; açılan iletişim kutusu Excel ve Dosya Gezgini'ni dosyayı kullanıyor olarak listeliyor ve biri sonlandırılıyor](https://argustask.com/assets/feature-stills/files-tr-light.svg)![Bir elektronik tablo pencereye bırakılıyor; açılan iletişim kutusu Excel ve Dosya Gezgini'ni dosyayı kullanıyor olarak listeliyor ve biri sonlandırılıyor](https://argustask.com/assets/feature-stills/files-tr-dark.svg)
  **Dosya kilitleri**: bir dosyayı veya klasörü pencereye bırakarak onu kullanan işlemleri listeleyin
- ![HandBrake'e sağ tıklanıyor, önceliği Düşük olarak ayarlanıyor ve ardından Verimlilik modu açılıyor](https://argustask.com/assets/feature-stills/rules-tr-light.svg)![HandBrake'e sağ tıklanıyor, önceliği Düşük olarak ayarlanıyor ve ardından Verimlilik modu açılıyor](https://argustask.com/assets/feature-stills/rules-tr-dark.svg)
  **Sağ tık menüsü**: öncelik ayarlayın, Verimlilik modunu açın veya her başlangıçta uygulanan bir kural ekleyin
- ![Bağlantılar sayfasında 8080 araması bu bağlantı noktasında dinleyen işlemi ve ona bağlı olan işlemi buluyor ve bağlantı kapatılıyor](https://argustask.com/assets/feature-stills/ports-tr-light.svg)![Bağlantılar sayfasında 8080 araması bu bağlantı noktasında dinleyen işlemi ve ona bağlı olan işlemi buluyor ve bağlantı kapatılıyor](https://argustask.com/assets/feature-stills/ports-tr-dark.svg)
  **Bağlantılar ve bağlantı noktaları**: bağlantı noktasına göre bağlantıları ve işlemlerini bulun ve kapatın

Masaüstünün tamamını görmek için telefonunuzu yan çevirin

- GitHub yıldızları **35k** Tarih: 24 Ara
- İndirmeler **445.247** GitHub Releases'tan
- Sürümler **14** Başlangıç: 16 Eki
- Commit'ler **20** Başlangıç: 22 Ara

Sorunun kaynağını bulmak için tasarlandı. Sayfalar birkaç on milisaniyede açılır ve eğriler ekranla birlikte akar; bağlantı noktaları, dosya kilitleri, işlem başına disk I/O, disk sağlığı ve 30 günlük geçmiş tek bir yerdedir.

## Hızlı

Tıklamadan ekranın görünmesine kadar Argus, Görev Yöneticisi'nin harcadığı sürenin çok küçük bir bölümüne ihtiyaç duyar. PID'ye göre sırala: 52 ms'ye karşılık 871 ms.

AMD Ryzen 9 9950X, ölçümler sırasında yaklaşık %12 CPU kullanımı

Fare tıklamasından (soğuk başlatmada programın başlatılmasından) pencerenin hedef içeriği eksiksiz göstermesine kadar geçen ortanca süre. [Ham veriler](https://argustask.com/benchmarks/windows-interaction.json)

## Modern

Ekranın her karesiyle uyumlu, GPU tarafından çizilen yerel bir pencere. Görünüm, vurgu rengi ve tema Windows'u izler.

### Akıcı eğriler

Aynı kayıtlı yük iki biçimde çiziliyor: Argus eğriyi ekranın yenileme hızında kaydırırken Görev Yöneticisi her güncellemede bir kez sıçrar.

### Sistem vurgusunu izle

Windows 11'de Mica. Yukarıdaki pencereyi değiştirmek için bir vurgu rengi seçin.

### İstediğiniz zaman gösterin veya gizleyin

Genel kısayol değiştirilebilir veya kapatılabilir. Sistem tepsisinde gizliyken pencere çizimi durur; örnekleme, geçmiş ve kurallar devam eder.

### Baştan sona yerel

Arayüze Rust ve GPUI Kit güç verir. İşlem ve donanım verileri NT ve Win32 arayüzlerinden gelir; pencereyi Direct3D 11 çizer ve DirectComposition birleştirir.

## Bilgi dolu

Görev Yöneticisi'nin başka araçlara bıraktığı veya hiç göstermediği bilgiler. Yalnızca ikisinin ayrıldığı satırlar.

| Gereksinim | Argus | Görev Yöneticisi |
| --- | --- | --- |
| Bir bağlantı noktasını tutan işlem | Bağlantılar sayfası TCP ve UDP uç noktalarını listeler; tam bağlantı noktasına göre arayın ve bir bağlantıyı kapatın | Yok; Kaynak İzleyicisi veya komut satırı gerekir |
| Bir dosyayı kilitleyen işlem | Dosyayı veya klasörü pencereye bırakın, ardından tutan işlemi sonlandırın | Yok; Kaynak İzleyicisi gerekir |
| Üst ve alt işlemler | İşlem ağacı görünümü | Yalnızca uygulamaya göre gruplanmış |
| Disk okuma ve yazmaları | İşlem başına ayrı okuma, yazma ve I/O hızları | Tek bir birleşik Disk sütunu |
| Disk sağlığı ve aşınması | Disk ayrıntıları sayfası sağlık, kalan ömür, sıcaklık ve SMART özniteliklerini gösterir | Yalnızca model, kapasite ve aktarım hızları |
| Dünkü yoğun bir an | Varsayılan olarak 30 gün saklanan eğriler; herhangi bir andaki veya aralıktaki en yoğun işlemlerle birlikte | Uygulama geçmişi toplam değerleri gösterir |
| Öncelik ve verimlilik modu | Program her başladığında uygulanacak kural olarak kaydedin | Yalnızca çalışan işleme uygulanır |
| Bir hizmetin başlangıç türünü değiştirme | Hizmetler sayfasında doğrudan Otomatik, El ile veya Devre dışı olarak ayarlayın | Yok; Hizmetler konsolu gerekir |
| CPU sıcaklığı ve gücü | İsteğe bağlı çekirdek sensörleriyle paket sıcaklığı, güç ve çekirdek başına okumalar | Gösterilmez |
| Performans ve verimlilik çekirdekleri | Çekirdek başına görünümü ayrı saat hızlarıyla P ve E çekirdeklerine göre filtreleyin | Çekirdek türleri olmadan mantıksal işlemciler |
| GPU gücü ve saat hızları | Performans sayfası GPU güç tüketimini, çekirdek ve bellek saat hızlarını ve her altyapının yükünü gösterir | Yalnızca kullanım, bellek ve sıcaklık |
| Pil sağlığı | Performans sayfası pil sağlığını, döngü sayısını, tasarım kapasitesini ve şarj veya deşarj gücünü gösterir | Gösterilmez |

## Yapay zekâ erişimi

Bu bilgisayardaki yapay zekâ istemcileri MCP aracılığıyla işlemleri, performansı, geçmişi, hizmetleri ve başlangıç öğelerini okuyabilir. Varsayılan olarak kapalıdır ve ağ bağlantı noktası açmaz; istemciler işlemleri sonlandıramaz veya ayarları değiştiremez.

### Salt okunur, yalnızca bu bilgisayarda

- **Salt okunur**
  İşlemler, performans, geçmiş, hizmetler ve başlangıç öğeleri okunabilir; istemciler işlemleri sonlandıramaz ve hizmetleri, başlangıç öğelerini veya ayarları değiştiremez.
- **Yalnızca bu bilgisayarda**
  İstemciler Argus'a yalnızca aynı Windows kullanıcısının korumalı alan dışındaki programlarına yanıt veren adlandırılmış bir kanal üzerinden ulaşır; hiçbir ağ bağlantı noktası açılmaz.
- **Varsayılan olarak kapalı**
  Ayarlar → Yapay zekâ erişimi altından açın; durum kartı en son sorguyu yapan istemciyi ve zamanı gösterir.
- **Paylaşılmayanlar**
  Komut satırları, hesap adları, ağ bağlantıları ve adresleri, seri numaraları, disk ayrıntıları ve SMART verileri. Yollardaki kullanıcı klasörleri ortam değişkeni olarak görünür.

Bir yapay zekâ istemcisi sorgu sonuçlarını kullandığı model hizmetine gönderebilir; bunu açmadan önce gizlilik koşullarını gözden geçirin. [Guide](https://argustask.com/en/docs/guide/settings/ai-access/)

### Argus'u bir yapay zekâ istemcisine ekleyin

Ayarlar'dan Yapay zekâ erişimini açın, ardından komut çalıştırabilen veya dosya düzenleyebilen bir yapay zekâ istemcisine talimatı gönderin ya da yapılandırmayı el ile ekleyin.

Argus'u yerel bir MCP sunucusu olarak (ad argus, aktarım stdio, komut \`C:\\Program Files\\Argus\\argus.exe\`, bağımsız değişkenler \`--mcp\`) bu yapay zekâ istemcisinin MCP yapılandırmasına ekle ve değişikliğin geçerli olması için nasıl yeniden yükleneceğini açıkla.

Program yolu ayarlar kartında gösterilen yoldur; taşınabilir sürüm için programın bulunduğu konumdur.

## Sürekli gelişiyor

16 Eki 2026 tarihindeki ilk sürümden bu yana 14 sürüm. Her değişiklik değişiklik günlüğüne kaydedilir.

1. [v0.9.2](https://argustask.com/argus/tr/changelog/#v0.9.2) 21 Ara 2026
   En son sürüm
   v0.9.2, işlem adlarının yanına işaretler, dijital imza doğrulaması, İşlemler sayfasına “Dağılım” görünümü ve görev çubuğu izleyicisine “İki satır eğri” stilini ekler; fare tekerleği ve dokunmatik yüzeyle kaydırma hissini de iyileştirir. Bu sürüm ayrıca bazı anakartlarda çekirdek sensörleri açıldıktan sonra tüm sistemin donma riskini azaltır ve çeşitli görev çubuğu düzenlerinde görev çubuğu izleyicisinin konumunu düzeltir. Ayrıcalıklı hizmeti veya yapay zekâ erişimini kullanıyorsanız önce “Yükseltme notları”nı okuyun.
   - Adların yanındaki işaretler
   - Geçmiş ve işlem gözleminde işaretler
   - Dijital imza doğrulaması
   - Dağılım görünümü
   - Kaydırma ve dokunmatik yüzey hareketleri
   - Geçmiş sayfasında klavye kullanımı
   Yeni özellikler 16 · Düzeltmeler 19
2. [v0.9.1](https://argustask.com/argus/tr/changelog/#v0.9.1) 17 Ara 2026
   Yeni görev çubuğunda görev çubuğu izleyicisi: Yeni Windows 11 sürümleri bildirim simgelerini ve saati görev çubuğu düğmeleriyle aynı alana yerleştirir.
   - Yeni görev çubuğunda görev çubuğu izleyicisi
   - Görünüp kaybolan görev çubuğu izleyicisi
   - Yönetici olarak çalıştırma ve taşınabilir sürüm
   - Arayüz tercihlerinin kaydedilmesi
   Düzeltmeler 4
3. [v0.9.0](https://argustask.com/argus/tr/changelog/#v0.9.0) 17 Ara 2026
   v0.9.0, Performans sayfasına bellek ve GPU ayrıntı görünümlerini ekler; bellek parametrelerini yuva bazında karşılaştırmayı, anlık bellek zamanlamalarını ve sıcaklıklarını, ayrıca GPU sensörlerini, güç eğrilerini, saat düşürme süresini ve PCIe bağlantısını izlemeyi sağlar. Disk ayrıntıları artık USB bağlantı modunu ve belirli USB disk kutularındaki NVMe sürücülerinin sağlık verilerini okur. İşlemler sayfasına işlem inceleme penceresi, hibrit mimarili işlemciler için CPU çekirdekleri (CPU kümeleri) seçimi, öne çıkan işlemler, tarayıcı alt işlemi görev açıklamaları ve “Uygulamalar” görünümünde görev çubuğu penceresi satırları eklendi. Bu sürüm ayrıca Ayarlar ve Bileşenler'de arama, yapılandırma içe ve dışa aktarma, sistem tepsisi simgesini gizleme, görev çubuğu izleyicisi için uzaklık ve sürükleyerek konum ayarlama, izleyicilerde yazı kalınlığı ve özel renkler ile yeni izleyici değerleri ve eşikler sunar. Arayüze Türkçe, Brezilya Portekizcesi, İbranice, Ukraynaca ve Arapça eklendi; İbranice ve Arapça sağdan sola yansıtılmış düzen kullanır. Geçmiş kaydı ve işlem gözlemi yeni sütunsal sıkıştırılmış biçime geçerek disk ve bellek kullanımını önemli ölçüde düşürür ve sorguları hızlandırır. Ayrıcalıklı hizmeti kullanıyorsanız veya geçmiş klasörünü eski sürümlerle paylaşıyorsanız önce “Yükseltme notları”nı okuyun. Özelliklerin ayrıntılı kullanımı için belge sitesine (İngilizce) bakın.
   - Bellek ayrıntıları
   - GPU ayrıntıları
   - USB ve harici disk ayrıntıları
   - Intel ve anakart sensörleri
   - Performans sayfasında cihaz adları
   - İşlem inceleme
   Yeni özellikler 23 · Performans 6 · Düzeltmeler 22

[Tam değişiklik günlüğü](https://argustask.com/argus/tr/changelog/) [GitHub Releases](https://github.com/Ray-lea/Argus/releases)

## Açık kaynak

Argus, GitHub üzerinde AGPL-3.0 altında açık biçimde geliştirilmektedir. Kod, sorunlar ve sürümler herkese açıktır; geri bildirim ve katkılar memnuniyetle karşılanır.

[Ray-lea / Argus](https://github.com/Ray-lea/Argus) Hızlı, modern ve bilgi dolu Windows görev yöneticisi

- 34.831 yıldız
- 1.136 çatal
- AGPL-3.0

- Rust
- GPUI
- Direct3D 11
- NT API
- Windows 11

[GitHub'da yıldız ver](https://github.com/Ray-lea/Argus) [Çatalla](https://github.com/Ray-lea/Argus/fork)

### Açık geliştirme

22 Ara tarihinde geliştirme başladığından beri 20 commit.

22 Ara 23 Ara

### Kaynaktan derle

Visual Studio C++ Build Tools, stable MSVC Rust, Node.js ve pnpm gerektirir.

```
git clone https://github.com/Ray-lea/Argus.git
cd Argus
rustup override set stable-x86_64-pc-windows-msvc
pnpm install
start.bat build
# target\release\argus.exe çıktısını üretir
```

[Development guide](https://argustask.com/en/docs/development/)

### Geri bildirim ve destek

- [**Resmî Discord sunucusu** Soru sorun, geri bildirim paylaşın ve kullanıcılarla sohbet edin](https://discord.gg/DUJzvrTNDq)
- [**Telegram kanalı** Sürüm güncellemeleri ve proje haberlerini alın](https://t.me/argustask)
- [**GitHub Issues** Hata bildirin veya özellik önerin](https://github.com/Ray-lea/Argus/issues/new/choose)
- [**Güvenlik bildirimleri** Güvenlik açığını gizli olarak bildirin](https://argustask.com/argus/tr/security/)

**Argus** Proje desteği ve özel teşekkür [bronyaicu](https://github.com/bronyaicu)

Argus bu destek sayesinde ilerlemeye devam ediyor.

## Sık sorulan sorular

**Argus, Windows Görev Yöneticisi'nin yerini alabilir mi?**

Evet. Ayarlar → İzinler altında değiştirmeyi açtığınızda Ctrl+Shift+Esc, görev çubuğu menüsü ve taskmgr Argus'u açar. İsteğe bağlı ayrıcalıklı hizmet ve bir yönetici onayı gerekir; kapatıldığında Görev Yöneticisi geri yüklenir.

[Devamını oku](https://argustask.com/en/docs/architecture/task-manager/)

**Güvenlik yazılımları Görev Yöneticisi değiştirmesini neden işaretler?**

Değiştirme işlemi, taskmgr.exe başlatmalarını IFEO Debugger değeri üzerinden Argus'a devreder; bu mekanizma bazı kötü amaçlı yazılımlar tarafından da kullanıldığı için Kaspersky, Malwarebytes ve diğer yazılımlar bu kayıt defteri değerini bildirebilir. Dosya veya klasör dışlamaları bu algılamayı kapsamaz. Üreticiye yanlış pozitif bildirin ya da Ayarlar → İzinler'den Görev Yöneticisi'ni geri yükleyip Argus'u varsayılan olarak Ctrl+Alt+Esc olan genel kısayolla açın.

[Devamını oku](https://argustask.com/en/docs/guide/settings/task-manager/#antivirus-interference)

**Yönetici olarak çalıştırılması gerekir mi?**

İşlemleri ve kaynak kullanımını görmek için standart izinler yeterlidir. İsteğe bağlı ayrıcalıklı hizmet; hizmetleri denetleme ve işlem başına ağ trafiğini toplama gibi ek izin gerektiren işlemleri ve toplamaları yürütür. Kurulumu yönetici onayı gerektirir; arayüz standart haklarla çalışmaya devam edebilir.

[Devamını oku](https://argustask.com/en/docs/guide/settings/permissions/)

**Hangi Windows sürümleri desteklenir?**

x64 ve ARM64 üzerinde DirectX 11 destekli bir grafik cihazı ve sürücüsüyle Windows 11 dahil Windows 10 22H2 (derleme 19045) ve üzeri.

[Devamını oku](https://argustask.com/en/docs/guide/hardware-data/#system-compatibility)

**Arka planda açık bırakmanın maliyeti nedir?**

Tepsi ve simge durumuna küçültülmüş durumda varsayılan örnekleme aralığı 5 saniyedir ve gizliyken arayüz önbellekleri otomatik boşaltılır. Masaüstü veya görev çubuğu izleyicisi etkinken örnekleme ön plan yenileme hızını izler.

[Devamını oku](https://argustask.com/en/docs/guide/resident-mode/)

**CPU sıcaklığı neden görünmüyor?**

Windows işlemci sıcaklığını doğrudan bildirmez. Ayarlar → İzinler altında çekirdek sensörleri açıldığında Argus; sıcaklıkları, gücü ve çekirdek başına değerleri ayrıcalıklı hizmet ve imzalı PawnIO sürücüsü üzerinden okur.

[Devamını oku](https://argustask.com/en/docs/guide/hardware-data/)

**Yapay zekâ istemcileri neleri okuyabilir?**

Yalnızca Ayarlar → Yapay zekâ erişimi açıkken işlemler, performans, geçmiş, hizmetler ve başlangıç öğeleri salt okunur olarak okunabilir. Komut satırları, hesap adları, ağ bağlantıları ve SMART verileri gibi hassas alanlar paylaşılmaz; tam liste için kılavuza bakın.

[Devamını oku](https://argustask.com/en/docs/guide/settings/ai-access/)

**Argus herhangi bir veri yükler mi?**

İşlem listeleri, geçmiş ve ayarlar bilgisayarda kalır. Argus'ta kullanım telemetrisi, reklam izleme veya otomatik çökme bildirimi yoktur. Ağ erişimi yalnızca güncelleme denetimleri ve indirmeleri, isteğe bağlı PawnIO indirmeleri ve istekle açılan dış bağlantıları kapsar. Güncelleme denetimleri Ayarlar'dan el ile yapılacak şekilde değiştirilebilir. Yapay zekâ erişimi açıksa, bir yapay zekâ istemcisinin okuduğu verilerin yüklenip yüklenmeyeceği o istemciye bağlıdır.

[Devamını oku](https://argustask.com/argus/tr/privacy/)

**Yükleyici mi, taşınabilir sürüm mü?**

Uygulama içi güncellemeler, Başlat menüsü kısayolları ve sistem genelinde kurulum için yükleyiciyi; manuel güncellenen tek bir çalıştırılabilir dosya için taşınabilir sürümü seçin. İkisi de ayarları ve geçmişi paylaşır.

[Devamını oku](https://argustask.com/argus/tr/download/)

**Argus başka bir yere kuruluyken Program Files içinde neden Argus klasörleri var?**

Ayrıcalıklı hizmet, “Yönetici olarak çalıştır” ve çekirdek sensörleri her seferinde onay istemeden SYSTEM veya yönetici olarak çalışır. Bu nedenle Argus nereye kurulursa kurulsun, bunların dosyaları yalnızca yöneticilerin değiştirebildiği Program Files içinde tutulur. Bu klasörler yalnızca söz konusu özellikler açıldığında oluşturulur.

[Devamını oku](https://argustask.com/en/docs/guide/settings/permissions/)

## Argus'u edinin

Ücretsiz ve açık kaynaklı. Yükleyici güncellemeleri arka planda indirir ve kurmadan önce her imzayı doğrular.

[Yükleyiciyi indir](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Taşınabilir sürüm ve sağlama toplamları](https://argustask.com/argus/tr/download/)

v0.9.2 · Windows 10 sürüm 22H2 (derleme 19045) veya üzeri, Windows 11 dahil (x64 ve ARM64) · [Documentation](https://argustask.com/en/docs/)
