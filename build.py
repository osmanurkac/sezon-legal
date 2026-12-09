# Statik sayfaları üretir: python3 build.py
MAIL = "osmantarikurkac1@gmail.com"
DATE_EN, DATE_TR = "3 December 2026", "3 Aralık 2026"
PRIV_EN, PRIV_TR = "9 December 2026", "9 Aralık 2026"

def page(title, file, en, tr):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Sezon</title><link rel="stylesheet" href="style.css"></head>
<body class="en"><main>
<header><a class="brand" href="./">sezon</a><div class="lang"><a data-l="en" href="{file}?lang=en">EN</a><a data-l="tr" href="{file}?lang=tr">TR</a></div></header>
<article lang="en">{en}</article>
<article lang="tr">{tr}</article>
<nav class="links"><a href="./">Support · Destek</a><a href="privacy.html">Privacy · Gizlilik</a><a href="terms.html">Terms · Koşullar</a></nav>
</main><script src="lang.js"></script></body></html>
"""

support_en = f"""<h1>Sezon support</h1><p class="meta">Colour season analysis, makeup and hair colour try-on from one selfie.</p>
<div class="card"><p><strong>Contact:</strong> <a href="mailto:{MAIL}">{MAIL}</a><br>We usually reply within 2 business days.</p></div>
<h2>Managing your subscription</h2><p>Open iPhone Settings → your name → Subscriptions → Sezon to change or cancel. Cancel at least 24 hours before the end of the current period to avoid renewal.</p>
<h2>Restoring purchases</h2><p>In the app, go to Profile (or the subscription screen) and tap “Restore purchase”. Use the same Apple Account you purchased with.</p>
<h2>Refunds</h2><p>Payments are processed by Apple. Request a refund at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<h2>Deleting your data</h2><p>In the app, go to Profile → “Delete my selfie and data”. This removes your photos and results from your device and deletes your invite records from our server.</p>"""
support_tr = f"""<h1>Sezon destek</h1><p class="meta">Tek selfie ile renk sezonu analizi, makyaj ve saç rengi deneme.</p>
<div class="card"><p><strong>İletişim:</strong> <a href="mailto:{MAIL}">{MAIL}</a><br>Genellikle 2 iş günü içinde yanıt veriyoruz.</p></div>
<h2>Aboneliğini yönetmek</h2><p>iPhone Ayarlar → adın → Abonelikler → Sezon yolunu izle. Yenilenmemesi için dönem bitiminden en az 24 saat önce iptal et.</p>
<h2>Satın alımları geri yüklemek</h2><p>Uygulamada Profil'e (ya da abonelik ekranına) git ve “Satın alımı geri yükle”ye dokun. Satın aldığın Apple hesabıyla giriş yapmış olmalısın.</p>
<h2>İade</h2><p>Ödemeleri Apple alır. İade talebini <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> adresinden yapabilirsin.</p>
<h2>Verilerini silmek</h2><p>Uygulamada Profil → “Selfie'mi ve verilerimi sil”. Fotoğrafların ve sonuçların cihazından, davet kayıtların sunucumuzdan silinir.</p>"""

privacy_en = f"""<h1>Privacy Policy</h1><p class="meta">Last updated: {PRIV_EN}</p>
<p>Sezon (“we”) is an iPhone app that finds your colour season from a selfie and shows colours, makeup and hair colours on your own face. This policy explains what data the app uses and why. Contact: <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>No account, no tracking</h2><p>Sezon has no sign-up. We do not use advertising, third-party analytics or tracking, and we do not sell data.</p>
<h2>Photos</h2><ul>
<li><strong>Your selfie</strong> and, if you use “Test someone”, a photo of another person (only with their permission).</li>
<li><strong>Photos you choose from your library:</strong> a profile photo, and a photo to try makeup on.</li>
<li><strong>Store scan photos:</strong> a photo of a clothing item or a product (for example lipstick) that you scan in a store or choose from your library.</li>
<li>Photos are checked on your device first (face position, light). When you accept the consent screen, the photo is sent over an encrypted connection to our server and to our AI provider (Kie.ai) only to analyse your colour season and to create the images you ask for (for example a hair colour on your profile photo).</li>
<li><strong>Makeup try-on runs entirely on your device.</strong> The photo you try makeup on is not uploaded.</li>
<li><strong>Store scan:</strong> the scan photo, together with your colour profile (season, palette, and skin, hair and eye colour; no name or other personal details), is sent to our server and our AI provider to recognise the item, its colour and texture and to explain whether it suits you. If you tap “See it on me”, the item photo and your photo (profile photo or selfie) are sent to create the try-on image.</li>
<li>Our server does not store your photos. The AI provider keeps uploaded files only temporarily to process the request and deletes them automatically.</li>
<li>Your selfie, results and generated images are stored on your device. You can delete them any time from Profile.</li></ul>
<h2>Data we keep on our server</h2><ul>
<li>A random device identifier created by the app and your anonymous purchase ID (RevenueCat), used for usage limits, abuse prevention and invites.</li>
<li>Usage counters (how many analyses or images were requested per day).</li>
<li>Invites: if a friend opens your invite link, the first name they type (optional), the time, their IP address (to prevent abuse) and, when they join, their season name.</li></ul>
<p>Deleting your data in Profile removes your invite records from our server. Usage counters (a random ID and a number, no photos or personal details) are kept to prevent abuse of the free limits.</p>
<h2>Purchases</h2><p>Subscriptions and the one-time report are processed by Apple. We use RevenueCat to check what you have purchased. RevenueCat receives an anonymous app user ID and purchase information, not your name or payment details. See <a href="https://www.revenuecat.com/privacy">RevenueCat’s privacy policy</a>.</p>
<h2>Permissions</h2><ul><li><strong>Camera:</strong> taking your selfie and scanning items in store. The scan photo is sent as described under “Photos”.</li>
<li><strong>Photos:</strong> choosing a photo (profile photo, makeup photo or a scan from your library), and saving wallpapers, story cards or your saved looks when you ask.</li>
<li><strong>Notifications:</strong> optional reminders (for example, trial ending, weekly outfits).</li></ul>
<h2>Children</h2><p>Sezon is not directed at children under 13 and we do not knowingly collect their data.</p>
<h2>Your rights</h2><p>You can access, correct or delete your data. Most data lives only on your device; for anything on our server, use “Delete my selfie and data” in the app or email us. If you are in the EU/UK or Türkiye (KVKK), you also have the right to object and to complain to your data protection authority.</p>
<h2>Changes</h2><p>We will update this page if the policy changes and change the date above.</p>"""
privacy_tr = f"""<h1>Gizlilik Politikası</h1><p class="meta">Son güncelleme: {PRIV_TR}</p>
<p>Sezon (“biz”), selfie'nden renk sezonunu bulan ve renkleri, makyajı, saç renklerini kendi yüzünde gösteren bir iPhone uygulamasıdır. Bu metin uygulamanın hangi verileri neden kullandığını açıklar. İletişim: <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>Hesap yok, izleme yok</h2><p>Sezon'da üyelik yoktur. Reklam, üçüncü taraf analitik ya da izleme kullanmayız, veri satmayız.</p>
<h2>Fotoğraflar</h2><ul>
<li><strong>Selfie'n</strong> ve “Birini test et”i kullanırsan başka bir kişinin fotoğrafı (yalnızca onun izniyle).</li>
<li><strong>Galerinden seçtiğin fotoğraflar:</strong> profil fotoğrafı ve makyaj denemek için seçtiğin fotoğraf.</li>
<li><strong>Mağaza taraması fotoğrafları:</strong> mağazada taradığın ya da galeriden seçtiğin bir kıyafetin veya ürünün (ör. ruj) fotoğrafı.</li>
<li>Fotoğraf önce cihazında kontrol edilir (yüz konumu, ışık). Rıza ekranını kabul ettiğinde fotoğraf şifreli bağlantıyla sunucumuza ve yapay zekâ sağlayıcımıza (Kie.ai) yalnızca renk sezonunu analiz etmek ve istediğin görselleri (ör. profil fotoğrafında saç rengi) üretmek için gönderilir.</li>
<li><strong>Makyaj denemesi tamamen cihazında yapılır.</strong> Makyaj denediğin fotoğraf yüklenmez.</li>
<li><strong>Mağaza taraması:</strong> tarama fotoğrafı, renk profilinle birlikte (sezon, palet; ten, saç ve göz rengi; ad ya da başka kişisel bilgi olmadan) ürünü, rengini ve dokusunu tanımak ve sana yakışıp yakışmadığını açıklamak için sunucumuza ve yapay zekâ sağlayıcımıza gönderilir. “Üzerimde gör”e dokunursan deneme görselini üretmek için ürün fotoğrafı ve fotoğrafın (profil fotoğrafı ya da selfie) gönderilir.</li>
<li>Sunucumuz fotoğraflarını saklamaz. Yapay zekâ sağlayıcısı yüklenen dosyaları yalnızca isteği işlemek için geçici olarak tutar ve otomatik olarak siler.</li>
<li>Selfie'n, sonuçların ve üretilen görseller cihazında saklanır. Profil'den istediğin zaman silebilirsin.</li></ul>
<h2>Sunucumuzda tuttuğumuz veriler</h2><ul>
<li>Uygulamanın oluşturduğu rastgele bir cihaz kimliği ve anonim satın alma kimliğin (RevenueCat): kullanım sınırları, kötüye kullanımı önleme ve davetler için.</li>
<li>Kullanım sayaçları (günde kaç analiz ya da görsel istendiği).</li>
<li>Davetler: bir arkadaşın davet linkini açarsa yazdığı ad (isteğe bağlı), zaman, IP adresi (kötüye kullanımı önlemek için) ve katıldığında sezonunun adı.</li></ul>
<p>Profil'den verilerini sildiğinde davet kayıtların sunucumuzdan silinir. Kullanım sayaçları (rastgele bir kimlik ve bir sayı; fotoğraf ya da kişisel bilgi içermez) ücretsiz sınırların kötüye kullanılmasını önlemek için kalır.</p>
<h2>Satın almalar</h2><p>Abonelikler ve tek seferlik rapor Apple üzerinden işlenir. Satın aldıklarını doğrulamak için RevenueCat kullanırız. RevenueCat'e anonim bir kullanıcı kimliği ve satın alma bilgisi gider; adın ya da ödeme bilgilerin gitmez. Ayrıntı: <a href="https://www.revenuecat.com/privacy">RevenueCat gizlilik politikası</a>.</p>
<h2>İzinler</h2><ul><li><strong>Kamera:</strong> selfie çekmek ve mağazada ürün taramak. Tarama fotoğrafı “Fotoğraflar” bölümünde anlatıldığı gibi gönderilir.</li>
<li><strong>Fotoğraflar:</strong> fotoğraf seçmek (profil fotoğrafı, makyaj fotoğrafı ya da galeriden tarama) ve istediğinde duvar kâğıdı, story kartı ya da kayıtlarını kaydetmek.</li>
<li><strong>Bildirimler:</strong> isteğe bağlı hatırlatmalar (ör. denemenin bitişi, haftalık kombinler).</li></ul>
<h2>Çocuklar</h2><p>Sezon 13 yaşından küçük çocuklara yönelik değildir; onların verilerini bilerek toplamayız.</p>
<h2>Hakların</h2><p>KVKK ve GDPR kapsamında verilerine erişme, düzeltme, silme, itiraz etme ve veri koruma kurumuna şikâyet etme hakkın vardır. Verilerin çoğu yalnızca cihazındadır; sunucumuzdaki kayıtlar için uygulamadaki “Selfie'mi ve verilerimi sil”i kullanabilir ya da bize e-posta gönderebilirsin.</p>
<h2>Değişiklikler</h2><p>Politika değişirse bu sayfayı ve yukarıdaki tarihi güncelleriz.</p>"""

terms_en = f"""<h1>Terms of Use</h1><p class="meta">Last updated: {DATE_EN}</p>
<p>By using Sezon you agree to these terms and to Apple’s <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard End User License Agreement (EULA)</a>, which applies to the app.</p>
<h2>What Sezon does</h2><p>Sezon gives colour, makeup and hair colour suggestions based on a photo, using on-device colour measurement and AI-generated images. Results are style suggestions, not professional, medical or cosmetic advice, and depend on light, camera and photo quality. Generated images are previews and may differ from real products or real hair dye results.</p>
<h2>Your photos</h2><p>Only upload photos of yourself, or of another person with their permission. Do not upload photos of children or content you do not have the right to use. You keep all rights to your photos.</p>
<h2>Subscriptions and purchases</h2><ul>
<li>Sezon Premium is available as a weekly subscription (with a free trial for new subscribers where offered) and a yearly subscription. A one-time full palette report is also available.</li>
<li>Payment is charged to your Apple Account when you confirm the purchase, or at the end of the free trial.</li>
<li>Subscriptions renew automatically unless cancelled at least 24 hours before the end of the current period. Your account is charged for renewal within 24 hours before the end of the period.</li>
<li>Manage or cancel in your Apple Account settings. Any unused part of a free trial is forfeited when you buy a subscription.</li>
<li>Prices are shown in the app before you buy and may vary by country.</li></ul>
<h2>Acceptable use</h2><p>Do not misuse the service, try to bypass usage limits, or reverse engineer it. We may limit access in case of abuse.</p>
<h2>Liability</h2><p>Sezon is provided “as is”. To the extent permitted by law, we are not liable for indirect damages or for decisions made based on the suggestions.</p>
<h2>Contact</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p>"""
terms_tr = f"""<h1>Kullanım Koşulları</h1><p class="meta">Son güncelleme: {DATE_TR}</p>
<p>Sezon'u kullanarak bu koşulları ve uygulamaya uygulanan Apple <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standart Son Kullanıcı Lisans Sözleşmesi'ni (EULA)</a> kabul etmiş olursun.</p>
<h2>Sezon ne yapar</h2><p>Sezon, cihaz içi renk ölçümü ve yapay zekâ ile üretilen görsellerle bir fotoğrafa dayanarak renk, makyaj ve saç rengi önerileri verir. Sonuçlar stil önerisidir; profesyonel, tıbbi ya da kozmetik tavsiye değildir ve ışığa, kameraya, fotoğraf kalitesine göre değişebilir. Üretilen görseller önizlemedir; gerçek ürünlerden ya da gerçek boya sonucundan farklı olabilir.</p>
<h2>Fotoğrafların</h2><p>Yalnızca kendi fotoğrafını ya da izni olan başka bir kişinin fotoğrafını yükle. Çocukların fotoğraflarını ya da kullanma hakkın olmayan içerikleri yükleme. Fotoğraflarının tüm hakları sende kalır.</p>
<h2>Abonelikler ve satın almalar</h2><ul>
<li>Sezon Premium haftalık abonelik (sunulduğu yerlerde yeni abonelere ücretsiz deneme ile) ve yıllık abonelik olarak sunulur. Tek seferlik tam palet raporu da vardır.</li>
<li>Ücret, satın almayı onayladığında ya da ücretsiz deneme bittiğinde Apple hesabından alınır.</li>
<li>Abonelik, dönem bitiminden en az 24 saat önce iptal edilmezse otomatik yenilenir. Yenileme ücreti dönem bitiminden önceki 24 saat içinde alınır.</li>
<li>Aboneliğini Apple hesabı ayarlarından yönetebilir ve iptal edebilirsin. Abonelik satın aldığında ücretsiz denemenin kullanılmayan kısmı geçersiz olur.</li>
<li>Fiyatlar satın almadan önce uygulamada gösterilir ve ülkeye göre değişebilir.</li></ul>
<h2>Kullanım kuralları</h2><p>Hizmeti kötüye kullanma, kullanım sınırlarını aşmaya çalışma ya da tersine mühendislik yapma. Kötüye kullanımda erişimi sınırlayabiliriz.</p>
<h2>Sorumluluk</h2><p>Sezon “olduğu gibi” sunulur. Yasaların izin verdiği ölçüde dolaylı zararlardan ya da önerilere dayanarak verilen kararlardan sorumlu değiliz.</p>
<h2>İletişim</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p>"""

for fn, t, en, tr in [("index.html", "Support", support_en, support_tr),
                      ("privacy.html", "Privacy Policy", privacy_en, privacy_tr),
                      ("terms.html", "Terms of Use", terms_en, terms_tr)]:
    open(fn, "w").write(page(t, fn, en, tr))
print("ok")
