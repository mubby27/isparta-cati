# -*- coding: utf-8 -*-
"""Builds service + district + guide pages for Isparta Çatı Ustası (static, GitHub Pages).
Run: python build.py   (writes hizmet/*.html, bolge/*.html, rehber/*.html, sitemap.xml, robots.txt)
Rules: only true, general, checkable info. No prices, no fake reviews, no address. Finder disclosure on every page."""
import json, os, re, datetime

BASE = "https://mubby27.github.io/isparta-cati/"
PHONE = "+905411508239"
TODAY = datetime.date.today().isoformat()
HERE = os.path.dirname(os.path.abspath(__file__))

def slug(s):
    tr = str.maketrans("çğıöşüÇĞİÖŞÜâ", "cgiosuCGIOSUa")
    return re.sub(r"[^a-z0-9]+", "-", s.translate(tr).lower()).strip("-")

# ---------------- SERVICES ----------------
# name, icon, intro, signs[], steps[], cost_factors[], local (Isparta-specific), ask[], faq[(q,a)]
SERVICES = [
 dict(name="Çatı Tamiri", ico="🔧",
  intro="Çatının tamamını yenilemeden, sorunlu bölgeyi bulup onarmak. Kırık birkaç kiremit, kaymış mahya veya baca dibinden gelen bir sızıntı çoğu zaman noktasal tamirle çözülür.",
  signs=["Yağmurdan sonra tavanda büyüyen su lekesi","Bahçeye veya balkona düşmüş kiremit parçaları","Çatıda yerinden oynamış, dizisi bozulmuş kiremitler","Çatı arasında ıslak ahşap veya küf kokusu"],
  steps=["Usta çatı arasından ve dışarıdan suyun giriş noktasını arar","Kırık/kaymış kiremitler ve altındaki örtü kontrol edilir","Hasarlı parçalar aynı tip malzemeyle değiştirilir","Yağmur sonrası tekrar kontrol önerilir"],
  cost=["Hasarlı alanın büyüklüğü","Çatıya erişim (kat sayısı, iskele gerekip gerekmediği)","Aynı model kiremidin bulunabilirliği","Altta çürümüş çıta veya örtü çıkıp çıkmadığı"],
  local="Isparta'da kışın donma-çözülme döngüsü kiremitlerde kılcal çatlaklar açar; bu çatlaklar genellikle baharda sızıntı olarak ortaya çıkar. Kar eridikten sonra yapılan bir kontrol, küçük tamirin aktarmaya dönüşmesini önleyebilir.",
  ask=["Sorunun kaynağı kesin olarak nerede?","Tamir yeterli mi, yoksa aktarma mı gerekiyor? Neden?","Değişecek kiremit mevcut kiremitle aynı model mi?","İşçilik için garanti veriyor musunuz?"],
  faq=[("Küçük bir sızıntı kendiliğinden geçer mi?","Hayır. Su, kirişlere ve yalıtıma zarar vermeye devam eder; erken müdahale genelde daha ucuzdur."),("Tamir ne kadar sürer?","Noktasal tamirler çoğunlukla aynı gün biter; süreyi hasarın büyüklüğü ve hava durumu belirler.")]),
 dict(name="Çatı Aktarma", ico="🏠",
  intro="Kiremitlerin tek tek sökülüp altındaki su yalıtım örtüsü ve çıtaların yenilenmesi, sağlam kiremitlerin yeniden dizilmesidir. Çatının birçok yerinden su alıyorsa kalıcı çözüm genellikle aktarmadır.",
  signs=["Birden fazla odada sızıntı","Kiremit altı örtünün yıpranmış veya hiç olmaması","Çatıda dalgalanma, çökük görünen bölgeler","Her kış tekrar eden tamir ihtiyacı"],
  steps=["Kiremitler sökülür, sağlam olanlar ayrılır","Eski örtü ve çürük çıtalar sökülür","Yeni su yalıtım örtüsü (membran) serilir, yeni çıtalar çakılır","Kiremitler yeniden dizilir, eksikler yenisiyle tamamlanır; mahya ve dere detayları yapılır"],
  cost=["Çatı alanı ve eğimi (hesaplayıcıyla tahmin edebilirsiniz)","Kullanılacak örtünün tipi","Yenilenecek kiremit oranı","İskele, moloz atımı ve ısı yalıtımı eklenip eklenmeyeceği"],
  local="Aktarma, çatı arası ısı yalıtımı eklemek için en uygun zamandır: iskele zaten kurulu ve kiremitler zaten sökülüdür. Soğuk kışları olan Isparta'da bu, ısınma giderini düşürmeye yardımcı olur.",
  ask=["Teklif hangi marka ve kalınlıkta örtüyü içeriyor?","Çıtaların tamamı mı yenilenecek?","Kırılan kiremitlerin yerine gelecek kiremit kimden?","Moloz atımı ve iskele fiyata dahil mi?"],
  faq=[("Aktarma kaç gün sürer?","Çatının büyüklüğüne göre değişir; müstakil bir evde genelde birkaç gündür. Yağış olursa iş durur."),("Aktarmada tüm kiremitler değişir mi?","Hayır, sağlam kiremitler yeniden kullanılır; kırık olanlar yenisiyle değiştirilir.")]),
 dict(name="Kiremit Değişimi", ico="🧱",
  intro="Çatlamış, kırılmış veya rengi atmış kiremitlerin aynı tip kiremitle değiştirilmesi. Çatının geri kalanı sağlamsa en hızlı ve ekonomik onarımdır.",
  signs=["Dolu, kar veya rüzgâr sonrası kırık kiremit","Kiremit yüzeyinde pul pul dökülme","Aynı noktadan tekrar eden damlama"],
  steps=["Kırık kiremitlerin yeri ve modeli belirlenir","Aynı model/renk kiremit temin edilir","Kırıklar sökülür, yenileri kilitlenerek yerleştirilir"],
  cost=["Kiremit modeli ve bulunabilirliği","Değişecek adet","Çatıya erişim ve eğim"],
  local="Eski evlerde kullanılan bazı kiremit modelleri artık üretilmiyor olabilir. Bu durumda usta, görünmeyen arka bölümden sağlam kiremit alıp ön cepheye taşıyabilir; arka tarafa benzer model konur.",
  ask=["Aynı model bulunamazsa ne öneriyorsunuz?","Altındaki örtü de kontrol edilecek mi?"],
  faq=[("Tek bir kiremit için usta gelir mi?","Birçok usta gelir; ancak kısa bir iş için de ulaşım ve merdiven/iskele masrafı olabilir. Birkaç küçük işi birlikte yaptırmak mantıklıdır.")]),
 dict(name="Çatı Sızıntısı Tespiti", ico="🔍",
  intro="Tavandaki lekenin olduğu yer, suyun çatıya girdiği yer değildir. Su, kiriş ve örtü üzerinde ilerleyip başka yerde damlar. Doğru tespit, gereksiz masrafı önler.",
  signs=["Sadece rüzgârlı yağmurda akıtma","Kar eriyince başlayan damlama","Duvar üst köşelerinde kabaran boya"],
  steps=["Ne zaman aktığı sorulur (yağmur, kar, rüzgâr yönü)","Çatı arasından ıslak iz geriye doğru takip edilir","Baca dibi, dere, mahya, çatı penceresi ve oluk birleşimleri kontrol edilir","Gerekirse bölgeye su tutularak test yapılır"],
  cost=["Çatı arasına erişim","Çatının yüksekliği ve eğimi","Tespit sonrası gereken onarımın türü"],
  local="Isparta'da en sık görülen kaynaklardan biri saçak buzu: saçakta donan kar, eriyen suyun oluğa akmasını engeller ve suyu kiremit altına geri iter. Bu sızıntı sadece kar eriyen günlerde görülür.",
  ask=["Kaynağı nasıl tespit ettiniz? Fotoğraf gösterebilir misiniz?","Tespit ücreti tamire sayılıyor mu?"],
  faq=[("Leke kurudu, sorun çözüldü mü?","Genelde hayır; leke kurusa bile bir sonraki yağışta sızıntı tekrarlar. Kaynağı bulunmalıdır.")]),
 dict(name="Yağmur Oluğu Montajı ve Tamiri", ico="💧",
  intro="Oluk ve iniş boruları, çatıdan gelen suyu duvarlardan ve temelden uzaklaştırır. Sarkan, tıkanan veya kopan oluk hem cepheye hem de kiremit altına zarar verir.",
  signs=["Yağmurda oluğun üstünden su taşması","Sarkmış veya birleşim yerinden ayrılmış oluk","Duvar dibinde yosun, cephede su izleri"],
  steps=["Oluk hattı ve eğimi kontrol edilir","Tıkanıklık temizlenir, sarkan askılar yenilenir","Gerekirse alüminyum, PVC veya galvaniz oluk yenisiyle değiştirilir","İniş borusu suyu temelden uzağa verecek şekilde yönlendirilir"],
  cost=["Oluk malzemesi (PVC, alüminyum, galvaniz, bakır)","Metraj","Bina yüksekliği"],
  local="Kar yükü, Isparta'da oluk kopmalarının başlıca sebebidir. Askı aralığını sık tutmak ve saçakta kar tutucu kullanmak oluk ömrünü uzatır. Sonbaharda yaprak temizliği kış öncesi mutlaka yapılmalıdır.",
  ask=["Askılar kaç cm arayla takılacak?","Kar tutucu önerir misiniz?"],
  faq=[("Oluk temizliği ne sıklıkla yapılmalı?","Ağaç yakınındaki evlerde yılda en az bir kez, özellikle sonbahar sonunda.")]),
 dict(name="Çatı Isı Yalıtımı", ico="🧥",
  intro="Isı yükselir; yalıtımsız bir çatı arası evin ısısının önemli kısmını dışarı verir. Çatı arasına taş yünü, cam yünü veya XPS levha uygulanarak ısı kaybı azaltılır.",
  signs=["Üst kat odaları kışın çok soğuk, yazın çok sıcak","Saçakta buz sarkıtları (çatıdan ısı kaçtığının işareti)","Yüksek doğalgaz faturası"],
  steps=["Çatı arasının durumu ve nem kontrol edilir","Döşeme üstüne veya mertek arasına yalıtım malzemesi serilir","Buhar dengeleyici ve havalandırma detayları yapılır"],
  cost=["Alan","Malzeme türü ve kalınlığı","Çatı arasına erişim kolaylığı"],
  local="Isparta'nın yüksek rakımı ve soğuk kışları, çatı yalıtımını burada daha da önemli kılar. Isısı kaçmayan çatıda kar daha eşit erir, saçak buzu ve buna bağlı sızıntılar azalır.",
  ask=["Hangi malzeme ve kaç cm kalınlık öneriyorsunuz? Neden?","Nem ve havalandırma nasıl çözülecek?"],
  faq=[("Yalıtım aktarma olmadan yapılabilir mi?","Evet; çatı arasına erişim varsa yalıtım döşeme üzerine serilerek de yapılabilir.")]),
 dict(name="Çatı Su Yalıtımı (Membran)", ico="🛡️",
  intro="Kiremit altına serilen su yalıtım örtüsü, kiremitten sızan suyu oluğa yönlendiren ikinci savunma hattıdır. Eski çatılarda bu örtü çoğu zaman yıpranmış ya da hiç yoktur.",
  signs=["Kiremitler sağlam görünmesine rağmen sızıntı","Eski, katran kâğıdı kullanılmış çatı","Çatı arasında kiremit altı görünür şekilde yırtık örtü"],
  steps=["Kiremitler sökülür (aktarma ile birlikte yapılır)","Nefes alan membran veya bitümlü örtü bindirmeli serilir","Dere ve baca birleşimleri ek bantla güçlendirilir"],
  cost=["Alan","Membran tipi (nefes alan / bitümlü)","Aktarmayla birlikte yapılıp yapılmadığı"],
  local="Karın uzun süre kaldığı çatılarda kiremit altına su girme ihtimali artar; bu yüzden Isparta gibi karlı bölgelerde kaliteli bir kiremit altı örtü önemlidir.",
  ask=["Kullanılacak membranın markası ve gramajı nedir?","Bindirme payı kaç cm olacak?"],
  faq=[("Membran tek başına yeterli mi?","Membran ikinci savunma hattıdır; kiremit ve detayların da sağlam olması gerekir.")]),
 dict(name="Teras ve Düz Çatı Yalıtımı", ico="🏢",
  intro="Düz çatı ve teraslarda su hızlı akmaz, göllenir. Bitümlü membran, sıvı poliüretan veya benzeri uygulamalarla su geçirimsizlik sağlanır.",
  signs=["Alt kat tavanında yağmur sonrası leke","Teras zemininde göllenme ve çatlak","Parapet duvar diplerinde kabarma"],
  steps=["Yüzey temizlenir, çatlaklar onarılır","Eğim ve süzgeçler kontrol edilir","Seçilen yalıtım sistemi köşe ve parapet detaylarıyla uygulanır","Gerekirse üzerine koruma katmanı yapılır"],
  cost=["Alan","Sistem türü","Mevcut katmanın sökülmesi gerekip gerekmediği"],
  local="Donma-çözülme, teras yalıtımındaki küçük çatlakları her kış büyütür. Isparta'da teras yalıtımının kışa girmeden, kuru havada yapılması önerilir.",
  ask=["Eski katman sökülecek mi, üzerine mi uygulanacak?","Süzgeç ve parapet detayları nasıl yapılacak?"],
  faq=[("Teras yalıtımı kışın yapılır mı?","Çoğu sistem kuru ve donsuz yüzey ister; bu nedenle genellikle ilkbahar-sonbahar arasında yapılır.")]),
 dict(name="Sandviç Panel Çatı", ico="🏭",
  intro="Sandviç panel, iki metal sac arasında yalıtım dolgusu olan hazır çatı malzemesidir. Depo, atölye, ahır, işyeri ve bazı konutlarda hızlı kurulum için tercih edilir.",
  signs=["Vida yerlerinden damlama","Panel bini (ek) yerlerinden sızıntı","Paslanmış veya hasarlı panel"],
  steps=["Mevcut konstrüksiyon kontrol edilir","Paneller eğime göre yerleştirilir, contalı vidalarla sabitlenir","Mahya, saçak ve birleşim aksesuarları takılır"],
  cost=["Alan","Panel kalınlığı ve dolgu türü","Konstrüksiyon durumu"],
  local="Karlı bölgelerde panel çatıda kar yükü hesaba katılmalı; yeterli eğim ve taşıyıcı sistem gereklidir. Isparta'daki depo ve ahır çatılarında bu özellikle önemlidir.",
  ask=["Panel kalınlığı ve dolgu malzemesi nedir?","Konstrüksiyon kar yükü için yeterli mi?"],
  faq=[("Sandviç panel konutta kullanılır mı?","Kullanılır; ancak ses ve estetik açıdan kiremit kaplama da tercih edilebilir. Usta ile seçenekleri konuşun.")]),
 dict(name="Çelik Çatı Konstrüksiyon", ico="⚙️",
  intro="Ahşap yerine çelik profillerle kurulan çatı taşıyıcı sistemi. Çürüme ve böceklenme riski yoktur, geniş açıklıklarda avantaj sağlar.",
  signs=["Ahşap çatıda çürüme, sehim (esneme)","Yeni kat veya çatı katı eklenmesi","Geniş açıklıklı ticari yapı"],
  steps=["Ölçü ve statik ihtiyaç belirlenir","Profiller kesilir, kaynak veya cıvatayla montaj yapılır","Pas önleyici boya uygulanır, üzerine kaplama yapılır"],
  cost=["Alan ve açıklık","Profil tipi ve kalınlığı","Kaplama türü"],
  local="Yeni çatı veya kat ilavesi, belediyeden izin gerektirebilir. Çelik konstrüksiyonun kar yüküne göre hesaplanması Isparta koşullarında önemlidir.",
  ask=["Kar yükü hesabı yapıldı mı?","İzin/ruhsat gerekiyor mu?"],
  faq=[("Çelik çatı ses yapar mı?","Ses daha çok kaplamadan gelir; kiremit veya yalıtımlı panel kullanılınca azalır.")]),
 dict(name="Baca Dibi ve Kurşun İşleri", ico="🔥",
  intro="Baca çevresi, çatı penceresi ve duvar-çatı birleşimleri, sızıntının en çok görüldüğü yerlerdir. Bu birleşimler kurşun, alüminyum veya özel bantlarla kapatılır.",
  signs=["Baca çevresindeki tavanda leke","Baca dibinde çatlamış harç","Sadece rüzgârlı yağmurda akıtma"],
  steps=["Eski harç ve yıpranmış detay sökülür","Kurşun veya alüminyum dere/etek bölümü yerleştirilir","Bacaya bindirme yapılarak su yolu kapatılır"],
  cost=["Baca sayısı ve boyutu","Malzeme (kurşun, alüminyum, bant)","Çatıya erişim"],
  local="Kış boyunca soba ve kombi bacaları sıcak, çatı soğuk olduğundan baca çevresinde harç çabuk çatlar. Isparta'da bu detayın her sonbahar kontrol edilmesi faydalıdır.",
  ask=["Harç yerine kurşun/alüminyum detay mı yapılacak?","Baca içi de kontrol edilecek mi?"],
  faq=[("Baca dibini silikonla kapatmak yeterli mi?","Silikon geçici çözümdür; güneş ve donla kısa sürede bozulur.")]),
 dict(name="Mahya Tamiri", ico="📐",
  intro="Mahya, çatının en üstündeki birleşim hattıdır. Harçla tutturulmuş eski mahyalar zamanla çatlar, kayar ve içeri su alır.",
  signs=["Mahya kiremitlerinin yerinden oynaması","Mahya hattında dökülen harç","Çatının en üst noktasına yakın tavanda leke"],
  steps=["Gevşek mahya kiremitleri sökülür","Kuru mahya sistemi (havalandırmalı bant) veya yeni harç uygulanır","Mahya kiremitleri yeniden sabitlenir"],
  cost=["Mahya uzunluğu","Kuru sistem mi harçlı mı","Çatı eğimi"],
  local="Rüzgâr ve donma, mahya harcının başlıca düşmanıdır. Kuru mahya sistemleri hem havalandırma sağlar hem de harç çatlağı sorununu ortadan kaldırır.",
  ask=["Kuru mahya mı, harçlı mahya mı öneriyorsunuz?","Çatı arası havalandırması da sağlanacak mı?"],
  faq=[("Mahya tamiri tek başına yapılır mı?","Evet, çatının geri kalanı sağlamsa yalnızca mahya hattı onarılabilir.")]),
 dict(name="Shingle Çatı", ico="🧩",
  intro="Shingle, OSB levha üzerine çakılan bitümlü kaplama malzemesidir. Hafiftir, farklı çatı şekillerine uyum sağlar; bağ evleri ve villa tipi yapılarda sık kullanılır.",
  signs=["Shingle levhaların rüzgârla kalkması","Granüllerin dökülüp yüzeyin kelleşmesi","OSB altlıkta kabarma"],
  steps=["Altlık (OSB) kontrol edilir, gerekirse yenilenir","Su yalıtım altlığı serilir","Shingle levhalar bindirmeli çakılır, mahya ve kenar detayları yapılır"],
  cost=["Alan","OSB'nin yenilenip yenilenmeyeceği","Shingle kalitesi"],
  local="Shingle'ın soğukta kırılganlaştığı bilinir; bu yüzden Isparta'da montaj ılık havada yapılmalıdır. Kar yükü için altlık ve konstrüksiyon yeterli olmalıdır.",
  ask=["OSB kalınlığı nedir?","Montaj için hangi hava koşulunu bekliyorsunuz?"],
  faq=[("Shingle kiremitten daha mı iyi?","Her birinin avantajı var: shingle hafif ve esnek, kiremit daha uzun ömürlü olabilir. Seçim çatının yapısına bağlıdır.")]),
 dict(name="Ahşap Çatı Yapımı", ico="🪵",
  intro="Mertek, aşık ve dikmelerle kurulan geleneksel ahşap çatı karkası. Yeni yapılarda veya çürümüş eski çatının tamamen yenilenmesinde uygulanır.",
  signs=["Kirişlerde çürüme veya böceklenme","Çatı hattında belirgin çökme","Yeni yapı veya çatı değişikliği"],
  steps=["Eski çatı sökülür (yenilemede)","Emprenyeli ahşapla karkas kurulur","Tahta kaplama/OSB, membran ve çıta yapılır","Kiremit veya seçilen kaplama uygulanır"],
  cost=["Alan ve çatı formu","Ahşap türü ve emprenye","Kaplama malzemesi"],
  local="Karlı bölgelerde mertek aralığı ve kesitleri kar yüküne göre seçilmelidir. Emprenyeli (koruyucu işlem görmüş) ahşap, çürüme ve böceklenmeye karşı ömrü uzatır.",
  ask=["Ahşap emprenyeli mi?","Mertek kesiti ve aralığı nasıl belirlendi?"],
  faq=[("Çatı tamamen yenilenirken izin gerekir mi?","Yapının formu değişiyorsa belediyeye danışmak gerekir. Usta ve belediye size yol gösterebilir.")]),
 dict(name="Kar Hasarı Onarımı", ico="❄️",
  intro="Yoğun kar, oluk kopması, saçak hasarı, kırık kiremit ve saçak buzuna bağlı sızıntılara yol açabilir. Kış sonrası onarım ve acil geçici müdahaleleri kapsar.",
  signs=["Kopan veya sarkan oluk","Saçakta kırık kiremit","Kar eriyince başlayan tavan damlaması"],
  steps=["Acil durumda geçici koruma (branda, oluk açma) yapılır","Hava uygun olduğunda hasar tespiti yapılır","Oluk, saçak ve kiremit onarımları tamamlanır","Gelecek kış için kar tutucu ve yalıtım önerileri değerlendirilir"],
  cost=["Hasarın kapsamı","Acil müdahale gerekip gerekmediği","Oluk ve saçak uzunluğu"],
  local="Isparta'da kar yükü her kış çatıları zorlar. Karı çatıdan kendiniz temizlemeye çalışmayın; kaygan yüzey ciddi düşme riski taşır. Saçak önüne park etmemek ve yürümemek de önemlidir.",
  ask=["Geçici müdahale mi kalıcı onarım mı yapılacak?","Kar tutucu gerekli mi?"],
  faq=[("Kışın çatıda biriken karı atmak gerekir mi?","Çok yoğun kar birikiminde çatı ve oluk zarar görebilir; bu işi güvenlik ekipmanı olan ustaya bırakın.")]),
]

# ---------------- DISTRICTS ----------------
# Conservative, well-known facts only.
DISTRICTS = [
 dict(name="Isparta Merkez", note="İl merkezinde apartman, site ve müstakil evler bir arada bulunur. Apartmanlarda çatı işleri çoğunlukla yönetim kararıyla ve ortak giderden yapılır; teklif alırken yönetimle birlikte hareket etmek işi hızlandırır.", focus=["Çatı Aktarma","Çatı Isı Yalıtımı","Yağmur Oluğu Montajı ve Tamiri"]),
 dict(name="Eğirdir", note="Eğirdir, aynı adı taşıyan gölün kıyısında kurulu bir ilçedir ve elma bahçeleriyle bilinir. Göl kenarındaki nemli hava, ahşap çatı elemanlarında ve metal bağlantılarda yıpranmayı hızlandırabilir; periyodik kontrol önemlidir.", focus=["Çatı Tamiri","Ahşap Çatı Yapımı","Sandviç Panel Çatı"]),
 dict(name="Yalvaç", note="Yalvaç, antik Pisidia Antiokheia kentine ev sahipliği yapan tarihi bir ilçedir. Eski kerpiç ve taş yapılarda çatı ağırlığı ve taşıyıcı sistemin durumu dikkatle değerlendirilmelidir.", focus=["Çatı Aktarma","Ahşap Çatı Yapımı","Mahya Tamiri"]),
 dict(name="Şarkikaraağaç", note="Şarkikaraağaç, ilin doğusunda, Beyşehir Gölü'ne yakın bir ilçedir. Tarım yapılarının, depo ve ahırların yaygın olduğu bölgelerde panel ve çelik çatı ihtiyacı sık görülür.", focus=["Sandviç Panel Çatı","Çelik Çatı Konstrüksiyon","Çatı Tamiri"]),
 dict(name="Gelendost", note="Gelendost, Eğirdir Gölü'nün doğu kıyısında yer alır ve meyvecilik yaygındır. Soğuk hava depoları ve tarımsal yapılar için panel çatı ve yalıtım işleri önemlidir.", focus=["Sandviç Panel Çatı","Çatı Isı Yalıtımı","Kiremit Değişimi"]),
 dict(name="Senirkent", note="Senirkent, ilin kuzeyinde, dağ eteğinde bir ilçedir. Yamaçtan gelen yoğun yağışlarda olukların ve iniş borularının suyu binadan uzaklaştırabilmesi özellikle önemlidir.", focus=["Yağmur Oluğu Montajı ve Tamiri","Çatı Sızıntısı Tespiti","Çatı Tamiri"]),
 dict(name="Keçiborlu", note="Keçiborlu, Isparta'nın batısında, Afyonkarahisar ve Burdur yönüne giden yol üzerindedir. Müstakil evlerin ve köy yapılarının yaygın olduğu bölgede kiremit çatı bakımı en sık ihtiyaçtır.", focus=["Kiremit Değişimi","Çatı Aktarma","Baca Dibi ve Kurşun İşleri"]),
 dict(name="Uluborlu", note="Uluborlu, tarihi geçmişi olan ve kirazıyla tanınan bir ilçedir. Eski taş evlerde mahya ve baca dibi detayları, zaman içinde en çok yıpranan bölümlerdir.", focus=["Mahya Tamiri","Baca Dibi ve Kurşun İşleri","Çatı Aktarma"]),
 dict(name="Atabey", note="Atabey, il merkezine yakın bir ilçedir. Merkeze yakınlığı sayesinde ustaların ulaşımı kolaydır; keşif ve küçük onarımlar genellikle hızlı planlanabilir.", focus=["Çatı Tamiri","Çatı Isı Yalıtımı","Yağmur Oluğu Montajı ve Tamiri"]),
 dict(name="Gönen", note="Gönen, il merkezinin batısında yer alır. Müstakil ve bahçeli evlerin çok olduğu bölgede oluk temizliği ve kiremit bakımı, kış öncesi en çok istenen işlerdir.", focus=["Yağmur Oluğu Montajı ve Tamiri","Kiremit Değişimi","Kar Hasarı Onarımı"]),
 dict(name="Aksu", note="Aksu, ilin güneydoğusunda, dağlık ve ormanlık bir bölgededir ve Zindan Mağarası ile bilinir. Yüksek ve ormanlık bölgelerde kar yükü ile ağaç yaprağı kaynaklı oluk tıkanması sık görülür.", focus=["Kar Hasarı Onarımı","Yağmur Oluğu Montajı ve Tamiri","Ahşap Çatı Yapımı"]),
 dict(name="Sütçüler", note="Sütçüler, ilin güneyinde, Yazılı Kanyon'un da bulunduğu dağlık bir ilçedir. Dağınık yerleşimlerde ustanın ulaşımı planlamayı etkiler; birden fazla işi tek keşifte konuşmak zaman kazandırır.", focus=["Çatı Tamiri","Ahşap Çatı Yapımı","Çatı Aktarma"]),
 dict(name="Yenişarbademli", note="Yenişarbademli, Beyşehir Gölü'nün batısında, yüksek rakımlı bir ilçedir. Uzun ve sert kışlar nedeniyle çatı yalıtımı ve kar yüküne dayanıklı konstrüksiyon burada öne çıkar.", focus=["Çatı Isı Yalıtımı","Kar Hasarı Onarımı","Çelik Çatı Konstrüksiyon"]),
]

# ---------------- GUIDES ----------------
GUIDES = [
 dict(title="Çatı Aktarma Fiyatı Nasıl Hesaplanır? Teklif Karşılaştırma Rehberi",
  desc="Çatı aktarma teklifini oluşturan kalemler, metrajı kendiniz hesaplama ve teklifleri doğru karşılaştırma yöntemi.",
  body=[("Fiyatı oluşturan kalemler","<ul><li><b>Metraj:</b> Çatının eğimli gerçek alanı (taban alanından büyüktür).</li><li><b>Örtü:</b> Kiremit altı membranın tipi ve gramajı.</li><li><b>Çıta:</b> Tamamen mi kısmen mi yenileneceği.</li><li><b>Kiremit:</b> Kırılanların yerine yeni kiremit oranı ve modeli.</li><li><b>İskele ve güvenlik.</b></li><li><b>Moloz atımı.</b></li><li><b>Ek işler:</b> Oluk, mahya, baca detayı, ısı yalıtımı.</li></ul>"),
        ("Metrajı kendiniz hesaplayın","<p>Bina eni ve boyuna saçak taşmasını ekleyip çarpın, çıkan taban alanını eğim katsayısına bölün (30° eğimde yaklaşık 1,15 ile çarpmak gibi). <a href='../index.html#hesapla'>Metraj hesaplayıcımız</a> bunu sizin için yapar.</p>"),
        ("Teklifleri karşılaştırırken","<p>Aynı kalemlerin hepsi yazılı mı? Bir teklif ucuz görünüp iskeleyi, molozu veya örtüyü dışarıda bırakıyor olabilir. Kalem kalem yazılmış teklif isteyin ve malzeme markalarını sorun. İşçilik garantisinin süresini yazılı alın.</p>")]),
 dict(title="Kar Sonrası Çatı Kontrol Listesi",
  desc="Isparta'da yoğun kar sonrası çatınızda neye bakmalısınız? Güvenli, yerden yapılabilen 8 kontrol.",
  body=[("Yerden yapabileceğiniz kontroller","<ol><li>Oluklar sarkmış veya kopmuş mu?</li><li>Saçakta buz sarkıtları var mı? (Çatıdan ısı kaçıyor olabilir.)</li><li>Bahçede kiremit parçası var mı?</li><li>Mahya hattı düz mü?</li><li>Baca çevresinde harç dökülmüş mü?</li><li>Üst kat tavanlarında yeni leke var mı?</li><li>Çatı arasında ıslaklık, damlama var mı?</li><li>İniş boruları suyu temelden uzağa veriyor mu?</li></ol>"),
        ("Yapmamanız gerekenler","<p>Karlı veya buzlu çatıya çıkmayın, saçaktaki buzu kırmaya çalışmayın ve saçak altında durmayın. Bu işler için ekipmanlı bir ustaya başvurun.</p>")]),
 dict(title="Tavandaki Su Lekesi Nereden Geliyor?",
  desc="Tavan lekesinin en sık 6 kaynağı ve hangisinin sizde olduğunu anlamanın yolu.",
  body=[("En sık kaynaklar","<ul><li><b>Kırık veya kaymış kiremit:</b> Her yağmurda akıtır.</li><li><b>Baca dibi:</b> Rüzgârlı yağmurda akıtır.</li><li><b>Saçak buzu:</b> Kar eriyen günlerde akıtır.</li><li><b>Dere (iki çatı yüzeyinin birleşimi):</b> Sağanakta akıtır.</li><li><b>Tıkalı oluk:</b> Taşan su saçaktan içeri girer.</li><li><b>Tesisat:</b> Yağmurla ilgisiz akıyorsa çatı değil, su tesisatı olabilir.</li></ul>"),
        ("Ustaya ne söylemeli?","<p>Lekenin fotoğrafını, hangi havada aktığını ve ne zaman başladığını not edin. Bu bilgi, ustanın kaynağı hızlı bulmasını sağlar. <a href='../hizmet/cati-sizintisi-tespiti.html'>Sızıntı tespiti</a> sayfamıza da bakabilirsiniz.</p>")]),
 dict(title="Kiremit mi, Shingle mi, Sandviç Panel mi? Çatı Kaplaması Seçimi",
  desc="Üç yaygın çatı kaplamasının farkları, nerede kullanıldıkları ve karlı iklimde dikkat edilecekler.",
  body=[("Kiremit","<p>En yaygın konut kaplamasıdır. Uzun ömürlüdür, kırılan tek tek değiştirilebilir. Ağırdır; taşıyıcı sistemin buna uygun olması gerekir.</p>"),
        ("Shingle","<p>Hafif ve esnektir, karmaşık çatı formlarına uyar. OSB altlık ister; montajı ılık havada yapılmalıdır.</p>"),
        ("Sandviç panel","<p>Hızlı kurulur, yalıtım dolgusu içinde gelir. Depo, atölye, ahır ve işyerlerinde yaygındır. Vida ve ek yerlerinin iyi yapılması sızıntıyı önler.</p>"),
        ("Karlı iklimde","<p>Hangi kaplama seçilirse seçilsin, taşıyıcı sistem kar yüküne göre hesaplanmalı ve çatı eğimi karın kaymasına izin vermelidir.</p>")]),
 dict(title="Çatı Ustası Seçerken Sorulacak 10 Soru",
  desc="İşe başlamadan önce ustaya sormanız gereken sorular: teklif, malzeme, garanti, iskele ve güvenlik.",
  body=[("Sorular","<ol><li>Sorunun kaynağı nerede, fotoğrafla gösterebilir misiniz?</li><li>Tamir yeterli mi, aktarma mı gerekiyor? Neden?</li><li>Teklif kalem kalem yazılı olacak mı?</li><li>Hangi marka malzeme kullanacaksınız?</li><li>İskele ve güvenlik önlemleri fiyata dahil mi?</li><li>Moloz atımı kimde?</li><li>İş kaç gün sürer, yağış olursa ne olur?</li><li>İşçilik garantisi ne kadar, yazılı mı?</li><li>Daha önce yaptığınız işlerden örnek gösterebilir misiniz?</li><li>Ödeme planı nasıl?</li></ol>"),
        ("Neden önemli?","<p>Yazılı ve kalemli teklif, işin sonunda anlaşmazlık çıkmasını önler ve farklı ustaların tekliflerini adil karşılaştırmanızı sağlar.</p>")]),
 dict(title="Çatı Arasında Terleme Neden Olur, Nasıl Önlenir?",
  desc="Kışın çatı arasında görülen nem ve damlamanın nedeni, sızıntıdan nasıl ayırt edileceği ve kalıcı çözüm için yapılacaklar.",
  body=[("Terleme nedir?","<p>Çatı arasında su görmek her zaman çatının aktığı anlamına gelmez. Evin içindeki ılık ve nemli hava tavandaki boşluklardan çatı arasına çıkar. Soğuk ahşaba veya kaplamanın alt yüzüne değince suya dönüşür. Buna terleme veya yoğuşma denir.</p><p>Çok soğuk günlerde bu nem kırağı olarak donabilir. Hava ısınınca çözülür ve damlamaya başlar. Isparta gibi kışı soğuk geçen yerlerde, yağış olmadığı hâlde tavanda leke görülmesinin bir nedeni bu olabilir.</p>"),
        ("Terleme mi, sızıntı mı?","<ul><li><b>Yağmurda veya kar erirken akıyorsa</b> önce sızıntıdan şüphelenin.</li><li><b>Kuru ve soğuk havada ıslaklık varsa</b> terleme olasılığı yüksektir.</li><li><b>Islaklık tek noktadaysa</b> kırık kiremit, baca dibi veya dere gibi bir sızıntı kaynağı aranır.</li><li><b>Islaklık geniş bir yüzeye yayılmışsa</b>, ahşapta kırağı veya küf varsa terleme düşünülür.</li></ul><p>İkisi aynı anda da olabilir. Emin değilseniz <a href='../hizmet/cati-sizintisi-tespiti.html'>sızıntı tespiti</a> isteyin.</p>"),
        ("En sık nedenler","<ul><li>Çatı arası kapağının, tesisat ve kablo geçişlerinin çevresinde kalan açıklıklar</li><li>Banyo veya mutfak aspiratörünün havayı dışarı değil, çatı arasına vermesi</li><li>Saçak ve mahyada hava girişi ile çıkışının olmaması</li><li>Yalıtım malzemesinin saçaktaki hava girişini kapatması</li><li>Ev içinde nemin yüksek olması</li></ul>"),
        ("Ne yapılmalı?","<ol><li><b>Önce hava kaçağını kapatın.</b> Tavandaki boşluklar ve çatı arası kapağı sızdırmaz hâle getirilir. Soba ve baca geçişlerinde yanmaz malzeme gerekir; bu kısmı ustaya bırakın.</li><li><b>Aspiratörü dışarı bağlatın.</b> Borunun ucu çatı arasında kalmamalıdır.</li><li><b>Havalandırmayı sağlayın.</b> Hava saçaktan girip mahyadan çıkabilmelidir.</li><li><b>Yalıtımı doğru serdirin.</b> Malzeme saçaktaki hava yolunu kapatmamalıdır. Ayrıntılar <a href='../hizmet/cati-isi-yalitimi.html'>çatı ısı yalıtımı</a> sayfamızda.</li><li><b>Evdeki nemi azaltın.</b> Yemek ve banyo sırasında aspiratörü çalıştırın, evi kısa süreli havalandırın.</li></ol>"),
        ("Neden beklememeli?","<p>Uzun süren nem küfe, ahşabın çürümesine ve metal bağlantıların paslanmasına yol açabilir. Çatı arasına yalnızca güvenli bir girişiniz ve sağlam bir zemin varsa bakın. Islaklığın fotoğrafını çekin, o günkü havayı not edin ve ustaya gösterin.</p>")]),
]

# ---------------- TEMPLATE ----------------
CSS = open(os.path.join(HERE, "index.html"), encoding="utf-8").read().split("<style>")[1].split("</style>")[0]
CSS += ".crumb{font-size:.88rem;color:#cfd4df;margin-bottom:8px}.crumb a{color:#fff}.links a{display:inline-block;margin:4px 8px 4px 0}\n"

def wa_js(page):
    msg = f"Merhaba, Isparta Çatı Ustası sitesinden ({page}) yazıyorum. Keşif istiyorum."
    return ("<script>const WA='https://wa.me/%s?text='+encodeURIComponent(%s);"
            "document.querySelectorAll('[data-phone]').forEach(a=>{a.href=WA;a.target='_blank';a.rel='noopener'});</script>"
            % (PHONE.strip("+"), json.dumps(msg, ensure_ascii=False)))

def page(path, title, desc, h1, crumb, body, ld=None, label=""):
    depth = path.count("/")
    up = "../" * depth
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    html = f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">{lds}
<style>{CSS}</style></head><body>
<header class="top"><div class="wrap"><a class="logo" href="{up}index.html">Isparta <span>Çatı Ustası</span></a>
<a class="callbtn" href="#" data-phone>💬 WhatsApp</a></div></header>
<section class="hero"><div class="wrap"><div class="crumb"><a href="{up}index.html">Ana sayfa</a> › {crumb}</div>
<h1>{h1}</h1><p class="lead">{desc}</p>
<div class="ctas"><a class="btn p" href="#" data-phone>💬 WhatsApp'tan yazın – ücretsiz keşif</a><a class="btn s" href="{up}index.html#hesapla">Metraj hesapla</a></div></div></section>
{body}
<section style="background:#fff;border-top:1px solid var(--line)"><div class="wrap">
<h2>Diğer Hizmetler</h2><p class="links">{' '.join(f'<a href="{up}hizmet/{slug(s["name"])}.html">{s["name"]}</a>' for s in SERVICES)}</p>
<h2>İlçeler</h2><p class="links">{' '.join(f'<a href="{up}bolge/{slug(d["name"])}-cati-ustasi.html">{d["name"]}</a>' for d in DISTRICTS)}</p>
<h2>Rehberler</h2><p class="links">{' '.join(f'<a href="{up}rehber/{slug(g["title"])[:60].rstrip("-")}.html">{g["title"]}</a>' for g in GUIDES)}</p>
</div></section>
<footer><div class="wrap"><p><b>Isparta Çatı Ustası</b> · <a href="#" data-phone>WhatsApp</a></p>
<p>Bu site bir <b>yönlendirme hizmetidir</b>. Talepleri Isparta ve ilçelerinde çalışan bağımsız çatı ustalarına iletiriz; çatı işlerini, fiyatlandırmayı ve garantiyi işi üstlenen usta sağlar. Sözleşme ve ödeme doğrudan siz ve usta arasındadır.</p>
<p class="note" style="color:#9aa2b1">© 2027 Isparta Çatı Ustası · Güncelleme: {TODAY}</p></div></footer>
<a class="mcall" href="#" data-phone>💬 WhatsApp'tan Yazın – Ücretsiz Keşif</a>
{wa_js(label or h1)}</body></html>"""
    full = os.path.join(HERE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(html)
    return path

def lst(items, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{tag}>"

def faq_ld(faq):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}

def crumb_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}

pages = ["index.html"]
S = lambda inner, alt=False: f'<section{" style=\"background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)\"" if alt else ""}><div class="wrap">{inner}</div></section>'

for s in SERVICES:
    sl = slug(s["name"]); path = f"hizmet/{sl}.html"
    faqs = s["faq"]
    body = (S(f"<h2>{s['ico']} Isparta'da {s['name']} Nedir?</h2><p>{s['intro']}</p>") +
            S(f"<h2>Ne Zaman {s['name']} Gerekir?</h2>{lst(s['signs'])}", True) +
            S(f"<h2>{s['name']} Nasıl Yapılır?</h2><div class='steps'>" + "".join(f"<div class='card'><p>{x}</p></div>" for x in s['steps']) + "</div>") +
            S(f"<h2>Fiyatı Neler Belirler?</h2><p>Kesin fiyatı keşif sonrası usta yazılı olarak verir. Teklifi etkileyen başlıca kalemler:</p>{lst(s['cost'])}<p class='note'>Sitede fiyat yazmıyoruz; malzeme ve işçilik fiyatları sık değişir. Kalem kalem yazılı teklif isteyin.</p>", True) +
            S(f"<h2>Isparta İklimi ve {s['name']}</h2><p>{s['local']}</p>") +
            S(f"<h2>Ustaya Sorulacak Sorular</h2>{lst(s['ask'],'ol')}", True) +
            S("<h2>Sık Sorulan Sorular</h2>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faqs)))
    pages.append(page(path, f"Isparta {s['name']} | Isparta Çatı Ustası",
        f"Isparta ve ilçelerinde {s['name'].lower()} için yerel ustaya ulaşın. Belirtiler, yapılış, fiyatı belirleyen kalemler ve sorulacak sorular.",
        f"Isparta {s['name']}", s["name"], body,
        [faq_ld(faqs), crumb_ld([("Ana sayfa","index.html"),(s["name"],path)])], s["name"]))

svc = {s["name"]: s for s in SERVICES}
LOC = {'Isparta Merkez': "Isparta Merkez'de", 'Eğirdir': "Eğirdir'de", 'Yalvaç': "Yalvaç'ta", 'Şarkikaraağaç': "Şarkikaraağaç'ta", 'Gelendost': "Gelendost'ta", 'Senirkent': "Senirkent'te", 'Keçiborlu': "Keçiborlu'da", 'Uluborlu': "Uluborlu'da", 'Atabey': "Atabey'de", 'Gönen': "Gönen'de", 'Aksu': "Aksu'da", 'Sütçüler': "Sütçüler'de", 'Yenişarbademli': "Yenişarbademli'de"}
for d in DISTRICTS:
    path = f"bolge/{slug(d['name'])}-cati-ustasi.html"
    cards = "".join(f"<div class='card'><div class='ico'>{svc[f]['ico']}</div><h3><a href='../hizmet/{slug(f)}.html'>{f}</a></h3><p>{svc[f]['intro']}</p></div>" for f in d["focus"])
    others = [x for x in DISTRICTS if x is not d]
    body = (S(f"<h2>{LOC[d['name']]} Çatı İşleri</h2><p>{d['note']}</p><p>{d['name']} için çatı tamiri, aktarma, oluk ve yalıtım taleplerinizi WhatsApp'tan iletebilirsiniz. Talebiniz, bölgede çalışan bağımsız bir çatı ustasına aktarılır; usta sizinle iletişime geçip keşif yapar.</p>") +
            S(f"<h2>{LOC[d['name']]} En Çok İstenen Çatı Hizmetleri</h2><div class='grid'>{cards}</div>", True) +
            S("<h2>Nasıl Çalışır?</h2><div class='steps'><div class='card'><h3>Yazın</h3><p>WhatsApp'tan bölgenizi, sorunu ve varsa fotoğrafı gönderin.</p></div><div class='card'><h3>Usta arar</h3><p>Talebiniz bölgede çalışan bir ustaya iletilir.</p></div><div class='card'><h3>Keşif ve teklif</h3><p>Usta yerinde bakar ve yazılı teklif verir.</p></div><div class='card'><h3>Karar sizin</h3><p>Teklifi kabul etmek zorunda değilsiniz.</p></div></div>") +
            S(f"<h2>Kış Öncesi {d['name']} Çatı Kontrolü</h2>{lst(['Olukları yaprak ve çamurdan temizletin.','Kırık veya kaymış kiremitleri değiştirin.','Baca dibi ve mahya harcını kontrol ettirin.','Çatı arasında ıslaklık veya küf izi arayın.','Saçakta buz oluşuyorsa ısı yalıtımını değerlendirin.'])}<p><a href='../rehber/{slug(GUIDES[1]['title'])[:60].rstrip('-')}.html'>Kar sonrası kontrol listesini okuyun →</a></p>", True))
    pages.append(page(path, f"{d['name']} Çatı Ustası | Çatı Tamiri ve Aktarma – Isparta",
        f"{d['name']} (Isparta) için çatı tamiri, aktarma, oluk ve yalıtım talebi. WhatsApp'tan yazın, bölgede çalışan ustaya ulaşın.",
        f"{d['name']} Çatı Ustası", d["name"], body,
        [crumb_ld([("Ana sayfa","index.html"),(d["name"],path)])], d["name"]))

for g in GUIDES:
    path = f"rehber/{slug(g['title'])[:60].rstrip('-')}.html"
    body = "".join(S(f"<h2>{h}</h2>{c}", i % 2 == 1) for i,(h,c) in enumerate(g["body"]))
    art = {"@context":"https://schema.org","@type":"Article","headline":g["title"],"inLanguage":"tr","dateModified":TODAY,"description":g["desc"]}
    pages.append(page(path, f"{g['title']} | Isparta Çatı Ustası", g["desc"], g["title"], "Rehber", body,
        [art, crumb_ld([("Ana sayfa","index.html"),(g["title"],path)])], "rehber"))

with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in pages:
        f.write(f"<url><loc>{BASE}{'' if p=='index.html' else p}</loc><lastmod>{TODAY}</lastmod></url>\n")
    f.write("</urlset>\n")
open(os.path.join(HERE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
print(len(pages), "pages")
