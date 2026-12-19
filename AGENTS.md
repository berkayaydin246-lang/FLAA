# BIL 305 — Proje çalışma kuralları

## Amaç ve kapsam

Bu proje, Biçimsel Diller ve Otomatlar dersi kapsamında düzenli ifadeden ε-NFA, DFA ve minimum DFA elde etmeyi ve minimum DFA üzerinde kelime simülasyonu yapmayı öğretir. Çalışan program kadar algoritmaların üç grup üyesi tarafından anlaşılması, elle uygulanabilmesi ve sözlü olarak açıklanabilmesi önemlidir.

- Birincil kaynak [bicimsel_diller_ve_otomata_proje_1.pdf](bicimsel_diller_ve_otomata_proje_1.pdf) dosyasıdır (4 sayfa). PDF'nin orijinal hükümlerini koru.
- [PROJECT_SPEC.md](PROJECT_SPEC.md) gereksinimleri, kabul kriterlerini, önerilen mimariyi ve belirsiz noktaları içerir. [TASKS.md](TASKS.md) geliştirme sırasını ve görevlerin doğrulama ölçütlerini içerir.
- Belgelerdeki önerileri PDF'nin zorunlu hükümlerinden ayırt et. Öğretim elemanından gelecek açıklamaları kaynaklarıyla birlikte ilgili belgelere işle.
- Planlama, başlangıç iskeleti, ortak veri modelleri, düzenli ifade ayrıştırıcısı, Thompson NFA, alt küme yapısıyla DFA, tablo doldurma ile minimum DFA, kelime simülasyonu ve konsol uygulaması tamamlandı. Automata Studio adıyla Türkçe Tkinter/ttk masaüstü arayüzü de tamamlandı. Algoritmalar, konsol ve gerçek Tk arayüzü test edildi. Kullanıcı arayüzündeki dönüşümler mevcut algoritma fonksiyonlarını çağırır.

## Teknik kurallar

- Alfabe sabit olarak `a`, `b`, `c` harflerinden oluşur. Düzenli ifade işlemleri `|`, örtük birleştirme (art arda yazma), `*`, `+`, `?` ve parantezdir. PDF'deki işlem önceliği korunur.
- Ayrıştırma ve bütün otomat dönüşümleri grubun kendi koduyla gerçekleştirilir. `re`, hazır regex işleyicileri, `automata-lib`, JFLAP ve benzeri hazır otomat araçları/kütüphaneleri kullanılmaz. Test beklentileri de bu araçlarla üretilmez.
- Thompson yapısı ile ε-NFA oluştur, alt küme yapısı ile DFA'ya dönüştür, PDF'nin izin verdiği tablo doldurma yöntemiyle DFA'yı minimize et. Her aşamanın eğitimsel çıktıları saklanabilmeli ve gösterilebilmelidir.
- Alt küme yapısı ile üretilen DFA ve minimum DFA, alfabedeki her sembol için her durumdan tam bir geçişe sahip olmalıdır. Regex'te `c` bulunmadığında da `c` geçişleri hesaplanır. Gereken tuzak durumu eklenir, minimizasyon sırasında eşdeğer durumlarla birleştirilebilir ve sonuçtaki durum sayısına dahil edilir.
- Kelime simülasyonu minimum DFA'da başlar. Boş kelime ε olarak değerlendirilir. Başlangıç durumu ve izlenen durumlar sırayla gösterilir, sonuç `KABUL` veya `RED` olur.
- Python 3.11 ile geliştirme önerilmiştir. Uygulamanın algoritmaları Python standart veri yapılarıyla gerçekleştirilir. Ek bağımlılığa ihtiyaç duyulursa bunun gerekçesi ve PDF'ye uygunluğu değerlendirilir.
- Algoritma modülleri Tkinter, konsol girdi/çıktısı ve kullanıcı arayüzü bilgisine bağımlı olmaz. Konsol ve önerilen Tkinter/ttk arayüzü aynı dönüşüm ve simülasyon işlevlerini kullanır.
- Basit ve açıklanabilir fonksiyonlar, açık durum ve geçiş temsilleri, anlamlı isimler ve algoritmik kararları açıklayan yorumlar kullan. Gereksiz katman, framework, veri tabanı, ağ bağlantısı, grafik çizim bağımlılığı veya ek özellik ekleme.
- Durum kümesi ve geçiş çıktıları tekrar çalıştırmalarda izlenebilir, tutarlı bir sırada sunulmalıdır. Durum etiketlerinin değişebilmesi matematiksel karşılaştırmada dikkate alınır.
- Her değişiklikte geçerli, hatalı ve sınır girdilerini değerlendir. Gereksinimlere göre kabul kriterleri karşılanmadan ilgili görevi tamamlandı sayma. Testler ileride standart `unittest` ve elle hesaplanmış örneklerle hazırlanabilir.

## Akademik çalışma ve yapay zekâ

PDF'nin 4. sayfası yapay zekânın konuyu öğrenme, kavramları anlama ve hata ayıklama amaçlarıyla kullanımına izin verir. Dönüşümleri açıklayamayan grup, çalışan bir programı olsa bile ilgili canlı test ve soru kriterlerinden puan alamaz. Her üye bütün aşamaları anlatabilmelidir.

- Grup, ayrıştırma, Thompson, ε-kapanış, alt küme yapısı, minimizasyon ve simülasyonun mantığını önce küçük örneklerde çalışır. Algoritmaların kendi uygulamasını yazar ve kararlarını gerekçelendirir.
- Yapay zekâdan kavram anlatımı, öğrenme planı, öğrencinin yazdığı kodun incelenmesi, test mantığının değerlendirilmesi ve hata ayıklama desteği alınabilir. Planlama, başlangıç iskeleti, veri modelleri, ayrıştırıcı, Thompson, alt küme yapısı, tablo doldurma, kelime simülasyonu, konsol ve Automata Studio masaüstü uygulamasının geliştirilmesi, sözde kod, testler ve çalıştırma açıklamaları için alınan yapay zekâ desteğini kullanım beyanında gerçeğe uygun şekilde belirt. PDF doğrudan yapay zekâya kod yazdırma konusunda ayrıca açık bir izin tanımlamadığı için grup kendi uygulamasını oluşturmayı esas alır. Grup üyeleri birlikte geliştirilen kodu inceleyip kendi bilgi ve hesaplarıyla doğrulamalıdır.
- Yapay zekâ yanıtları ders bilgisi, el hesapları ve testlerle denetlenir. Her üye kendisinin yazmadığı modülleri de okuyup algoritma adımlarını açıklayabilmelidir. İş bölümü bu ortak öğrenme sorumluluğunu ortadan kaldırmaz.
- Gruba özgü düzenli ifadeyi program çıktısıyla karşılaştırmadan önce grup üyeleri kâğıt üzerinde kendi el yazılarıyla NFA, DFA ve minimum DFA'ya dönüştürür. Yapay zekâ veya program tarafından üretilen çizimler el ile çözüm olarak kullanılmaz. Kendi el yazısıyla yapılan çözümün fotoğrafları rapora eklenir.
- Yapay zekâ kullanımı gerçekleştiğinde kullanılan araç, amaç, alınan destek ve öğrencilerin yaptığı doğrulama not edilir. Raporun sonunda şablondaki Yapay Zekâ Kullanım Beyanı eksiksiz ve gerçeğe uygun doldurulur. Beyan edilmeyen kullanım tespit edilirse proje sıfırla değerlendirilir.
- Grup 3 kişiden oluşur. Diğer gruplardan kod kopyalanmaz, kendi çözümü geliştirilir. PDF'ye göre gruplar arası benzerlik kontrolünde benzer bulunan projeler sıfırla değerlendirilir.

## Teslim ve sunum disiplini

- PDF sayfa 3'teki grup kayıt tablosunda her üye bilgilerini kendi grubunun boş satırına eksiksiz girer. Başkasının bilgilerini değiştirmez veya silmez. Grup kayıt son tarihi 12.12.2026 saat 23.59'dur. Grup bilgileri ve gruba özgü ifade ilgili tablodan doğrulanmalıdır.
- Paylaşılan rapor şablonunu kullan. Yazı tipi, başlıklar ve bölüm sırası korunur. Şablona uymayan raporlar değerlendirilmez. Rapor PDF, kaynak kod açıklama satırları içeren çalışır dosyalar, çalıştırma ve kurulum açıklaması ise `README.txt` biçiminde hazırlanır.
- Teslim arşivi `ogrencino_adsoyad.zip` adlandırmasına uyar. Türkçe karakter veya boşluk kullanılmaz. Arşiv kökünde `Rapor.pdf`, `README.txt` ve kaynak kodları içeren `kod/` bulunur.
- Her üye aynı içeriğe sahip arşivi kendi öğrenci numarası ve adıyla LMS'deki proje başlığına ayrı ayrı yükler. Son teslim 21.12.2026 saat 23.59'dur. Geç teslim veya LMS dışındaki teslimler kabul edilmez. Dosyayı yüklemeyen öğrenci projeden puan alamaz.
- Yüklenen kaynak kod sürümünü teslimden önce test et ve sabitle. Teslimden sonra kodda değişiklik yapılmaz. Sunumda yalnızca LMS'ye yüklenen kod sürümü kullanılır.
- Sunum 23.12.2026 Çarşamba günü ders saatindedir. Slayt hazırlanmaz. Bütün üyeler ders başında hazır bulunur, program sunum sırası gelmeden grubun bilgisayarında çalışır halde olur. Önce grubun ifadesi, ardından öğretim elemanının yeni düzenli ifadesi ve iki kelime canlı olarak çalıştırılır, sonrasında soru-cevap yapılır. Geçerli mazereti olmadan sunumda bulunmayan öğrenci sunum ve soru puanlarını alamaz.
