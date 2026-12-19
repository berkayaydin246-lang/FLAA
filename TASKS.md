# BIL 305 — Aşamalı geliştirme planı

## Çalışma durumu ve tarihler

PDF incelemesi ve planlama tamamlandı. Kullanıcının yönlendirmesiyle `kod/` altında ortak veri modelleri, Shunting Yard ayrıştırıcısı, Thompson ε-NFA, alt küme yapısıyla DFA, tablo doldurma ile minimum DFA, kelime simülasyonu ve konsol uygulaması birlikte geliştirildi. Automata Studio masaüstü arayüzü de eklendi. Son kapsamlı çalıştırmada toplam 109 otomatik test başarılıdır. Ayrıntılar TEST_REPORT.md dosyasındadır. Modüller ve veri sözleşmesi [PROJECT_SPEC.md](PROJECT_SPEC.md) Bölüm 4'te, algoritmalar Bölüm 5.1–5.5'te, konsol kullanımı Bölüm 4.3'te ve çalıştırma komutları [README.txt](README.txt) içinde yer alır. Grup üyelerinin öğrenme ve sözlü sınav hazırlığı T02 ile T12 kapsamında devam eder. T09 masaüstü arayüzü tamamlandı; rapor, gruba özel el çözümü ve teslim hazırlığı görevleri izlenmeye devam eder.

| Tarih | PDF'deki koşul |
| --- | --- |
| 12.12.2026, 23.59 | Grup kayıtlarının son tarihi (geçmiştir, T01'de kayıt durumu doğrulanacak). |
| 21.12.2026, 23.59 | LMS üzerinden son teslim. |
| 23.12.2026, ders saati | Canlı sunum ve bireysel soru-cevap. |

Planlama tarihi 19.12.2026 itibarıyla, teslim için kalan süre kısadır. Önerilen çalışma sırası 19 Aralık'ta kayıt ve şablon doğrulaması, elle çözüm, ayrıştırma ve NFA/DFA çalışması, 20 Aralık'ta minimizasyon, simülasyon, konsol, test ve rapor çalışması, 21 Aralık'ta teslim kontrolü, prova ve zamanında yüklemedir. 22–23 Aralık'ta teslim edilmiş sürümle sunum provası yapılabilir. Tkinter arayüzü PDF'nin isteğe bağlı kısmıdır ve doğrulama ile teslim hazırlığına zaman kalması koşuluyla geliştirilir. Bu takvim tahminîdir, PDF'deki gerçek son tarihler sabittir.

## Görevler

Her görevin gereksinim referansları [PROJECT_SPEC.md](PROJECT_SPEC.md) içindeki R01–R26 maddeleridir. Tamamlanma kriteri üretilen sonucu, test kriteri ise sonucun nasıl denetleneceğini tanımlar. T01'de atanmış ifade öğrenilir, T02'deki el ile çözüm bu ifadenin program çıktısının alınmasından önce gerçekleştirilir.

### Aşama 0 — Planlama ve akademik hazırlık

#### T00 — PDF incelemesi ve planlama belgeleri

- [x] PDF'nin dört sayfasını incele ve önerilen mimariyi, gereksinimleri, kabul kriterlerini, belirsizlikleri ve geliştirme adımlarını belgele.
- Gereksinimler R01–R26.
- Tamamlanma kriteri — `AGENTS.md`, `PROJECT_SPEC.md`, `TASKS.md` proje kökünde oluşturulmuş, PDF hükümleri ve uygulama tercihleri açıkça belirtilmiş olmalıdır.
- Test kriteri — PDF'nin her sayfası planlama belgeleriyle karşılaştırılır. Algoritmalar, kütüphane yasağı, özgül ifade, grup, rapor, teslim, sunum, yapay zekâ ve puanlama hükümleri izlenebilir olmalıdır. T00 tamamlandıktan sonra kullanıcı başlangıç iskeleti aşamasına geçişi yönlendirmiştir.

#### T01 — Grup, atanmış ifade ve rapor şablonu doğrulaması

- [ ] PDF sayfa 3'teki grup kayıt tablosundan üç üyeli grubun bilgilerini ve gruba atanmış gerçek düzenli ifadeyi doğrula. Rapor şablonunu ilgili PDF bağlantısından edin.
- Durum — PDF'nin iki Google bağlantısı doğrulandı. Dosyalara erişim denemelerinde HTTP 401 döndü. Yetkili hesapla erişim veya grup ifadesi ile şablonun paylaşılması bekleniyor.
- Gereksinimler R12, R13, R15, R18.
- Bağımlılık — PDF'nin ilgili bağlantıları ve grup üyelerinin bilgileri.
- Tamamlanma kriteri — Üç üyenin kayıt durumu, atanmış ifade ve rapor şablonunun gerçek dosyası bilinir. Kayıt son tarihi geçmiş olduğundan varsa kayıt sorunu öğretim elemanıyla netleştirilir.
- Test kriteri — Her üye kendi kayıt bilgisini doğrular. Atanmış ifade tablodakiyle karakter karakter eşleşir, şablon açılır ve bölümleri, yazı tipi, başlık sırası incelenir. Diğer öğrencilerin verilerine dokunulmaz.

#### T02 — Algoritmaları öğrenme ve gruba özel ifadenin elle çözümü

- [ ] Üç üye düzenli ifade önceliğini, ε-geçişli Thompson parçalarını, ε-kapanışı/move işlemini, alt küme yapısını, tablo doldurmayı ve simülasyonu küçük örneklerle çalışsın. Ardından gruba özgü ifadeyi önce kâğıt üzerinde kendi el yazılarıyla çözsünler.
- Gereksinimler R02–R10, R13, R14, R22–R25.
- Bağımlılık — T01'in atanmış ifade bilgisi. Genel öğrenme çalışmaları T01 sürerken başlayabilir.
- Tamamlanma kriteri — Gerçek el yazısıyla NFA, DFA alt kümeleri, ayırt edilebilirlik tablosu/eşdeğerlik sınıfları ve minimum DFA tamamlanır. Fotoğraflar rapor için hazırdır. Her üye bir örneği baştan sona kendi cümleleriyle anlatabilir. Yapay zekâ desteği varsa kullanım notu tutulur.
- Test kriteri — Üyeler birbirlerinin ε geçişlerini, alt kümelerini, a/b/c tamlığını, başlangıç/kabul durumlarını ve işaretlemelerini elle kontrol eder. KABUL ve RED için örnek kelime yolları çıkarılır. El ile çözüm program çıktısıyla ilk karşılaştırmadan önce tamamlanır ve gerçek kâğıt fotoğrafları okunabilir olmalıdır.

### Aşama 1 — Algoritma katmanı

#### T03 — Başlangıç iskeleti, Python veri modeli ve düzenli ifade ayrıştırıcısı

- [x] `kod/` altında `main.py`, `models.py`, `regex_parser.py`, `thompson.py`, `subset_construction.py`, `minimizer.py`, `simulator.py`, `formatter.py`, `gui.py`, `tests/` yapısını oluştur. Her modülün sorumluluğunu ve algoritma fonksiyonlarının imzalarını tanımla.
- [x] Ortak NFA/DFA veri sınıflarını, sabit alfabeyi, ε temsili ve geçiş erişimini hazırla. Model oluşturulurken başlangıç/kabul durumları, geçiş hedefleri ve DFA'nın tamlığını denetle.
- [x] Sayısal sıralı durum adlarını ve ortak NFA/DFA tablo satırlarını hazırla. Okunaklı konsol biçimlendirmesi ve temel `unittest` testlerini oluştur.
- [x] Shunting Yard mantığını, birleştirme ekleme kuralını, sözde kodu, örnek çalışma tablosunu, boş regex kararını ve sözlü sınav sorularını Bölüm 5.1'de hazırla.
- [x] `validate_expression`, `insert_concatenation`, `to_postfix` fonksiyonlarının giriş/çıkış sözleşmelerini ve `parse_regex` çağrı sırasını tanımla.
- [x] `tests/test_regex_parser.py` içinde istenen yedi postfix örneğini, örtük birleştirmeyi, önceliği, tekli operatörleri, hatalı karakter/operand/parantezleri, boş regex ve çağrı tekrarı durumlarını test et.
- [x] `regex_parser.py` içinde ham doğrulama, örtük konkatenasyon ekleme ve Shunting Yard postfix dönüşümü birlikte geliştirildi.
- [x] Ayrıştırıcı kodunu incele, bulunan hataları gider ve tüm testlerin geçtiğini doğrula.
- Durum — T03 teknik uygulaması tamamlandı. Önceki iskeletin 70 `NotImplementedError` çağrısına neden olan üç fonksiyon uygulandı. 12 ayrıştırıcı testi ve 16 mevcut model/biçimlendirme testi başarıyla çalıştı (28/28). Yedi zorunlu postfix çıktısı doğrulandı, T04'e ancak bundan sonra geçildi. Grup üyelerinin uygulamayı kendi açıklamalarıyla incelemesi T02/T12 öğrenme ve sunum görevlerinin parçasıdır.
- Test çalıştırma — `kod/` içinden `python -B -m unittest discover -s tests -v`. Yalnız ayrıştırıcı testleri için `python -B -m unittest discover -s tests -p 'test_regex_parser.py' -v`.
- Gereksinimler R01–R03, R10, R16, R23.
- Bağımlılık — T00 ve ayrıştırma konusundaki öğrenme çalışması.
- Tamamlanma kriteri — Başlangıç iskeleti, alfabe, NFA/DFA veri sözleşmesi, tablo biçimlendirme ve ayrıştırma modülü hazırdır. Her geçerli ifade beklenen önceliklerle postfix dizisine çevrilebilir. Modüller arayüzden bağımsızdır ve döngüsel bağımlılık içermez.
- Test kriteri — Veri modeli testlerinde çok hedefli NFA geçişi, ε, eksik geçiş, geçersiz durum ve sembol, DFA'nın tamlığı, tek hedef koşulu ve bağımsız geçiş sözlükleri doğrulanmıştır. Biçimlendirme testlerinde sayısal kimlik sırası, q/D/M adları, başlangıç/kabul işaretleri ve aynı veri için aynı çıktı doğrulanmıştır. Ayrıştırıcı tamamlandığında `a|bc`, `ab*`, `a(b|c)+a?`, `(a|b)c`, iç içe parantezler ve seçilen postfix zinciri davranışı için bağımsız postfix beklentileri karşılanır. Boş ifade, `a|`, `|a`, `()`, `a(b`, `*a`, `a||b`, `d` ve boşluk için anlaşılır hata döner. Hazır regex kullanılmadığı incelenir.

#### T04 — Thompson ε-NFA oluşturma

- [x] Postfix yığınıyla Thompson algoritmasının mantığını ve altı işlem için ayrı bağlantı kurallarını/sözde kodu Bölüm 5.2'de hazırla.
- [x] Her literal ve operatör için ayrı yardımcı fonksiyonları uygula ve postfix diziyi parçalar yığınıyla NFA'ya dönüştür. Yerel durum kimlikleri ve hedef kümeleriyle durumların ve geçişlerin korunmasını sağla.
- [x] Her operatörü, iç içe/birleşik ifadeleri, NFA tablosunu ve hatalı postfix girdilerini doğrula. Test amaçlı basit NFA simülatörü ile beklenen dilleri kontrol et.
- [x] Kod incelemesini, otomatik testleri ve sözlü sınav özetini tamamla.
- Durum — T04 teknik uygulaması tamamlandı. `test_thompson.py` içinde 14 yeni test yöntemi eklendi, toplam 42 test başarıyla çalıştı. PDF örneklerinin NFA durum sayıları sırasıyla 14, 14 ve 12; iç içe `((a|b)c)*` örneği 10 durum üretti. Dört birleşik örnek için 484 kısa kelime karşılaştırması başarılı. Alt küme yapısı (T05) bu doğrulamanın ardından başlatıldı.
- Gereksinimler R01–R03, R05, R10, R23.
- Bağımlılık — T03.
- Tamamlanma kriteri — Altı işlem için beklenen ε-NFA bağlantıları kurulmuş, benzersiz durumlar, tek başlangıç ve tek kabul durumu tanımlanmış, NFA durum sayısı ve geçiş tablosuna esas veriler hazırdır.
- Test kriteri — Her operatörün küçük örneği için beklenen bütün geçişler ve başlangıç/kabul durumlarıyla karşılaştırma yapılır. Önerilen Thompson varyantıyla `ab` 4, `a*` 4; PDF'nin üç örneği sırasıyla 14, 14 ve 12 NFA durumu üretir. Tüm geçiş hedefleri tanımlı durumlara gider ve durumlar erişilebilirdir. Test simülatörü ε döngülerinde sonlanır. `python -B -m unittest discover -s tests -v` 42/42 başarılıdır. Üyelerin elle çizim ve `+`, `?`, `*` arasındaki ε bağlantı farkını açıklama çalışması T02 ve T12 kapsamındadır.

#### T05 — Alt küme yapısı ile tam DFA

- [x] ε-kapanış, move, NFA durum kümeleri, DFA başlangıç/kabul durumları, boş küme ve tuzak durum kavramlarını Bölüm 5.3'te örnekle açıkla. Fonksiyon sözleşmeleri ve sözde kodları hazırla.
- [x] `subset_construction.py` içinde `epsilon_closure`, `move` ve kuyruk tabanlı `to_dfa` fonksiyonlarını uygula. `frozenset` ile benzersiz NFA kümesi eşlemelerini ve boş alt küme dahil yalnız erişilebilir DFA durumlarını üret.
- [x] Sabit `a, b, c` alfabesindeki her sembolün tek hedefe gittiğini, regex'te `c` bulunmadığı durumda da geçişlerin boş küme tuzağına bağlandığını doğrula.
- [x] DFA durumlarının NFA alt küme ilişkisini `dfa_table(dfa, nfa_subsets=eşleme)` ile okunaklı geçiş tablosunda göster.
- [x] Epsilon döngüleri, boş küme, çok hedefli NFA geçişleri, farklı kelimelerde NFA/DFA dil eşdeğerliği, erişilebilirlik, tamlık ve determinizm testlerini çalıştır.
- Durum — T05 teknik uygulaması tamamlandı. `tests/test_subset_construction.py` içinde 16 yeni test yöntemi eklendi, toplam 58 test başarılı. 15 ifade için uzunluğu 0–4 olan tüm 121 kelimenin NFA ve DFA kabul sonucu karşılaştırıldı (1815 karşılaştırma). Bağımsız ε-kapanış hesabıyla bütün DFA geçişleri ve kabul koşulları denetlendi. `a|b` örneğinde D0 = `{q0, q2, q4}`, D1 = `{q1, q5}`, D2 = `{q3, q5}`, D3 = `∅` ve tüm `c` geçişleri D3'e ulaşır. Minimizasyon T06 bu doğrulamadan sonra başlatıldı.
- Gereksinimler R01, R06, R08, R10, R23.
- Bağımlılık — T04.
- Tamamlanma kriteri — NFA'dan tam bir DFA oluşur. Her DFA durumunun NFA kümesi bilinir. Başlangıç ve kabul durumları belirlenir, a/b/c için geçişler tamdır.
- Test kriteri — ε döngüsü içeren `(a?)*` ile kapanış sonlanır. Başlangıç ve her sembol geçişi elle belirlenen örnekler ve bağımsız ε-kapanış yöntemiyle karşılaştırılır. `a` örneğinde boş alt küme keşfedilir, `a`, `ab`, `a|b`, `(a|b)*abb` örneklerinde her `c` geçişi tuzağa gider ve tuzak a, b, c ile kendine döner. `(a|b|c)*` için erişilemeyen boş alt küme eklenmez. DFA kümelerinin benzersizliği, erişilebilirliği, kabul koşulu ve her durum için tam üç tek hedefli geçiş denetlenir. Test komutu `kod/` içinde `python -B -m unittest discover -s tests -v` ve yalnız bu aşama için `python -B -m unittest discover -s tests -p 'test_subset_construction.py' -v`.

#### T06 — Tablo doldurma ile minimizasyon

- [x] Table Filling yöntemini küçük DFA üzerinde açıkla, işaretleme ve sınıf oluşturma sözde kodunu Bölüm 5.4'te hazırla.
- [x] `minimizer.py` içinde erişilebilir durumları belirle, sırasız durum çiftlerini işaretle ve sabit noktaya kadar yinele. İşaretlenmemiş eşdeğer durumları gruplandırıp tam minimum DFA'yı üret.
- [x] `MinimizationResult` ile minimum DFA'yı, eski durum gruplarını, ayırt edilebilirlik işaretlerini, erişilemeyen durumları sakla. `formatter.py` içinde iki okunaklı tabloyu ve minimum DFA geçiş tablosunu üret.
- [x] Orijinal ve minimum DFA'nın dil eşdeğerliğini ürün durumları aramasıyla doğrula. Minimum DFA'da kalan her farklı durum çiftinin ayırt edilebilirliğini bağımsız test et.
- [x] `a`, `b`, `c` geçişlerinin tamlığını, erişilebilirliği, tuzak durum sayımını, sabit nokta ve eşdeğer ölü durum birleşmesini denetle. Test raporunu ve sözlü sınav özetini tamamla.
- Durum — T06 teknik uygulaması tamamlandı. `tests/test_minimizer.py` içinde 15 yeni test yöntemi eklendi, toplam 73 test başarılı. 17 düzenli ifade için beklenen durum sayısı ve kesin ürün grafiği eşdeğerliği doğrulandı. Sabit tohumla oluşturulan 80 tam DFA da bağımsız ürün ve minimumluk denetimlerinden geçti. PDF örnekleri 5, 5 ve 4 tam minimum DFA durumu üretir. `a|b` örneği 4 DFA durumundan `{D0}`, `{D1,D2}`, `{D3}` olmak üzere 3 minimum duruma iner. T07 kelime simülasyonu bu doğrulamadan sonra başlatıldı.
- Gereksinimler R07, R08, R10, R23.
- Bağımlılık — T05.
- Tamamlanma kriteri — Minimum otomat, durum sayısı, başlangıç ve kabul durumları, geçişler ve eski DFA durumlarının sınıfları hazırdır. Tablo doldurma işaretlemeleri grup tarafından izlenebilir.
- Test kriteri — `a` için 3, `a*` için 2, `(a|b|c)*` için 1, PDF örnekleri için sırasıyla 5, 5 ve 4 durum doğrulandı. Eşdeğer kabul/ölü durumlar, erişilemeyen durumlar ve yalnız `c` ile ayırt edilen çiftler sınandı. Her yeni durumun a/b/c geçişi vardır. İşaret tablosundaki her çift bağımsız ürün aramasıyla doğrulanır, başlangıç ve kabul sınıfları tutarlıdır. Her farklı minimum durum çifti için ayırt edici kelime bulunur. Sınıf eşlemesi bütün sembol geçişlerini korur. Test komutu `kod/` içinde `python -B -m unittest discover -s tests -v`, yalnız minimizasyon için `python -B -m unittest discover -s tests -p 'test_minimizer.py' -v`.

#### T07 — Kelime simülasyonu ve dönüşüm akışı

- [x] `simulator.py` içinde minimum DFA simülasyonunu uygula. Ayrıştırma ve dönüşüm fonksiyonlarını sırasıyla çağırarak üç otomatın ve eşlemelerinin arayüzden bağımsız elde edilebildiğini doğrula.
- [x] `SimulationResult` içinde kelime, başlangıç, okunan semboller, durum izi, son durum, kabul/red ve geçersiz karakter konumunu elde et. `simulation_steps_table` ile adım satırlarını hazırla.
- [x] Boş kelime, tuzak geçişlerinin tamamı, alfabe dışı karakterler, tekrar simülasyon ve NFA/minimum DFA karşılaştırması testlerini çalıştır.
- Durum — T07 teknik uygulaması tamamlandı. `test_simulator.py` içinde 9 test yöntemi eklendi. 10 düzenli ifade için uzunluğu 0–4 olan 121 kelimenin tamamı (1210 karşılaştırma) bağımsız NFA kabulüyle eşleşti. Her durum izi minimum DFA geçiş tablosuyla doğrulandı. Boş kelime ve alfabe dışı girdiler beklenen sonuçları verir.
- Gereksinimler R04, R09, R10, R23.
- Bağımlılık — T03–T06.
- Tamamlanma kriteri — Tek bir ifade üç dönüşüm sonucunu ve eşlemeleri üretir. Simülasyon aynı minimum DFA üzerinde tekrar çağrılabilir. Başlangıç, her sembol, sonraki durum ve kabul/red kararı veri olarak döner.
- Test kriteri — `a*` ve boş metin `KABUL`, `a+` ve boş metin `RED` olur. `a` ve `ab` başlangıç → kabul → tuzak izini verir. `abcc` kelimesi tuzakta da kalan tüm adımları gösterir. `ad` alfabe dışı karakter nedeniyle açıklamalı `RED` verir. Her geçerli kelimenin izi n+1 uzunluktadır ve minimum DFA tablosuyla tutarlıdır. `PROJECT_SPEC.md` Bölüm 6'daki beklenen diller ve minimum DFA simülasyonu ile NFA karşılaştırmaları doğru sonuçlanır.

### Aşama 2 — Kullanıcı arayüzleri

#### T08 — Okunaklı ve bağımsız konsol uygulaması

- [x] `main.py` ile ifade girişini ve tekrar kullanılabilir kelime simülasyonu döngüsünü tamamla. `formatter.py` ile düzenli ifade, postfix, NFA/DFA/minimum DFA geçiş tabloları ve sayıları, alt küme eşlemeleri, durum grupları, tuzaklar, çift işaretleri ve simülasyon adımlarını konsolda göster.
- [x] Geçersiz regex, geçersiz kelime ve menü seçimi için açıklayıcı hata oluştur. Yeni regex, başka kelime, boş kelime ve çıkış/EOF/Ctrl+C yollarını denetle.
- [x] `test_console.py` ile gerçek konsol giriş noktasını uçtan uca çalıştır. `README.txt` içinde Python gereksinimlerini, çalıştırma komutlarını, menüyü ve test komutlarını belgele.
- Durum — T08 tamamlandı. 6 yeni konsol test yöntemi dahil toplam 88/88 test başarılı. Gerçek süreç üzerinden PDF örneklerinin 5/5/4 minimum durum sayıları ve kelime sonuçları doğrulandı. `python kod/main.py` ile `kod/` içinden `python main.py` çalışıyor. Tek regex için minimizasyonun bir kez çağrıldığı ve aynı minimum DFA nesnesinin tekrar kullanıldığı testle kontrol edildi.
- Gereksinimler R04–R11, R16, R20.
- Bağımlılık — T07.
- Tamamlanma kriteri — `python main.py` komutu tüm PDF işlevlerine erişir. NFA sayısı ve geçiş tablosu, DFA alt küme eşlemesi ve geçişleri, minimum DFA sayısı ve geçiş tablosu, sıralı durum izi ve sonuç gösterilir. Birden fazla kelime ve yeni düzenli ifade denenebilir.
- Test kriteri — Temiz konsol süreçlerinde PDF'nin üç örneği çalıştırıldı. Belirlenen minimum durum sayıları, kabul/red ve ε sonuçları Bölüm 6 ile karşılaştırıldı. Hatalı ifade, tekrar deneme, boş kelime, tuzak, yeni ifade ve kapanış senaryoları başarılı. Konsol Tkinter başlatmadan çalışır. Tüm testler `kod/` içinde `python -B -m unittest discover -s tests -v` ile çalıştırılır.

#### T09 — Automata Studio Tkinter/ttk masaüstü arayüzü (PDF'de isteğe bağlı)

- [x] Türkçe Automata Studio arayüzünü açık arka plan ve mavi vurguyla oluştur. Regex alanı, Dönüştür/Temizle düğmeleri, hazır örnek seçimi ve dört sekmeyi ekle.
- [x] NFA/DFA/minimum DFA bilgilerini, NFA alt kümelerini, birleşen grupları, işaret tablosunu ve tamlık bilgisini mevcut algoritma/formatter fonksiyonlarıyla göster.
- [x] Minimum DFA simülasyonu, boş kelime, ileri/geri/baştan kontrolleri ve kabul/red geri bildirimini ekle. Regex veya kelime değişiminde önceki sonuçları temizle.
- [x] `--gui` girişini bağla. Konsol varsayılan giriş olarak çalışır. Kullanım komutlarını README'de belgele.
- [x] Gerçek Tk widget'larında dönüşüm, hatalı girdiden toparlanma, temizleme, örnek seçimi, simülasyon, adım kontrolleri ve kaydırma/yeniden boyutlandırmayı test et. Dört sekmenin gerçek pencere görüntülerini incele.
- Durum — T09 tamamlandı. `tests/test_gui.py` sekiz test içerir. Minimum DFA ekranındaki dar düşey alan görsel inceleme sonrasında yatay bölünmüş düzenle düzeltildi. Başlangıç boyutu 1220×900, en küçük pencere 1000×800. Çok sütunlu tablolar ve son satıra kaydırma gerçek Tk ile doğrulandı. İsteğe bağlı Canvas diyagramı bu sürüme alınmadı; otomatların bütün geçişleri kaydırılabilir tablolardan incelenir.
- Gereksinimler R04–R09, R11. PDF'den gelen konsol yeterliliği korunarak kullanıcının masaüstü seçeneği değerlendirilir.
- Bağımlılık — T07, T08 ve teslim öncesi yeterli test süresi.
- Tamamlanma kriteri — İfade ve kelime alanları, NFA/DFA/minimum DFA/simülasyon sekmeleri aynı algoritma katmanıyla çalışır. Sayılar, eşlemeler ve adımlar okunabilir şekilde görüntülenir. GUI için dış bağımlılık gerekmez.
- Test kriteri — `python main.py --gui` ile pencere açılır. PDF'nin üç örneği için aynı algoritma çıktıları ve 5/5/4 durum sayıları GUI üzerinden doğrulanır. Boş kelime, hatalı ifade, yeniden dönüştürme, kaydırma ve eski sonuçların temizlenmesi sınanır. Konsol GUI modülüne ihtiyaç duymadan çalışır. Gerçek grafik masaüstünde `python -B -m unittest discover -s tests -v` ile 96 test başarılıdır.

### Aşama 3 — Matematiksel denetim ve sözlü sınav hazırlığı

#### T10 — Algoritma testleri ve bütünleşik doğrulama

- [x] `PROJECT_SPEC.md` Bölüm 6'daki testleri standart `unittest` ve gerçek arayüz kontrolleriyle uygula. On minimum DFA referansını hem sayılar hem kabul/red örnekleriyle doğrula.
- [x] Seçilen 17 ifadede a, b, c alfabesinden uzunluğu 0–5 arasındaki 364 kelimenin tümünde NFA, DFA ve minimum DFA kararlarını karşılaştır.
- [x] DFA/minimum DFA için ürün durumlarıyla tam dil eşdeğerliği kontrolünü çalıştır. Sınırlı uzunluğun yeterli olmadığını 6 ve 7 harfli tek kelimeleri tanıyan iki DFA örneğiyle göster.
- [x] Tüm testleri çalıştır ve gerçek sayıları, kapsamı, sınırları ve kalan işleri `TEST_REPORT.md` içinde kaydet.
- Durum — 20.12.2026 saat 00.17.40 (UTC+03.00) başlatılan çalıştırmada 109/109 test başarılı, başarısız/hatalı/atlanan test 0. Yeni `test_acceptance.py` 13 test içerir. 17 × 364 = 6188 üç otomat karşılaştırması başarıyla tamamlandı. Yeni algoritma hatası saptanmadı, beklenen referanslar değiştirilmedi. Grup üyelerinin testleri ve algoritmaları açıklama çalışması T02/T12 kapsamında sürer.
- Gereksinimler R01–R11, R16, R22, R23, R25, R26.
- Bağımlılık — T03–T08, GUI teslim edilecekse T09. Modül testleri ilgili algoritma tamamlandığında başlatılabilir.
- Tamamlanma kriteri — Bütün zorunlu dönüşümler, tamlık, minimallik, kabul davranışı, hata girdileri ve kullanıcı giriş noktaları doğrulanmıştır. Yürütülen testler ve sonuçları bilinir.
- Test kriteri — `python -B -m unittest discover -s tests -v` komutu `kod/` içinde başarılı sonuçlanır. On referansın durum sayıları ve kabul/red örnekleri doğrulanır. Uzunluğu 0–5 arasındaki 364 kelimede üç otomatın kabul sonuçları uyumludur. Ürün grafiği eşdeğerliği, erişilebilirlik, tamlık ve ayırt edilebilirlik denetlenir. Kaynak ve testlerde yasaklı araç kullanılmaz. Rapor yalnızca gerçekleşen çalıştırmayı kaydeder. Grup her başarısız testin nedenini açıklayabilmelidir.

#### T11 — Gruba özel ifadenin programla karşılaştırılması

- [ ] T02'de tamamlanan el ile çözümü ve fotoğrafları, programın üç otomatı ve kelime sonuçlarıyla karşılaştır.
- Gereksinimler R13, R14, R20, R23, R24, R26.
- Bağımlılık — T01, T02, T08, T10.
- Tamamlanma kriteri — Gruba atanan ifadenin elle bulunan ve programdaki NFA/DFA/minimum DFA bilgileri karşılaştırılmış, varsa etiket ve Thompson varyantı farkları açıklanmış, gerçek el yazısı fotoğrafları ve sonuçlar rapora hazırdır.
- Test kriteri — Başlangıç/kabul durumları, geçişler, NFA alt kümeleri, eşdeğerlik sınıfları ve minimum durum sayısı karşılaştırılır. Elle belirlenen kelimelerin simülasyon izi ve kararı doğrulanır. Bulunan matematiksel uyuşmazlıklar çözülür. El ile çözümün program çıktısı alınmadan önce yapıldığı grupça doğrulanır.

#### T12 — Üç üye için canlı prova ve bireysel soru çalışması

- [ ] Sunum biçimini prova et. Önce kendi ifade, ardından diğer bir üyenin önceden görülmemiş düzenli ifadesi ve iki kelime ile programı canlı çalıştır. Her üyeyle bireysel soru-cevap yap.
- Gereksinimler R19–R23, R26.
- Bağımlılık — T08, T10, T11. Teslim öncesi prova gerçekleştirilir, teslimden sonraki tekrarlar yalnızca yüklenen sürümle yapılır.
- Tamamlanma kriteri — Her üye dört dönüşüm/simülasyon adımının tamamını açıklamış ve bir örnek üzerinde el hesabını savunmuştur. Slaytsız canlı prova başarıyla tamamlanır.
- Test kriteri — Bir üye rastgele seçilerek aşağıdaki sorulara kendi açıklamasıyla yanıt verir. Her üye için süreç tekrarlanır. Yeni ifadenin doğru minimum durum sayısı ve iki kelime sonucu bağımsız hesapla denetlenir. Sunum bilgisayarında program önceden çalıştırılır.

Örnek sözlü sorular:

- `a|bc`, `ab*`, `(ab)*` hangi dilleri ifade eder? Postfix dizisi hangi sırayla oluşur?
- Thompson yapısında `+`, `?` ve `*` için hangi ε geçişleri vardır? `X+` hangi durumda ε kabul edebilir?
- ε-kapanış neden hem başlangıç hem sembol geçişi sonrasında alınır? ε döngüsünde neden sonlanır?
- DFA'nın durumu neden bir NFA durum kümesidir? ∅ alt kümesi neyi temsil eder? DFA nasıl tam kalır?
- Tablo doldurmada ilk hangi çiftler işaretlenir? İşaretler neden yayılır? Birleşen durumların dili neden koruduğu nasıl gösterilir?
- Tuzak durum toplam sayıya neden dahildir? Ne zaman tuzak gerekmez? Erişilemeyen durumlar neden çıkarılır?
- Boş kelimenin simülasyonu nasıl yapılır? Kabul durumuna ulaştıktan sonra başka semboller varsa sonuç nasıl belirlenir?
- Programda hangi modül hangi adımı uygular, hangi veri yapısını ve hangi değişmezi kullanır?

### Aşama 4 — Teslim ve sunum

#### T13 — Rapor ve README hazırlanması

- [ ] Sağlanan rapor şablonunu kullanarak raporu doldur. İş bölümünü, algoritmaların grup tarafından anlaşılabilir açıklamalarını, gerçek el yazısı fotoğraflarını, karşılaştırmaları ve Yapay Zekâ Kullanım Beyanı'nı ekle. `README.txt` içinde Python sürümü, kurulum ve mevcut çalıştırma komutlarını açıkla.
- Gereksinimler R14–R16, R22–R26.
- Bağımlılık — T01, T02, T08, T10, T11 (GUI teslim edilecekse T09). Şablon hazırlığı daha erken başlatılabilir.
- Tamamlanma kriteri — Şablonun başlıkları ve biçimi korunarak `Rapor.pdf` kaydedilmiş, bütün alanlar gerçeğe uygun doldurulmuş, çalışır kaynak kod ve kısa README hazırdır. Bu planlama desteği ve sonraki yapay zekâ kullanım kayıtları beyana yansıtılır.
- Test kriteri — Rapor şablonla sayfa/bölüm düzeni, yazı tipi ve başlıklar açısından karşılaştırılır. PDF açılır, el yazısı fotoğrafları okunur. Üç üye iş bölümü ile kullanım beyanını kontrol eder. README yönergeleri teslim kodunun temiz bir kopyasında uygulanır ve sonuçlar doğrulanır.

#### T14 — Teslim sürümünü sabitleme, arşiv ve LMS yüklemeleri

- [ ] Doğrulanmış kodu ve raporu teslim için sabitle. Üç öğrencinin kendi numarası/adıyla adlandıracağı aynı içerikli ZIP dosyalarını hazırla, her öğrenci kendi arşivini LMS'deki proje başlığına yüklesin.
- Gereksinimler R16–R18, R21, R25, R26.
- Bağımlılık — T10–T13 ve teslim edilecekse T09.
- Tamamlanma kriteri — Her ZIP `ogrencino_adsoyad.zip` biçimindedir ve doğrudan kökünde `Rapor.pdf`, `README.txt`, `kod/` bulunur. Dosya adında Türkçe karakter ve boşluk yoktur. Üç LMS yüklemesi 21.12.2026 saat 23.59 öncesinde gerçekleştirilir. Teslim sürümü sunum için korunur.
- Test kriteri — Üç arşiv açılır, içerikler birebir karşılaştırılır ve çalıştırma son kez ZIP'ten çıkarılan kopyadan doğrulanır. Her üye LMS'de kendi teslim kaydını ve zamanını kontrol eder. Teslim edilen kaynak dosyaların bütünlüğü sunum sürümüyle karşılaştırma için kaydedilir (ör. dosya karma değerleri veya arşivle birebir karşılaştırma). Teslimden sonra kod değiştirilmez.

#### T15 — 23 Aralık canlı sunumu

- [ ] Ders başında bütün üyeler hazır olsun. Sunulacak bilgisayarda teslim edilmiş kodu sıra gelmeden çalıştır. Gruba özel ifadeyi, öğretim elemanının yeni ifadesini ve iki kelimeyi çalıştır, soruları yanıtla.
- Gereksinimler R19–R21, R23, R26.
- Bağımlılık — T12, T14.
- Tamamlanma kriteri — Slaytsız canlı sunum ve soru-cevap 23.12.2026 ders saatinde yapılır. Her grup üyesi katılır ve aynı teslim sürümü kullanılır.
- Test kriteri — Sunum başlamadan önce arşivden çıkarılan/korunan kodun LMS'ye yüklenmiş sürümle eşleştiği ve programın açıldığı doğrulanır. Canlı girdiler öğretim elemanının değerlendirmesine sunulur. Katılım koşulları kontrol edilir.

## Görev takibi ve öğrenme disiplini

- T03–T07 görevlerinde sıralama her algoritmanın önceki aşamanın sonuçlarını kullanmasına göre düzenlenmiştir. T02, T13'ün şablon hazırlığı ve her modülün testleri uygun zamanda paralel ilerleyebilir. Grup üyelerine iş bölümü yapılabilir, her üye bütün algoritmaları öğrenir.
- Görevler yalnızca kriterleri karşılandığında işaretlenir. Doğrulamayı geçemeyen görev yeniden çalışılır ve hatanın kaynağı anlaşılır. PDF'de verilmemiş kararlar açıklığa kavuştuğunda `PROJECT_SPEC.md` ile test beklentileri birlikte güncellenir.
- Öğrenciler, kullandıkları yapay zekâ aracını/tarihini, kullanım amacını, alınan yardımı ve kendi doğrulamalarını çalışma boyunca not eder. Raporun zorunlu beyan bölümü bu gerçek bilgilerle hazırlanır.
- Mevcut kullanım kaydı — Planlama, modül iskeleti, veri modeli, tablo biçimlendirme ve temel testler yapay zekâ desteğiyle hazırlanmıştır. Ayrıştırıcı, Thompson, alt küme yapısı, tablo doldurma, kelime simülasyonu ve konsol için kavram anlatımı, sözde kod, fonksiyon sözleşmesi, uygulama kodu, test beklentileri, test amaçlı NFA/DFA kabul karşılaştırması ve ürün grafiği denetimi, kod inceleme, uçtan uca test çalıştırma, Automata Studio Tkinter/ttk arayüzü, gerçek widget testleri, pencere görüntülerinin incelenmesi, referans/0–5 kelime kapsamı, TEST_REPORT.md ve README hazırlama desteği de alınmıştır. Grup üyelerinin modelleri ve birlikte geliştirilen algoritmaları kendi açıklamalarıyla incelemesi, elle hesaplarla doğrulaması ve bu desteği eksiksiz beyan etmesi gerekir.
- Canlı minimum DFA testi ve iki kelime 40 puan, rastgele seçilen üyeye yöneltilecek bireysel soru 30 puan, el ile çözüm 20 puan, rapor ve teslim 10 puandır. Programın matematiksel doğruluğu, bireysel anlayış ve zamanında teslim önceliklidir.
