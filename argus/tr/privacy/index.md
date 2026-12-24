---
title: "Gizlilik · Argus"
description: "Argus'un verileri nasıl sakladığı ve güncelleme hizmetlerine nasıl bağlandığı."
url: "https://argustask.com/tr/privacy/"
---

# Gizlilik

Argus'un verileri nasıl sakladığı ve güncelleme hizmetlerine nasıl bağlandığı.

Argus; işlemler, donanım, ağ bağlantıları ve kaynak kullanımıyla ilgili bilgileri yerel olarak işler. Ayarlar, geçmiş (varsayılan olarak 30 gün saklanır), program dosyalarının dijital imzalarını doğrulama sonuçları ve tanılama günlükleri cihazda kalır. Argus'ta kullanım telemetrisi, reklam izleyici veya otomatik çökme bildirimi bulunmaz; işlem listelerini, komut satırlarını, hesap adlarını, dosya içeriklerini veya geçmişi otomatik olarak yüklemez.

### Ağ özellikleri ve denetimler

| Özellik | Bağlantı zamanı, alıcılar ve gönderilen veriler | Denetimler |
| --- | --- | --- |
| Güncelleme denetimleri ve indirmeleri | Otomatik denetimler varsayılan olarak etkindir: başlatmadan yaklaşık 1 dakika sonra, ardından günlük ve başarısız olursa yaklaşık 6 saat sonra yeniden denenir. Argus bildirimleri ve yükleyicileri GitHub Releases ile dosya dağıtım alan adlarından ister; yüklü kopyalar yeni sürümleri otomatik indirir. Resmî yansıyı destekleyen sürümlerde varsayılan yol sırasıyla GitHub'ı, Cloudflare'da barındırılan update.argustask.com ve dl.argustask.com alan adlarını, ardından yapılandırılmış proxy'yi ve yerleşik `gh-proxy.com`, `gh-proxy.org` ile `ghfast.top` proxy'lerini dener. İstekleri alan hizmetler IP adresini, istek zamanını, kaynak URL'sini ve `Argus/<version>` User-Agent bilgisini görebilir; URL'ler güncelleme kanalını, indirme sürümünü veya sürüm notlarının dilini belirtir. | Sonraki denetimleri el ile yapmak için Ayarlar → Güncellemeler → Güncellemeleri otomatik denetle seçeneğini kapatın; başlamış indirmeler tamamlanabilir. Proxy yedeğini devre dışı bırakmak için İndirme kaynağı → Yalnızca GitHub seçeneğini seçin veya bir proxy belirleyin. Taşınabilir kopyalar da güncellemeleri denetler ve indirme için tarayıcıyı açar. |
| PawnIO kurulumu veya yükseltmesi | Çekirdek sensörleri el ile etkinleştirilip sürücü kurulumu veya yükseltmesi yetkilendirildiğinde Argus, gerekli yükleyicileri PawnIO'nun resmî GitHub Releases ve dosya dağıtım alan adlarından indirir. İstekleri alan hizmetler IP adresini, istek zamanını, dosya URL'sini ve Argus sürümünü görebilir. | Çekirdek sensörleri isteğe bağlıdır; kapalı bırakmak bu indirmeyi önler. Kayıtlı ayarların geri yüklenmesi sürücüleri otomatik olarak indirmez veya kurmaz. |
| Dış bağlantılar ve geri bildirim | Proje, sürüm, PawnIO, QQ grubu, Discord sunucusu veya Telegram kanalı bağlantılarına tıklamak tarayıcıyı veya ilgili uygulamayı açar. Sorun, grup mesajı, günlük veya ekran görüntüsü göndermek, gönderilen içeriği ve ilişkili hesap bilgilerini alıcıyla paylaşır. GitHub formu donanım desteği raporundan açıldığında adres, işlemci adını ve donanım kodunu içerir; raporu içermez. | Kullanıcı bağlantıları açar, ekleri seçer ve içeriği gönderir. Günlükler sistem ve donanım bilgilerinin yanı sıra kullanıcı klasör adları dahil hata yollarını içerebilir; hassas içerikler gönderim öncesinde gözden geçirilip kaldırılabilir. Donanım desteği raporu donanım modellerini, BIOS sürümünü ve ham sensör verilerini içerir; seri numarası, hesap adı veya yol içermez. Henüz desteklenmeyen bir disk için çalışma süresi ve toplam yazılan veri gibi SMART özniteliklerini de içerir. Kopyalanmadan önce tamamı gösterilir ve kullanıcı tarafından yapıştırılır. Herkese açık sorunlar ve ekleri başkaları tarafından görülebilir. |

Yapay zekâ erişimi varsayılan olarak kapalıdır. Açıldığında, bu bilgisayarda aynı Windows kullanıcısı tarafından çalıştırılan yapay zekâ istemcileri işlem, performans, geçmiş, hizmet ve başlangıç öğesi verilerini okuyabilir. Argus komut satırlarını, hesap adlarını, ağ bağlantılarını veya adreslerini vermez. Yapay zekâ istemcileri okuduklarını kendi gizlilik politikaları kapsamında kullandıkları model hizmetlerine gönderebilir. Bkz. [Yapay zekâ erişimi](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/ai-access.md) (Basitleştirilmiş Çince).

Resmî web sitesini, belgeleri ve indirmeleri Cloudflare sunar; IP adresini, istek zamanını, kaynak yolunu ve tarayıcı ya da istemci tanımlayıcısını işleyebilir. Belge araması tarayıcıda çalışır. Cloudflare, projeye gönderilen e-postaları sorumluya iletir. Bkz. [Cloudflare Gizlilik Politikası](https://www.cloudflare.com/privacypolicy/).

Web sitesindeki bir sayfa yüklendiğinde tarayıcı, projenin yıldız ve çatal sayılarını doğrudan GitHub API’sinden okur. GitHub IP adresini, istek zamanını ve tarayıcı tanımlayıcısını görebilir; istek çerez ya da yönlendiren sayfanın adresini içermez.

Üçüncü taraf hizmetler istek verilerini kendi gizlilik kurallarına göre işler:

- GitHub güncelleme indirmeleri, PawnIO yükleyici indirmeleri, web sitesindeki yıldız ve çatal sayıları ve sorun bildirimleri: [GitHub Gizlilik Bildirimi](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- `gh-proxy.com` ve şu anda oraya yönlendiren `gh-proxy.org`: [GH-Proxy Gizlilik Politikası](https://gh-proxy.com/privacy). `ghfast.top` hizmeti hakkında bilgi için [işletmecinin web sitesi](https://ghfast.top/) sayfasına bakın; özel proxy işletmecileri kendi gizlilik kurallarını yayımlar. Her işletmeci kendi proxy hizmetini yönetir. Yalnızca GitHub'ı seçmek proxy'lere güncelleme isteği gönderilmesini önler.
- QQ grupları ve QQ hizmetleri: [Tencent ürün politikaları](https://www.tencent.com/zh-cn/policies/) sayfasından bağlantısı verilen QQ Gizlilik Koruma İlkeleri.
- [Discord Gizlilik Politikası](https://discord.com/privacy).
- Telegram kanalı: [Telegram Gizlilik Politikası](https://telegram.org/privacy). El ile açılan diğer web siteleri kendi yayımlanan gizlilik politikalarını uygular.

Yönergeler için [güncelleme ayarları](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/updates.md) ve [çekirdek sensörleri](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/kernel-sensors.md) sayfalarına bakın (Basitleştirilmiş Çince). Gizlilikle ilgili konularda [GitHub Issues](https://github.com/Ray-lea/Argus/issues) üzerinden geliştiriciyle iletişime geçebilir, güvenlik açıkları veya hassas içerikler için [gizli güvenlik bildirimi](https://github.com/Ray-lea/Argus/security/advisories/new) kullanabilirsiniz.
