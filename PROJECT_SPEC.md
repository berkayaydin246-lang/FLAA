# BIL 305 — Düzenli İfadeden Minimum DFA'ya Dönüşüm ve Simülasyon Aracı

## 1. Kaynak ve kapsam

Sakarya Uygulamalı Bilimler Üniversitesi, Biçimsel Diller ve Otomatlar (BIL 305) proje ödevi. Kaynak [bicimsel_diller_ve_otomata_proje_1.pdf](bicimsel_diller_ve_otomata_proje_1.pdf) dosyasının dört sayfasıdır. Sayfa 1 kapak, sayfa 2 teknik gereksinimler, sayfa 3 grup ve teslim koşulları, sayfa 4 değerlendirme, yapay zekâ hükümleri ve tarihlerdir.

Bu belge planlama aşamasında hazırlanmış ve başlangıç iskeletinin modül adları ile veri sözleşmesine göre güncellenmiştir. Aşağıdaki R01–R26 maddeleri PDF'deki hükümleri izler. Sonraki bölümlerde kullanıcı isteğine dayanan mimari, algoritma ve test tercihleri yer alır. Bunlar PDF'deki hükümleri değiştirmez.

## 2. PDF gereksinimleri ve kabul kriterleri

### Teknik gereksinimler (sayfa 2)

| Kimlik | PDF gereksinimi | Doğrulanabilir kabul kriteri |
| --- | --- | --- |
| R01 | Alfabe a, b, c harflerinden oluşur. | NFA, DFA ve minimum DFA'nın alfabesi her girdi için `{a,b,c}` olur. Başka harfler düzenli ifade sembolü olarak işlenmez. DFA tablolarında a, b ve c sütunları bulunur. |
| R02 | Birleşim, art arda yazma, Kleene yıldızı, artı, soru işareti ve parantez desteklenir. | Bu işlemlerin ayrı ayrı ve birlikte kullanıldığı geçerli örnekler dönüştürülür. Her bir işlem için kabul ve red üreten elle belirlenmiş kelimeler doğru sonuçlanır. |
| R03 | Öncelik sırası yüksekten düşüğe aynı düzeyde `*`, `+` ve `?`, sonra art arda yazma, en son birleşimdir. | `a\|bc`, `ab*` ve `(a\|b)c` için Bölüm 6'daki beklenen kelimeler doğru sonuçlanır. Parantezler, varsayılan önceliği değiştirebilir. |
| R04 | Boş bırakılan kelime ε olarak değerlendirilir. | `a*` için boş girdi `KABUL`, `a+` için `RED` olur. Her iki durumda iz yalnızca başlangıç durumundan oluşur. |
| R05 | Düzenli ifade Thompson yapısıyla ε-geçişli NFA'ya dönüştürülür. Durum sayısı ve geçiş tablosu gösterilir. | Her operatörün Thompson parçası incelenir. Başlangıç ve kabul durumları, a, b, c ve ε geçişlerinin tümü okunabilir bir tabloda yer alır. Gösterilen sayı gerçek durum kümesinin büyüklüğüne eşittir. |
| R06 | NFA, alt küme yapısıyla DFA'ya dönüştürülür. Her DFA durumunun hangi NFA durum kümesine karşılık geldiği tablo halinde gösterilir. | Başlangıç DFA kümesi NFA başlangıcının ε-kapanışına eşittir. Her erişilebilir DFA durumu için NFA durum kümesi gösterilir. Her sembolün hedef kümesi `ε-kapanış(move(S, sembol))` hesabıyla ve kabul durumu NFA kabul kümesiyle kesişimle doğrulanır. |
| R07 | DFA, Hopcroft veya tablo doldurma yöntemiyle minimize edilir. Minimum DFA geçiş tablosu ve durum sayısı gösterilir. | Seçilen tablo doldurma yönteminin bir örnekte işaretlemeleri elle izlenir. Minimum DFA tablosu ve durum kümesinin büyüklüğü görüntülenir. Erişilebilir eşdeğer durumlar birleşmiş olur, kalan her farklı durum çifti ayırt edilebilir olur ve dil korunur. |
| R08 | Minimum DFA tam olmalı, gerekirse tuzak durum eklenmeli ve durum sayısına dahil edilmelidir. | Her minimum DFA durumu a, b ve c için tam birer tanımlı hedefe sahiptir. `a` ifadesi 3 durumlu tam minimum DFA üretir. Tuzak durumun her sembolde kendisine döndüğü ve sayıma dahil olduğu doğrulanır. Tüm alfabeyi kabul eden `(a\|b\|c)*` yalnızca 1 durum üretir. |
| R09 | Kullanıcı kelimesi minimum DFA üzerinde adım adım simüle edilir. Durumlar sırayla gösterilir ve sonuç KABUL veya RED olarak verilir. | Geçerli her kelime için başlangıç durumu ve okunan her sembolden sonraki durum gösterilir. İz uzunluğu kelime uzunluğu + 1'dir. Her adım minimum DFA tablosundaki geçişle tutarlıdır, son durum kabul durumuyse `KABUL`, aksi hâlde `RED` gösterilir. |
| R10 | Hazır regex veya otomat kütüphaneleri (Python `re`, `automata-lib`, JFLAP vb.) yasaktır. Tüm dönüşümler grubun kendi koduyla yapılmalıdır. | Kaynak kod ve bağımlılıklar elle gözden geçirilir. Ayrıştırma, Thompson, alt küme, minimizasyon ve simülasyon algoritmaları grup tarafından uygulanır ve açıklanabilir. Yasaklı araçlar kullanılmaz. |
| R11 | Görsel arayüz zorunlu değildir, okunaklı konsol tabloları yeterlidir. Graphviz gibi çizim araçları isteğe bağlıdır. Dil serbesttir, Python önerilir. | Python konsol uygulaması bir düzenli ifade ve kelime alarak R05–R09 çıktılarını okunaklı biçimde verir. PDF'de çizim veya GUI zorunluluğu bulunmadığı kayıt altına alınır. |

### Grup, özgül düzenli ifade ve teslim (sayfa 3–4)

| Kimlik | PDF gereksinimi | Doğrulanabilir kabul kriteri |
| --- | --- | --- |
| R12 | Grup üç kişiden oluşur. Her öğrenci grup tablosunda kendi grubuna ait boş satıra eksiksiz bilgi girer, başka öğrencilerin bilgilerine dokunmaz. Kayıt sonu 12.12.2026, 23.59'dur. Grup üye sayısı değişikliği talep edilmemelidir. | Kayıt tablosunda üç üyeli grubun bilgileri kontrol edilir. Her üye kendi kaydını ve zamanında kaydedildiğini doğrular. Diğer kayıtlar değiştirilmez. |
| R13 | Grup kayıtları tamamlanınca ilan edilen gruba özel ifade, önce elle NFA, DFA ve minimum DFA'ya dönüştürülür, sonra program çıktısıyla karşılaştırılır. | Tablodaki atanmış ifade doğrulanır. Grup önce kendi el yazısıyla üç dönüşümü tamamlar, ardından programda aynı ifadeyi çalıştırıp durum kümelerini, geçişleri, kabul durumlarını ve minimum durum sayısını karşılaştırır. Farklı etiketler için eşleme yapılır, matematiksel farklar açıklanır. |
| R14 | El ile çözüm fotoğrafları rapora eklenir. El ile çözüm grup üyelerinin kendi el yazısı olmalıdır. Yapay zekâ veya program çizimleri kabul edilmez (sayfa 3–4). | Raporun el ile çözüm bölümünde gerçek kâğıt çalışmalarının okunabilir fotoğrafları bulunur. Üç dönüşüm de görülebilir, üretim biçimi grup üyelerince doğrulanır. |
| R15 | Rapor paylaşılan şablonla hazırlanır, biçimi (yazı tipi, başlıklar, bölüm sırası) değiştirilmez ve PDF olarak kaydedilir. Şablona uymayan rapor değerlendirilmez. | Şablon ve son `Rapor.pdf` karşılaştırılır. Yazı tipi, tüm başlıklar ve bölüm sırası korunur. Rapor açılır ve mevcut tüm alanları doldurulmuştur. |
| R16 | Açıklama satırları içeren çalışır kaynak kod ile kurulum ve çalıştırmayı anlatan kısa `README.txt` teslim edilir. | Temiz bir klasörde teslimdeki README yönergeleri uygulanır. Program çalışır, kaynak dosyalarda algoritmaları açıklayan yorumlar bulunur. |
| R17 | Dosyalar `ogrencino_adsoyad.zip` biçiminde arşivlenir. Dosya adında Türkçe karakter ve boşluk bulunmaz. ZIP yapısı `Rapor.pdf`, `README.txt`, `kod/` şeklindedir. | Her üyenin ZIP adı kendi bilgileriyle uyumludur ve adı belirtilen kurala uyar. Arşiv açıldığında gerekli üç öğe doğrudan kökte bulunur, `kod/` çalışır kaynak dosyaları içerir. |
| R18 | Her üye aynı içerikteki arşivi kendi öğrenci numarası ve adıyla LMS proje başlığına ayrı yükler. Yüklemeyen öğrenci puan alamaz. Son teslim 21.12.2026, 23.59'dur. Geç veya LMS dışında gönderilen teslimler kabul edilmez (sayfa 3–4). | Üç ZIP'in dosya içerikleri karşılaştırılır. Her üye LMS teslim kaydının tamamlandığını ve son tarihe uygun olduğunu doğrular. |

### Canlı sunum ve akademik kurallar (sayfa 3–4)

| Kimlik | PDF gereksinimi | Doğrulanabilir kabul kriteri |
| --- | --- | --- |
| R19 | Sunum 23.12.2026 Çarşamba, ders saatinde canlı çalışma ve soru-cevap şeklindedir. Slayt hazırlanmaz. Sıra ders başında belirlenir, tüm üyeler ders başında sınıfta hazır olmalı ve bilgisayarında program sırası gelmeden çalışır olmalıdır. | Sunuma hazırlık kontrolünde üç üye, çalışan bilgisayar ve teslim edilen program hazırdır. Canlı prova slayt kullanılmadan yapılır. Sunum günü ders başı katılımı ve hazırlık doğrulanır. |
| R20 | Önce gruba ait ifade, sonra anlık verilen yeni ifade ve iki kelime programda çalıştırılır. Ardından kod veya el ile çözüm hakkında grup üyelerine soru sorulur. | Provada sırasıyla gruba özel ve önceden bilinmeyen geçerli bir ifade çalıştırılır. İki kelime doğru sonuçlanır, minimum durum sayısı bağımsız hesapla doğrulanır. Grup üyeleri tüm aşamaları ve el hesabını açıklar. Asıl canlı test öğretim elemanının girdileriyle yapılır. |
| R21 | Yalnızca LMS'ye yüklenen sürüm sunulur. Teslimden sonra kod değişmez. Geçerli mazereti olmadan sunuma katılmayan öğrenci sunum ve soru puanlarını alamaz. | Sunumdaki kaynak dosyaları teslim arşivindeki dosyalarla birebir karşılaştırılır. Katılım ve varsa geçerli mazeret durumu dersin kurallarına göre doğrulanır. |
| R22 | Yapay zekâ konuyu öğrenme, kavramları anlama ve hata ayıklama amacıyla kullanılabilir. | Kullanım kayıtlarında araç, amaç ve alınan destek belgelenir. Kod ve dönüşümler grup tarafından uygulanır, öğrenci açıklaması ve testlerle denetlenir. |
| R23 | Her üye NFA, DFA, minimizasyon ve simülasyonu açıklayabilecek düzeyde olmalıdır. Açıklayamayan grup, çalışan programı olsa bile ilgili canlı test ve bireysel soru kriterlerinden puan alamaz. | Her üye, diğer üyelere danışmadan algoritmaları, kullandığı veri yapılarını, örnek dönüşümü ve hata durumlarını açıklar. Rastgele seçilmiş bir üye üzerinden deneme soru-cevabı yapılır. |
| R24 | Rapor sonundaki Yapay Zekâ Kullanım Beyanı eksiksiz doldurulur. Beyan edilmeyen kullanım tespit edilirse proje sıfırla değerlendirilir. | Şablondaki beyan bölümü kullanım kayıtlarıyla karşılaştırılır. Bu planlama dahil gerçekleşen bütün kullanımlar gerçeğe uygun şekilde belirtilir. |
| R25 | Gruplar arası kod benzerliği kontrol edilir. Benzer bulunan projeler sıfırla değerlendirilir. | Kendi grup çalışmalarından gelen kaynak kod ve açıklamalar gözden geçirilir. Başka grubun çözümü kopyalanmaz. Her üye kendi kodunu ve kararlarını açıklayabilir. Resmî benzerlik değerlendirmesi öğretim elemanına aittir. |
| R26 | Değerlendirme minimum DFA canlı testi 20, kelime simülasyonu canlı testi 20, bireysel soru 30, el ile çözüm 20, rapor ve teslim 10 puan olmak üzere toplam 100 puandır. | Prova ve teslim denetimi aşağıdaki değerlendirme tablosundaki beş kriteri kapsar. Canlı test ve bireysel sorunun resmî puanlaması öğretim elemanına aittir. |

### Değerlendirme ağırlıkları (sayfa 4)

| Kriter | Puan | Ölçülen başarı |
| --- | ---: | --- |
| Canlı test, minimum DFA | 20 | Öğretim elemanının verdiği ifadenin doğru minimum DFA durum sayısı. |
| Canlı test, kelime simülasyonu | 20 | Verilen iki kelimenin doğru sonuçlanması (her biri 10 puan). |
| Bireysel soru | 30 | Rastgele seçilen üyenin cevabı bu kriterde tüm grubun puanını belirler. |
| El ile çözüm | 20 | Grubun ifadesinin elle dönüşümünün doğruluğu ve programla tutarlılığı. |
| Rapor ve teslim | 10 | Şablona uygunluk, iş bölümü ve dosyaların kurallara uygun yüklenmesi. |
| Toplam | 100 | |

## 3. Belirsiz noktalar ve önerilen kararlar

PDF aşağıdaki durumların ayrıntılarını tanımlamaz. Öneriler geçici teknik kararlardır, öğretim elemanının açıklaması alınırsa güncellenir. Özel ifade ve rapor şablonu proje klasöründe bulunmadığından içerikleri henüz doğrulanabilmemiştir.

| Konu | Belirsizlik ve öneri |
| --- | --- |
| ε'nin düzenli ifade sözdizimi | PDF boş kelimeyi ε kabul eder, boş düzenli ifadeyi veya düzenli ifadede doğrudan `ε` karakterini tanımlamaz. Öneri olarak yalnızca boş kelimeyi kabul et, boş düzenli ifade ve doğrudan ε sembolü için açıklayıcı girdi hatası göster. NFA tablosunda ε geçişi gösterilir. |
| Hatalı ifade | Boş grup, eksik operand, eşleşmemiş parantez, alfabeden farklı sembol ve benzeri hataların biçimi tanımlanmamıştır. Öneri, hatanın konumunu ve nedenini göstererek yeni girişe olanak sağlamaktır. Dönüşüm geçerli ifade ile başlatılır. |
| Bitişik tekli operatörler | `a**`, `a+?` gibi zincirlerin davranışı belirtilmemiştir. Öneri, tekli işlemleri sol sıradan ardışık biçimsel işlem olarak yorumlamaktır (ör. `a+?` = `(a+)?`). Bu yaklaşım, normal regex motorlarına özgü tembel eşleme anlamı içermez. Bu karar öğretim elemanıyla netleştirilebilir. |
| Boşluk, büyük harf ve diğer metakarakterler | Boşlukların yok sayılması, harf dönüşümü, kaçış dizileri, nokta, köşeli parantez gibi ek sözdizimi tanımlanmamıştır. Öneri, belirtilen alfabe ve operatörlere kesin bağlı kalmaktır. Başındaki/sonundaki boşluk dahil geçersiz sembol açıklanır. |
| Alfabe dışı kelime | `d`, `A`, boşluk veya `ε` karakterinin girilmesinde yapılacak işlem belirtilmemiştir. Öneri, kelimeyi `RED` olarak sonuçlandırmak, ilk geçersiz karakteri ve konumunu açıklamak, geçerli önekin durumlarını göstermek ve tanımsız geçiş yapmamaktır. Boş metin ε kelimesidir. |
| Thompson varyantı ve etiketler | PDF kesin NFA durum sayısı formülünü, durum isimlerini veya `+` ile `?` için parçaların biçimini belirtmez. Bölüm 5'teki tutarlı Thompson parçaları önerilir. Elle çözüm ve program karşılaştırılırken kullanılan varyant ve etiket farkları belirtilir. |
| DFA tablosu ve tuzak | PDF alt küme eşlemesini ister, ara DFA için tuzak ekleme aşamasını belirtmez. Öneri, erişilebilir boş alt kümeyi alt küme yapısı sırasında ekleyerek DFA'yı o aşamada tam kurmaktır. Minimizasyon öncesi erişilebilirlik kontrol edilir. |
| Minimizasyon ayrıntıları | İki yöntem arasında seçim serbesttir. Tablo doldurma, elle uygulanabilirliği ve işaretleme gerekçelerinin sözlü anlatımı nedeniyle önerilir. Öğretim elemanından başka bir yönlendirme gelirse izin verilen yöntemler arasındaki seçim yeniden değerlendirilir. |
| Adım adım çıktı | Simülasyonda zamanlamalı animasyon ya da ayrı adım düğmesi tanımlanmamıştır. Öneri, başlangıç satırı ve her okunan sembol için sıralı durum satırlarıdır. |
| Girdi boyutu | Uzunluk veya en fazla durum sayısı belirtilmemiştir. Yapay bir sabit girdi sınırı konmaz. Alt küme yapısının üstel durum artışı bilinir, olağan ders girdileri ve iç içe parantezler test edilir. |
| Grup bilgileri ve ifade | PDF sayfa 3'teki grup kayıt tablosu bağlantısından öğrenilmelidir. Kayıt son tarihi 12.12.2026, 23.59 olarak belirtilmiştir ve planlama tarihi (19.12.2026) itibarıyla geçmiştir. Grubun kayıt durumu ve atanmış ifade doğrulanmalıdır. Kayıt yapıldığı varsayılmaz. |
| Rapor şablonu | Sayfa 3'teki bağlantıyla sağlanır. Dosya henüz klasörde yoktur. Rapor bölümleri ve biçimi şablon elde edildikten sonra kontrol edilir. |
| Yapay zekâ ile doğrudan kod üretimi | PDF öğrenme, kavram anlama ve hata ayıklamaya izin verir; doğrudan kod üretimi hakkında ayrıca açık bir izin tanımlamaz. Proje planı öğrencilerin kendi kodlarını yazması, yapay zekâ yardımlarını doğrulaması ve beyan etmesi üzerine kuruludur. |

## 4. Önerilen modüler mimari

### 4.1. Teknoloji ve dosya düzeni

Python 3.11 standart veri yapıları, `collections.deque`, gerekirse `dataclasses`, konsol girdi/çıktısı, Tkinter/ttk ve testler için `unittest` yeterlidir. Mevcut bilgisayarda Python 3.11.9 ile Tkinter ve ttk içe aktarma kontrolü başarılıdır (Tk 8.6). Pencerenin açılması ve teslim bilgisayarındaki kurulum daha sonra test edilecektir.

Başlangıç iskeleti ve ileride hazırlanacak teslim dosyalarının düzeni şöyledir.

```text
BDVO/
├── bicimsel_diller_ve_otomata_proje_1.pdf
├── AGENTS.md
├── PROJECT_SPEC.md
├── TASKS.md
├── kod/
│   ├── main.py
│   ├── models.py
│   ├── regex_parser.py
│   ├── thompson.py
│   ├── subset_construction.py
│   ├── minimizer.py
│   ├── simulator.py
│   ├── formatter.py
│   ├── gui.py
│   └── tests/
│       ├── test_models.py
│       ├── test_formatter.py
│       ├── test_regex_parser.py
│       ├── test_thompson.py
│       ├── test_subset_construction.py
│       ├── test_minimizer.py
│       ├── test_simulator.py
│       ├── test_console.py
│       ├── test_gui.py
│       └── test_acceptance.py
├── README.txt
└── Rapor.pdf
```

`kod/` altında bütün dönüşüm algoritmaları, kelime simülasyonu, konsol giriş noktası ve testleri hazırlanmıştır. `README.txt` mevcut kurulum, çalıştırma ve test komutlarını içerir. Rapor ve nihai teslim hazırlığı ileriki aşamalarda yapılacaktır. Teslim arşivindeki yapı R17'ye göre düzenlenir.

| Modül | Sorumluluk |
| --- | --- |
| `models.py` | Ortak alfabe, `NFA`, `DFA`, `MinimizationResult`, `SimulationResult` veri sınıfları, geçiş erişimi ve yapısal doğrulama. |
| `regex_parser.py` | `parse_regex(expression)` ile karakterleri denetleme, örtük konkatenasyonu açık iç sembole çevirme, işlem önceliği ve parantezlerle postfix dizisi oluşturma. Hatalı girdiyi konumuyla bildirme. |
| `thompson.py` | `build_nfa(postfix)` ile postfix diziden Thompson parçalarını birleştirerek ε-NFA kurma. |
| `subset_construction.py` | `to_dfa(nfa)` ile ε-kapanış, move ve alt küme algoritmasıyla tam, erişilebilir DFA ve NFA kümesi eşlemesi üretme. |
| `minimizer.py` | `minimize_dfa(dfa)` ile minimum DFA ve eşdeğerlik sınıflarını döndürme. `minimize_dfa_with_table(dfa)` ile ayrıntılı sonuç, çift işaretleri ve erişilemeyen durumları da üretme. |
| `simulator.py` | `simulate_word(dfa, word)` ile minimum DFA üzerinde kelimeyi yürütme, durum izini ve kabul/red kararını üretme. |
| `formatter.py` | `nfa_table` ve `dfa_table` ile geçiş satırları, `dfa_subsets_table` ile NFA durum kümesi, `distinguishability_table` ve `minimization_groups_table` ile çift işaretleri ve eski DFA grupları, `simulation_steps_table` ile simülasyon adımlarını üretme. `format_table` ile konsol metnini hazırlama. GUI aynı satırları tablo bileşeninde kullanabilir. |
| `gui.py` | `run_gui()` ile aynı algoritma çıktılarının Tkinter/ttk giriş alanları ve tablolarında gösterilmesi. |
| `main.py` | Konsol giriş noktası, dönüşüm fonksiyonlarını sırayla çağırma, isteğe bağlı `--gui` seçeneği. |
| `tests/` | Temel veri modeli, biçimlendirme ve ileride algoritma çıktılarını standart `unittest` ile doğrulama. |

Küçük proje için konsol ve giriş noktası `main.py` içinde tutulur. Her iki arayüz doğrudan algoritma fonksiyonlarını çağırabileceğinden ayrı `cli.py` ve `pipeline.py` modülleri şu aşamada gerekli görülmemiştir. Ayrıştırıcı, Thompson, alt küme yapısı, tablo doldurma minimizasyonu, kelime simülasyonu ve konsol arayüzü tamamlanmıştır. Automata Studio adıyla Türkçe Tkinter/ttk arayüzü de tamamlanmıştır. Başlatma için `python kod/main.py --gui` kullanılır.

Bağımlılık yönü şöyledir.

```text
main → gui (ileride isteğe bağlı başlatma)
main / gui → regex_parser, thompson, subset_construction,
             minimizer, simulator, formatter
regex_parser → postfix
thompson → ε-NFA
subset_construction → DFA ve NFA kümesi eşlemesi
minimizer → minimum DFA ve eşdeğerlik sınıfları
simulator → durum izi ve kabul/red
thompson → regex_parser (CONCATENATION sabiti)
regex_parser / thompson / subset_construction / minimizer / simulator / formatter → models
models → Python standart kütüphanesi
```

Algoritma katmanının fonksiyonları veri alır ve veri döndürür. Konsoldan okuma, pencere açma, ekrana yazma ve sunum biçimi arayüz katmanına aittir. Algoritma testleri Tkinter başlatmadan çalışabilmelidir. Bir ifadenin üç otomatı oluşturulduktan sonra yeniden dönüşüm yapmadan aynı minimum DFA üzerinde birden fazla kelime denenebilir. Yeni ifade için önceki sonuçlar yenilenir.

### 4.2. Ortak veri sözleşmesi

| Veri | Önerilen temsil ve değişmezler |
| --- | --- |
| Alfabe | `ALPHABET = ("a", "b", "c")` olarak tanımlanan sıralı üçlü. `EPSILON = None` alfabenin dışındadır ve ekranda `ε` olarak gösterilir. |
| Durum | Negatif olmayan benzersiz tam sayı kimliği. `formatter.py` NFA için `q0`, DFA için `D0`, minimum DFA için `M0` gibi tutarlı etiketler gösterir. |
| NFA | `states: set[int]`, `start_state: int`, `accept_states: set[int]`, `alphabet: tuple[str, ...]`, `transitions: dict[tuple[int, str \| None], set[int]]`. `targets(state, symbol)` bir hedef kümesinin kopyasını, geçiş yoksa boş kümeyi döndürür. Thompson sonucunda tek giriş ve tek çıkış kabul durumu bulunacaktır. |
| DFA | `states: set[int]`, `start_state: int`, `accept_states: set[int]`, `alphabet: tuple[str, ...]`, `transitions: dict[tuple[int, str], int]`. `target(state, symbol)` tek hedefi döndürür. Model kurulurken geçişlerin a, b, c için eksiksiz olduğu denetlenir. Alt küme eşlemesinde NFA durumları `frozenset` ile saklanır. |
| Minimum DFA | DFA ile aynı geçiş yapısı. `MinimizationResult`, minimum DFA, her yeni duruma karşılık gelen eski DFA durumları kümesi (`groups`), erişilebilir sırasız çiftlerin işaretlenme bilgisi (`pair_marks`) ve çıkarılan erişilemeyen durumları (`unreachable_states`) saklar. |
| Dönüşüm çıktısı | NFA, DFA, minimum DFA, NFA alt küme eşlemesi ve DFA eşdeğerlik sınıfları. Durum sayıları ilgili durum kümelerinden hesaplanır. |
| Simülasyon sonucu | `SimulationResult` ile kelime, başlangıcın dahil olduğu durum izi (`state_trace`), `accepted` bilgisi ve varsa ilk geçersiz karakterin sıfır tabanlı konumu (`invalid_index`). `start_state`, `read_symbols` ve `final_state` özellikleri, başlangıç durumunu, geçişi tamamlanan sembolleri ve ulaşılan son durumu mevcut verilerden hesaplar. |

Her iki model, başlangıç ve kabul durumlarının geçerliliği ile geçişlerin tanımlı durumlara bağlanmasını oluşturulurken denetler. NFA'da boş hedef kümesi geçerlidir. Algoritmalar yerel durum ve geçiş koleksiyonlarını tamamlayıp modeli oluşturacak, elde edilen modeli sonraki aşamalara okuyarak aktaracaktır. Durum sayısı `state_count` özelliği ile durum kümesinden hesaplanır.

Sıralı keşif ve a, b, c sütun sırası tutarlı olmalıdır. NFA durum kümeleri ve tablo satırları artan sayısal kimlik sırasıyla gösterilir, NFA'da ε sütunu sona eklenir. `→` başlangıç ve `*` kabul durumunu, `∅` boş hedef kümesini gösterir. Minimum DFA sınıfları başlangıçtan a, b, c erişim sırasına göre adlandırılacaktır. Durum kimliği üretimi her dönüşümde sıfırdan başlayacaktır. Aynı modelin çıktı sırası mevcut biçimlendirme testleriyle doğrulanır. Aynı düzenli ifadenin her çalıştırmada aynı kimlikleri üretmesi, algoritmalar tamamlandığında ayrıca test edilecektir.

### 4.3. Konsol ve masaüstü kullanımı

- Konsol, proje veya teslim klasöründen `python kod/main.py` ya da `kod` klasöründen `python main.py` ile başlatılır. İlk olarak ham düzenli ifade ve postfix dizisi, NFA tablosu ve sayısı, DFA tablosu ve sayısı, NFA alt küme eşlemesi, minimum DFA tablosu ve sayısı, birleşen durum sınıfları ve ayırt edilebilirlik tablosu gösterilir. Geçiş tabloları `format_table` ile hizalanır, `→` başlangıç ve `*` kabul durumlarını gösterir. Erişilebilir boş küme varsa DFA ve minimum DFA'daki tuzak durum etiketleri yazdırılır.
- Menüde `1` kelime denemeyi, `2` yeni düzenli ifade girmeyi, `0` çıkışı sağlar. Regex girişinde `:q` ile çıkılabilir. Kelime alanında doğrudan Enter boş kelimedir. Her geçerli ifade için `parse_regex`, `build_nfa`, `to_dfa`, `minimize_dfa_with_table` bir kez çağrılır. Aynı minimum DFA yeni regex istenene kadar `simulate_word` ile tekrar kullanılır. Simülasyon bölümünde girilen kelime, başlangıç, okunan semboller, adım tablosu, durum izi, son durum ve KABUL/RED sonucu bulunur.
- Geçersiz regex, hata konumu ve nedeniyle birlikte bildirilip yeni ifade istenir. Geçersiz kelime için ilk alfabe dışı karakterin konumu, geçerli önekin izi ve `RED` sonucu gösterilir. Menü dışındaki seçimde seçenekler tekrar sunulur. Girdi sona erdiğinde ya da Ctrl+C kullanıldığında program düzgün kapanır. Kullanım ve test komutları `README.txt` içinde belgelenmiştir.
- Automata Studio masaüstü arayüzü `python kod/main.py --gui` ile açılır. Standart Tkinter/ttk bileşenleri, açık zemin, mavi vurgular ve tutarlı Segoe UI yazı tipleri kullanılır. Üst bölümde regex alanı, Dönüştür, Temizle, alfabe/operatör bilgisi ve hazır örnek seçimi bulunur. Dört ana sekme NFA, DFA, Minimum DFA ve Simülasyondur. `Table` bileşeni `ttk.Treeview` ile ortak formatter satırlarını gösterir, hücreleri metin uzunluğuna göre ölçer ve iki yönde kaydırır. Minimum DFA sekmesinde geçiş tablosu solda, sürüklenebilir bölücüler içindeki durum grupları ve ayırt edilebilirlik tablosu sağdadır. Başlangıç boyutu 1220×900 ve minimum boyut 1000×800 olarak seçildi.
- NFA sekmesinde postfix, başlangıç/kabul durumları, durum sayısı ve ε sütunu gösterilir. DFA sekmesinde NFA alt kümeleri, başlangıç/kabul ve tuzak bilgisi vardır. Minimum DFA sekmesinde önce/sonra sayıları, tamlık, başlangıç/kabul ve gerekli tuzak bilgisi gösterilir. Simülasyonda boş kelime düğmesi, adım tablosu, okunan semboller, son durum ve metinle birlikte yeşil KABUL/kırmızı RED geri bildirimi bulunur. İleri, Geri ve Baştan düğmeleri mevcut iz satırlarında gezinir. Sonuç her zaman kelimenin tamamına aittir.
- Regex alanı değiştiği anda bütün eski tablolar temizlenir ve simülasyon düğmeleri kapatılır. Başarılı dönüşümden sonra düğmeler tekrar açılır. Kelime değiştiğinde yalnız eski simülasyon temizlenir. Geçersiz regex neden/konumuyla alt durum satırında, geçersiz kelime ise simülasyon bölümünde açıklanır. GUI sınıfı yalnız mevcut fonksiyonları çağırır ve formatter çıktısını sunar.
- Tkinter/ttk, bu tablolara dayalı araç için yeterli standart bileşenler sağlar ve ek GUI kütüphanesine ihtiyaç bırakmaz. GUI önerilen bir geliştirme aşamasıdır. Konsol PDF'nin yeterli kabul ettiği, bağımsız olarak çalışabilen giriş noktasıdır. GUI'nin teslim sürümüne alınması, temel algoritmalar ve teslim hazırlığı tamamlanıp GUI doğrulaması yapıldıktan sonra değerlendirilir.
- İsteğe bağlı Canvas diyagramı bu sürüme alınmadı. Büyük ve iç içe geçişli otomatlarda da bütün geçişlere erişim, kaydırılabilir tablolar üzerinden sağlanır. Gerçek Tk widget testleri PDF örneklerini, eski sonuçların temizlenmesini, geçersiz girdileri, ε kabul/red durumlarını, adım gezinmesini ve küçük pencere/kaydırma kullanımını kapsar. Dört sekmenin gerçek Windows pencere görüntüleri alınarak okunabilirlik incelendi. Toplam 96 test başarılıdır. Görüntü yakalama için kullanılan mevcut yerel araçlar uygulamanın bağımlılıkları arasına eklenmedi.

## 5. Algoritma tasarımı ve sözlü sınav içeriği

### 5.1. Ayrıştırma

#### Shunting Yard neden kullanılır?

Düzenli ifadeler kullanıcı tarafından operatörlerin operandların arasında veya sonrasında olduğu infix gösterimde girilir. Örneğin `a|bc` ifadesinde `b` ile `c` önce birleştirilirken birleşim en son yapılır. Shunting Yard algoritması, açık birleştirmeli infix ifadeyi operatörlerin operandlarından sonra geldiği postfix gösterime dönüştürür ve işlem önceliğini korur. Bunun için bir operatör yığını ve bir çıktı listesi kullanır. Yığın, henüz çıktıya yazılmaması gereken ikili operatörleri ve açık parantezleri geçici olarak saklar.

Postfix dizisi Thompson algoritmasının girdisi olacaktır. Thompson, harf gördüğünde bir parça oluşturabilir, operatör gördüğünde yığındaki gerekli parça veya parçaları alıp işleme sokabilir. Parantezlerin ve işlem önceliğinin yeniden çözülmesine gerek kalmaz. Her token en fazla sabit sayıda kez yığına girip çıktığı için ayrıştırmanın geçerli girdi üzerinde toplam zaman ve ek bellek maliyeti O(n)'dir. Önceki ham doğrulama ve birleştirme ekleme aşamaları da doğrusal çalışır.

#### Alfabe ve operatör sözleşmesi

| Token | Anlam | Operand sayısı | Öncelik |
| --- | --- | ---: | ---: |
| `a`, `b`, `c` | Harf (literal) | 0 | |
| `*` | Sıfır veya daha fazla tekrar (Kleene yıldızı) | 1 | 3 |
| `+` | Bir veya daha fazla tekrar | 1 | 3 |
| `?` | Sıfır veya bir tekrar | 1 | 3 |
| `·` | Örtük ardışık yazmanın açık iç sembolü | 2 | 2 |
| `\|` | Birleşim | 2 | 1 |
| `(`, `)` | Gruplama | | Yığın sınırı |

Ham girdide yalnızca `a`, `b`, `c`, `|`, `*`, `+`, `?`, `(`, `)` karakterleri geçerlidir. `ALPHABET` sabiti `models.py` içinde tanımlıdır ve ayrıştırma uygulaması bu ortak alfabeyi kullanmalıdır. `CONCATENATION` sabiti `regex_parser.py` içinde `·` olarak tanımlanmıştır, sadece iç token dizisinde kullanılır. Eşit öncelikli ikili işlemler soldan ilişkilendirilir. Bölüm 3'teki geçici karara göre bitişik postfix işlemler soldan sağa uygulanır (`a+?` → `(a+)?`, `a**` → `(a*)*`).

PDF boş kelimeyi ε olarak tanımlar. Boş düzenli ifadenin davranışını açıkça tanımlamadığı için bu projede boş regex `ValueError` ile reddedilir. Doğrudan `ε`, boşluk, büyük harf, kaçış karakteri, `-` ve iç `·` sembolü de ham regex için geçersizdir. Gelecekteki kelime simülasyonunda boş metin, başlangıç DFA durumunun kabul bilgisine göre değerlendirilecektir.

#### Fonksiyon sözleşmeleri

| Fonksiyon | Girdi | Çıktı / hata |
| --- | --- | --- |
| `validate_expression(expression: str)` | Ham kullanıcı ifadesi | Geçerliyse `None`; hatalıysa `ValueError` (neden ve bir tabanlı konum). |
| `insert_concatenation(expression: str)` | Önceden doğrulanmış ham ifade | `list[str]` biçiminde açık birleştirmeli token dizisi. |
| `to_postfix(tokens: list[str])` | Doğrulanmış ve açık birleştirmeli token dizisi | `list[str]` biçiminde postfix çıktı. |
| `parse_regex(expression: str)` | Ham kullanıcı ifadesi | Önce doğrulama, sonra iç birleştirme ekleme, sonra postfix dönüşümü. `list[str]` döndürür, hatalı girdide doğrulama hatasını iletir. |

Hata konumu orijinal kullanıcı metninin bir tabanlı karakter sırasıdır. Önerilen ve temel testlerin beklediği mesaj biçimi `Konum N: açıklama` şeklindedir. Örneğin `a·b` için konum 2'de geçersiz sembol, `a|` için konum 2'de eksik operand bildirilir. Boş girdide `Konum 1: Boş düzenli ifade` gibi bir açıklama üretilir. Eşleşmeyen kapanış parantezi kendi konumunda, eşleşmeden kalan açılış parantezi ise açıldığı konumda bildirilir. İç tokenler eklendikten sonra konumların değişmemesi için tüm ham ifade doğrulaması önce yapılır. Birlikte geliştirilen fonksiyonların mantığı ve testleri tüm grup üyelerince incelenmelidir.

#### 1. Ham ifadeyi doğrulama — sözde kod

`operand_bekleniyor` işareti, bir harf veya yeni grubun zorunlu olduğu konumu ifade eder. Bir literal, kapanan grup veya geçerli postfix operatöründen sonra başka bir literal veya açık parantez gelmesi örtük konkatenasyondur ve geçerlidir.

```text
DOĞRULA(ifade)
    Eğer ifade boşsa konum 1 için hata ver
    operand_bekleniyor ← doğru
    açılan_parantezler ← boş yığın (orijinal konumları saklar)

    Her karakter ve orijinal konumu için (soldan sağa, konum 1'den başlar)
        Eğer karakter izin verilen ham karakterlerden biri değilse
            geçersiz karakter hatası ver
        Eğer karakter a, b veya c ise
            operand_bekleniyor ← yanlış
        Eğer karakter '(' ise
            konumu açılan_parantezler yığınına ekle
            operand_bekleniyor ← doğru
        Eğer karakter ')' ise
            açılan_parantezler boşsa eşleşmeyen parantez hatası ver
            operand_bekleniyor ise boş grup veya eksik operand hatası ver
            açılan_parantezler yığınının tepesini çıkar
            operand_bekleniyor ← yanlış
        Eğer karakter '|' ise
            operand_bekleniyor ise eksik sol operand hatası ver
            operand_bekleniyor ← doğru
        Eğer karakter '*', '+' veya '?' ise
            operand_bekleniyor ise eksik operand hatası ver
            operand_bekleniyor ← yanlış

    açılan_parantezler boş değilse en üstteki konumda kapanmamış parantez hatası ver
    operand_bekleniyor ise son karakterin konumunda eksik sağ operand hatası ver
    Başarılı (None)
```

İzin verilen karakteri denetledikten sonra her karakter için yalnızca kendisine uygun dal çalışır. Bu adım `()`, `|a`, `a|`, `a||b`, `*a`, `a(b|)`, `((a)` gibi girdilerin geçersizliğini belirler.

#### 2. Örtük birleştirmeyi açık hale getirme — sözde kod

Bir önceki token bir operandı bitirebiliyor ve mevcut token bir operandı başlatabiliyorsa aralarına `·` eklenir.

| Operandı bitirebilen tokenler | Operandı başlatabilen tokenler |
| --- | --- |
| `a`, `b`, `c`, `)`, `*`, `+`, `?` | `a`, `b`, `c`, `(` |

```text
BİRLEŞTİRME_EKLE(doğrulanmış_ifade)
    tokenler ← boş liste
    önceki ← yok
    Her karakter için (soldan sağa)
        Eğer önceki operandı bitirebiliyorsa VE karakter operandı başlatabiliyorsa
            tokenler listesine '·' ekle
        tokenler listesine karakteri ekle
        önceki ← karakter
    tokenler listesini döndür
```

Örnek komşuluklar `ab` → `a·b`, `a(b)` → `a·(b)`, `(a)b` → `(a)·b`, `(a)(b)` → `(a)·(b)`, `a*b` → `a*·b`, `a?(b|c)` → `a?·(b|c)` şeklindedir. `a|b`, `a*`, `a+?`, açık parantez sonrası harf ve kapanış parantezi öncesi harf için araya birleştirme eklenmez.

#### 3. Açık ifadeyi postfix'e dönüştürme — sözde kod

Postfix tekli operatör, tamamlanmış operandın hemen ardından çıktıya gönderilebilir. İkili operatörler, işlem sırası kesinleşene kadar operatör yığınında bekler. Açılış parantezi, iç grup operatörlerinin dış grup operatörleriyle karşılaştırılmasını engelleyen sınırdır.

```text
POSTFIX(tokenler)
    çıktı ← boş liste
    operatörler ← boş yığın
    öncelik('·') ← 2
    öncelik('|') ← 1

    Her token için (soldan sağa)
        Eğer token bir harf ise
            çıktıya token ekle
        Eğer token '(' ise
            operatörler yığınına '(' ekle
        Eğer token ')' ise
            Yığın boş değilken VE tepe '(' değilken
                tepedeki operatörü yığından çıkar, çıktıya ekle
            Yığın boşsa eşleşmeyen parantez hatası ver
            '(' tokenini yığından çıkar
        Eğer token '*', '+' veya '?' ise
            çıktıya token ekle
        Eğer token '·' veya '|' ise
            Yığın boş değilken VE tepe bir ikili operatörken
                VE öncelik(tepe) ≥ öncelik(token) iken
                tepedeki operatörü yığından çıkar, çıktıya ekle
            tokeni operatörler yığınına ekle

    Yığın boş olana kadar üstteki operatörleri sırayla çıktıya ekle
        Parantez kalmışsa doğrulama hatasını bildir
    çıktıyı döndür
```

Eşit öncelikteki ikili operatörün önce çıkarılması soldan ilişkilendirmeyi sağlar. Örneğin `a·b·c` → `a b · c ·`. Tekli işlemlerin önceliği en yüksektir ve doğrudan çıktıya gönderilmesi, `ab*` → `a b * ·` şeklinde yalnızca `b` üzerinde tekrar uygulanmasını sağlar. `a|bc` örneğinde birleştirme birleşimden önce çıkarılır ve `a b c · |` elde edilir.

#### Adım adım örnek

`a(b|c)+a?` girdisi doğrulandıktan sonra `a·(b|c)+·a?` olur. Yığının sağdaki elemanı tepesidir.

| Okunan token | Operatör yığını | Postfix çıktı |
| --- | --- | --- |
| Başlangıç | boş | boş |
| `a` | boş | `a` |
| `·` | `·` | `a` |
| `(` | `· (` | `a` |
| `b` | `· (` | `a b` |
| `\|` | `· ( \|` | `a b` |
| `c` | `· ( \|` | `a b c` |
| `)` | `·` | `a b c \|` |
| `+` | `·` | `a b c \| +` |
| `·` | `·` | `a b c \| + ·` |
| `a` | `·` | `a b c \| + · a` |
| `?` | `·` | `a b c \| + · a ?` |
| Girdi sonu | boş | `a b c \| + · a ? ·` |

Diğer örnekler grup tarafından elle hesaplanmalı ve aşağıdaki bağımsız beklentilerle karşılaştırılmalıdır. Beklenen postfix dizileri birer token listesidir; tablodaki boşluklar yalnızca okunabilirlik içindir.

| Ham ifade | Açık birleştirmeli ifade | Beklenen postfix |
| --- | --- | --- |
| `a` | `a` | `a` |
| `ab` | `a·b` | `a b ·` |
| `a\|b` | `a\|b` | `a b \|` |
| `(a\|b)*abb` | `(a\|b)*·a·b·b` | `a b \| * a · b · b ·` |
| `a(b\|c)+a?` | `a·(b\|c)+·a?` | `a b c \| + · a ? ·` |
| `(ab\|c)*b` | `(a·b\|c)*·b` | `a b · c \| * b ·` |
| `((a\|b)c)*` | `((a\|b)·c)*` | `a b \| c · *` |

#### Hata ayıklama ve sözlü sınav

- Parantezler postfix çıktıdan tamamen çıkarılmalıdır. `(` görülünce önceki operatörleri boşaltmak veya `)` kapanırken `(` tokenini çıktıya eklemek yanlış sonuç üretir.
- Birleştirme yalnızca iki uygun komşu token arasında eklenmelidir. `a*` ve `a|b` gibi durumlarda ekleme hatalıdır. Grup veya postfix operatöründen sonra harf geldiğinde birleştirme unutulmamalıdır.
- İkili öncelik karşılaştırmasında `≥` kullanımı `a|b|c` ve `abc` örnekleri için soldan işlem sırasını korur. Yığın tepesinin parantez olup olmadığı, öncelik sorgusundan önce kontrol edilmelidir.
- Ham `·` karakteri doğrulama sırasında reddedilmelidir. Hata konumları açık birleştirmeli diziden hesaplanırsa orijinal metinle uyuşmayabilir. Boş regex, boş kelimeden farklı bir girdi durumudur.
- Postfix çıktı için elle veya testte bir operand sayacı kullanılabilir. Harfte sayaç 1 artar, tekli operatörde en az 1 operand bulunmalı ve sayaç aynı kalmalı, ikili operatörde en az 2 operand bulunmalı ve sayaç 1 azalmalıdır. Sonda sayaç 1 olmalıdır. Bu kontrol Thompson parça yığınına aktarılabilecek yapıyı doğrular.
- Yığınlar ve çıktı listeleri her çağrıda yerel olarak oluşturulmalıdır. Aynı ifade farklı bir ifadeden sonra tekrar işlendiğinde aynı postfix dizi üretilmelidir.

Örnek sözlü sorular ve beklenen açıklamalar:

1. Shunting Yard hangi sorunu çözer? Infix ifadeyi işlem önceliğini koruyan, yığınla işlenebilir postfix dizisine dönüştürür.
2. `ab*` ile `(ab)*` postfix çıktıları neden farklıdır? İlkinde `*` yalnızca `b` üzerinde, ikincisinde `ab` birleştirmesi üzerinde uygulanır.
3. `a(b|c)+a?` ifadesine kaç iç birleştirme eklenir? İki, biri `a` ve grup arasına, diğeri grubun `+` operatörü ve son `a` arasına.
4. `*`, `+` ve `?` neden operatör yığınında bekletilmez? Postfix biçimde geldiklerinden tamamlanmış operandlarının arkasına hemen eklenebilirler.
5. `a|bc` ifadesinde hangi operatör önce çıktıya yazılır? Birleştirme, çünkü birleşimden yüksek önceliklidir.
6. `a||b` neden geçersizdir? İlk birleşim sağ operand beklerken ikinci birleşim gelmiştir.
7. Eşit öncelikteki ikili operatörleri `≥` ile karşılaştırmanın etkisi nedir? Soldan ilişkilendirmeyi sağlar.
8. Boş kelimeyle boş regex arasındaki fark nedir? Boş kelime geçerli bir dil üyeliği sorgusudur. PDF boş regex sözdizimini tanımlamadığı için seçilen politika boş regex girdisini reddeder.
9. Zaman karmaşıklığı nedir? Her token bir kez okunur, yığına en fazla bir kez girer ve en fazla bir kez çıkar. Doğrulama ve birleştirme ekleme de doğrusal çalıştığı için toplam O(n)'dir.

`kod/tests/test_regex_parser.py` bu sözleşmeler, örnek çıktılar, öncelik, örtük birleştirme, parantezler, tekli operatörler, pozisyonlu hatalar ve tekrar çalıştırma için testler içerir. Ayrıştırıcı uygulaması tamamlandıktan sonra önceki 16 test dahil 28 test başarıyla çalışmıştır. Thompson aşaması bu doğrulamanın ardından başlatılmıştır.

### 5.2. Thompson ε-NFA yapısı

Postfix diziyi soldan sağa işle. Her harf veya alt ifade, giriş ve çıkış durumu olan ayrı bir NFA parçasıyla temsil edilir. Parçalar bir yığında tutulur. Durum kimlikleri her yeni parça için benzersiz üretilir.

| İşlem | Thompson parçası |
| --- | --- |
| Literal `a`, `b`, `c` | Yeni giriş ve çıkış durumunu ilgili sembolle bağla. |
| Konkatenasyon `XY` | Önce sağ, sonra sol parçayı yığından al. Solun çıkışından sağın girişine ε geçişi ekle. Sonuç girişi solun girişi, çıkışı sağın çıkışıdır. |
| Birleşim `X\|Y` | Yeni giriş ve çıkış ekle. Girişten iki parçanın girişine ε, her parçanın çıkışından yeni çıkışa ε geçişleri kur. |
| Kleene yıldızı `X*` | Yeni giriş ve çıkış ekle. Yeni girişten X'in girişine ve yeni çıkışa ε geçişi kur. X'in çıkışından X'in girişine ve yeni çıkışa ε geçişi kur. |
| Artı `X+` | Yeni giriş ve çıkış ekle. Girişten X'in girişine ε geçişi, X'in çıkışından X'in girişine ve yeni çıkışa ε geçişleri kur. X'in en az bir kez geçilmesi gerekir. X kendi başına ε kabul ediyorsa X+ da ε kabul edebilir. |
| Soru işareti `X?` | Yeni giriş ve çıkış ekle. Yeni girişten X'in girişine ve yeni çıkışa ε, X'in çıkışından yeni çıkışa ε geçişi kur. |

Yığında son kalan parçanın girişi NFA başlangıcı, çıkışı kabul durumudur. Tüm parçalardan gelen durumlar ve geçişler birleşik NFA'da korunur. Bu varyantta her literal iki durum, birleşim ve tekli işlem ikişer yeni durum ekler, konkatenasyon yeni durum eklemez. Örneğin `ab` dört durumlu NFA, `a*` dört durumlu NFA oluşturur. ε geçişi hiçbir giriş sembolünü tüketmez. Her üye bu bağlantıları çizerek kurabilmelidir.

#### Veri yapısı ve yığın yönetimi

`thompson.py` içinde `_Fragment` yalnızca `start_state` ve `end_state` kimliklerini tutar. Bir `build_nfa` çağrısına ait tüm durumlar ve geçişler yerel bir durum kümesinde ve geçiş sözlüğünde saklanır. Böylece parçalar birleştirildiğinde eski geçişlerin tekrar kopyalanmasına gerek kalmaz. `_new_fragment` iki yeni kimlik oluşturur. Durum kümesi sıfırdan başlayarak ardışık büyüdüğü ve durum silinmediği için yeni kimlikler `len(states)` ve `len(states)+1` olur. `_add_transition`, verilen `(kaynak, sembol)` anahtarındaki hedef kümesine yeni hedefi ekler. Epsilon için ortak `EPSILON = None` sabitini kullanır. Son NFA, `NFA` modeli oluşturulurken yapısal olarak doğrulanır.

```text
THOMPSON(postfix)
    durumlar ← boş küme
    geçişler ← boş sözlük
    parçalar ← boş yığın
    Her token için
        Harf ise LITERAL(token) ile parça oluştur, yığına koy
        İkili operatör ise
            En az iki parça yoksa hata ver
            sağ ← yığından çıkar
            sol ← yığından çıkar
            İlgili birleştirme veya birleşim fonksiyonunu çağır, sonucu yığına koy
        Tekli operatör ise
            Yığın boşsa hata ver
            X ← yığından çıkar
            İlgili yıldız, artı veya soru işareti fonksiyonunu çağır, sonucu yığına koy
        Tanımlanmamış token ise hata ver
    Yığında tam bir parça yoksa hata ver
    son ← yığından çıkar
    NFA(durumlar, başlangıç=son.giriş, kabul={son.çıkış}, geçişler) döndür
```

İkili işlemde önce sağ operand çıkarılır. Özellikle konkatenasyonun sırası bu şekilde korunur. Eski çıkış durumları ara parça durumları olarak grafikte kalır. Yalnızca son parçanın çıkışı kabul kümesine eklenir. Token başına sabit sayıda yeni durum ve geçiş oluşturulduğu için seçilen temsil ile Thompson yapısının ortalama zaman ve bellek maliyeti postfix token sayısına göre doğrusal O(n)'dir.

#### Altı Thompson yardımcı fonksiyonu — sözde kod

Aşağıdaki `KENAR(s, etiket, t)` işlemi, `geçişler[(s, etiket)]` hedef kümesine `t` ekler. `YENİ_PARÇA()` ise ortak durum kümesine iki yeni durum ekleyip giriş ve çıkış kimliklerini döndürür. Sözde kodda ε, iç `None` etiketini temsil eder. Her alt parça giriş/çıkış çiftidir ve kendi durumları ile kenarları ortak grafikte tutulur.

**1. Tek sembol — `_literal(symbol, states, transitions)`**

```text
P ← YENİ_PARÇA()
KENAR(P.giriş, sembol, P.çıkış)
P döndür
```

İki yeni durum oluşturulur. Girişten çıkışa okunan harfle geçilir. Literal parçanın tek kenarı sembol geçişidir.

**2. Birleştirme — `_concatenate(left, right, transitions)`**

```text
KENAR(X.çıkış, ε, Y.giriş)
PARÇA(X.giriş, Y.çıkış) döndür
```

Yeni durum eklenmez. İlk parçanın çıkışı ikinci parçanın girişine bağlanır. Sonuç, X'in girişinden başlayıp Y'nin çıkışında kabul eder.

**3. Birleşim — `_union(left, right, states, transitions)`**

```text
P ← YENİ_PARÇA()
KENAR(P.giriş, ε, X.giriş)
KENAR(P.giriş, ε, Y.giriş)
KENAR(X.çıkış, ε, P.çıkış)
KENAR(Y.çıkış, ε, P.çıkış)
P döndür
```

Yeni başlangıçtan iki alternatifin ikisine de ε geçişi bulunur. Her iki alternatifin çıkışı ortak yeni çıkışa bağlanır.

**4. Kleene yıldızı — `_star(part, states, transitions)`**

```text
P ← YENİ_PARÇA()
KENAR(P.giriş, ε, X.giriş)
KENAR(P.giriş, ε, P.çıkış)
KENAR(X.çıkış, ε, X.giriş)
KENAR(X.çıkış, ε, P.çıkış)
P döndür
```

Yeni girişten doğrudan yeni çıkışa geçiş sıfır tekrarı sağlar. X'in çıkışından girişine dönen kenar tekrar, yeni çıkışa giden kenar bitirme olanağı verir.

**5. Artı operatörü — `_plus(part, states, transitions)`**

```text
P ← YENİ_PARÇA()
KENAR(P.giriş, ε, X.giriş)
KENAR(X.çıkış, ε, X.giriş)
KENAR(X.çıkış, ε, P.çıkış)
P döndür
```

X üzerinden en az bir geçiş yapılır. X kendi başına ε kabul edebiliyorsa `X+` da ε kabul edebilir. Bu nedenle `a+` boş kelimeyi reddederken `(a*)+` boş kelimeyi kabul eder.

**6. Soru işareti — `_optional(part, states, transitions)`**

```text
P ← YENİ_PARÇA()
KENAR(P.giriş, ε, X.giriş)
KENAR(P.giriş, ε, P.çıkış)
KENAR(X.çıkış, ε, P.çıkış)
P döndür
```

X'i atlama veya bir kez geçme seçenekleri oluşturulur. Bu parça sıfır ya da bir kez çalışır.

#### Örnek yığın ve NFA tablosu

`a|b` ifadesinin postfix dizisi `a b |` olur.

| Token | İşlem | Yığın (sol alt, sağ üst) |
| --- | --- | --- |
| `a` | q0'dan q1'e `a` geçişi | (q0, q1) |
| `b` | q2'den q3'e `b` geçişi | (q0, q1), (q2, q3) |
| `\|` | q4 ve q5 ekle, dört ε kenarını kur | (q4, q5) |

Sonuç 6 durumlu bir NFA'dır. Başlangıç q4, kabul kümesi `{q5}` olur. `formatter.nfa_table` a, b, c, ε sütunlarını ve tüm durumları sıralı olarak döndürür.

| Durum | a | b | c | ε |
| --- | --- | --- | --- | --- |
| q0 | {q1} | ∅ | ∅ | ∅ |
| q1 | ∅ | ∅ | ∅ | {q5} |
| q2 | ∅ | {q3} | ∅ | ∅ |
| q3 | ∅ | ∅ | ∅ | {q5} |
| →q4 | ∅ | ∅ | ∅ | {q0, q2} |
| *q5 | ∅ | ∅ | ∅ | ∅ |

#### Test amaçlı NFA simülatörü

`test_thompson.py` içindeki `accepts_nfa`, (mevcut durum, kelimedeki okunan karakter sayısı) çiftleri üzerinde arama yapar. Epsilon kenarında karakter sayısı aynı kalır, normal sembol geçişinde bir artar. Ziyaret edilen çiftler saklanır. Böylece ε döngüsü içeren parçalarda arama sonlanır. Kelimenin tamamı okunmuş bir çiftin durumu kabul kümesindeyse sonuç kabul olur. Testlere özgü bu simülatör, gerçek DFA simülasyonunun ve alt küme yapısının ayrı geliştirme görevlerini kapsamaz.

Her altı Thompson işleminin durumları ve geçişleri için önceden belirlenmiş testler bulunur. PDF örneklerinin NFA durum sayıları 14, 14 ve 12, `((a|b)c)*` örneğinin 10 olarak doğrulanmıştır. Dört birleşik/iç içe ifade için uzunluğu 0–4 olan 121 kelimenin tümü bağımsız dil koşullarıyla karşılaştırılmıştır (484 karşılaştırma). ε döngüleri, birden fazla aynı sembollü hedef, hatalı postfix ve tekrarlanan dönüşümlerin aynı çıktı üretmesi ayrıca sınanmıştır. Bu kısa kelime testleri, Thompson parçalarının yapısal doğruluğunu denetleyen testleri destekler.

#### Sözlü sınav özeti

Postfix okunurken literaller yeni birer parça oluşturur. Her operatörün operand sayısı, yığından kaç parça alınacağını belirler. Altı yardımcı fonksiyon ε ve normal sembol kenarlarını ekler. Ortak durum ve geçiş koleksiyonları bütün parçaların grafiğini korur. Son parça tek başlangıç ve tek kabul durumunu belirler.

- Konkatenasyonda sağ operand neden önce çıkarılır? Postfix yığınının tepesinde sağ operand vardır ve XY ile YX farklı dilleri ifade edebilir.
- `*`, `+` ve `?` arasındaki fark nedir? Yıldızda atlama ve tekrar, artıda tekrar, soru işaretinde atlama kenarları kurulur.
- Aynı ε geçişinden iki hedefe nasıl gidilir? Geçiş sözlüğünün değeri hedefler kümesidir ve yeni hedefler kümeye eklenir.
- Neden `a+` ile `(a*)+` boş kelime için farklı sonuç verir? `(a*)` operandının kendisi ε kabul eder.
- Durum kimlikleri nasıl çakışmaz? Her çağrı yerel boş durum kümesiyle başlar ve yeni iki kimlik sırayla oluşturulur.
- Neden boş küme ile ε farklıdır? ε bir sembol tüketmeden geçiştir, boş küme ilgili geçişin hedefi olmadığını gösterir.

### 5.3. Alt küme yapısı ve tam DFA

#### Kavramlar ve örnekler

Alt küme yapısı (Subset Construction), NFA'nın bir kelimenin aynı önekinden sonra bulunabileceği tüm durumları tek bir DFA durumunda temsil eder. Bu sayede her DFA geçişinin tek bir hedefi olur. Bölüm 5.2'deki `a|b` NFA'sı üzerinden kavramları inceleyelim.

| Kavram | Anlamı ve örneği |
| --- | --- |
| ε-kapanış (epsilon closure) | Verilen kümedeki durumları ve yalnız ε kenarları üzerinden erişilebilen bütün durumları içerir. `a\|b` NFA'sında q4'ten ε ile q0 ve q2'ye gidilebilir, dolayısıyla kapanış `{q0, q2, q4}` olur. Başlangıç kümesinin kendisi dahil edilir, ε döngülerinde ziyaret edilen durumlar tekrar işlenmez. |
| Move | Bir durum kümesindeki bütün durumlardan **bir sembol** okunarak ulaşılan hedeflerin birleşimidir. `{q0, q2, q4}` kümesinden `a` ile `move` sonucu `{q1}` olur. Ardından ε-kapanış alındığında `{q1, q5}` elde edilir. |
| NFA durum kümeleri | Bir DFA durumu aynı anda mümkün olan NFA durumlarının kümesini temsil eder. Örneğin D1, `{q1, q5}` kümesidir. Kümenin eleman sırası önemli değildir ve `frozenset` sözlük anahtarı olarak kullanılabilir. |
| DFA başlangıç durumu | NFA başlangıcının ε-kapanışıdır. `a\|b` örneğinde D0 = `{q0, q2, q4}`. |
| DFA kabul durumları | NFA kabul kümesiyle kesişimi boş olmayan bütün DFA kümeleri. `a\|b` için `{q1, q5}` ve `{q3, q5}` kabul durumlarıdır. `a*` örneğinde başlangıç kümesi de NFA kabul durumunu içerir, bu yüzden boş kelime kabul edilir. |
| Boş durum kümesi `∅` | Okunan sembolden sonra NFA'nın bulunabileceği hiçbir durum kalmadığını gösterir. `a\|b` örneğinde D0'dan `c` okununca `move` ve kapanış sonucu `∅` olur. `ε` ise bir sembol tüketmeden geçişi veya boş kelimeyi ifade eder. |
| Tuzak durum | Erişilebilir boş NFA kümesinin DFA'daki karşılığıdır. Boş kümeden a, b, c ile move sonucu yine boş küme olduğu için tuzağın üç geçişi de kendisine gider. NFA kabul durumu içeremez. `(a\|b\|c)*` örneğinde boş kümeye erişilemediğinden tuzak eklenmez. |

**Sabit alfabe** `a, b, c` olup her DFA durumu için tam olarak bu üç sembolde geçiş hesaplanır. Düzenli ifade yalnızca `a` ve `b` kullanıyorsa da `c` sütunu vardır ve bütün `c` geçişleri boş küme tuzağına ulaşır. Epsilon alfabeye dahil edilmez.

#### Fonksiyon sözleşmeleri

| Fonksiyon | Sorumluluk ve çıktı |
| --- | --- |
| `epsilon_closure(nfa, states)` | Girdi NFA durumlarını içeren `set` veya `frozenset`. Başlangıç kümesi dahil ε ile erişilebilen durumları `frozenset[int]` olarak döndürür. Geçersiz durum kümesi için `ValueError` verir. |
| `move(nfa, states, symbol)` | Girdi NFA durum kümesi ve a, b, c'den biri. Aynı sembolle ulaşılan bütün hedefleri `set[int]` olarak verir. Epsilon/alfabe dışı sembol veya tanımsız durum için `ValueError` verir. |
| `to_dfa(nfa)` | Tam ve erişilebilir `DFA` ile `{DFA durum kimliği: frozenset(NFA durumları)}` eşlemesini döndürür. |
| `dfa_table(dfa, nfa_subsets=eşleme)` | Durum, NFA kümesi ve a, b, c geçiş sütunlarını sıralı satırlar olarak hazırlar. `format_table` tabloyu konsol metnine çevirir. |

#### ε-kapanış — sözde kod

```text
EPSILON_CLOSURE(NFA, başlangıç_kümesi)
    kapanış ← başlangıç_kümesinin kopyası
    yığın ← başlangıç_kümesinin elemanları
    Yığın boş değilken
        durum ← yığından çıkar
        durumun her ε hedefi için
            hedef kapanışta yoksa
                hedefi kapanışa ekle
                hedefi yığına ekle
    kapanışı değişmez küme (frozenset) olarak döndür
```

Durum daha kuyruğa/yığına eklendiği anda kapanış kümesinde işaretlenir. ε döngüsü bir durumu tekrar eklemez, boş giriş kümesinde yığın hiç işlenmez. Veri kopyalandığı için asıl NFA ve verilen küme korunur.

#### Move — sözde kod

```text
MOVE(NFA, durum_kümesi, sembol)
    sonuç ← boş küme
    Her durum için
        geçişler[(durum, sembol)] hedeflerini sonuç kümesine ekle
    sonucu döndür
```

Move işlemi yalnız bir normal giriş sembolünü tüketir. Epsilon kenarları üzerinden erişim sonraki `EPSILON_CLOSURE` çağrısında hesaplanır.

#### Alt küme yapısı — sözde kod

```text
SUBSET_CONSTRUCTION(NFA)
    başlangıç ← EPSILON_CLOSURE(NFA, {NFA.başlangıç})
    küme_kimlikleri ← {başlangıç: 0}
    bekleyenler ← kuyruk(başlangıç)
    kabul ← boş küme
    DFA_geçişleri ← boş sözlük

    Kuyruk boş değilken
        S ← sıradaki kümeyi çıkar
        kaynak ← küme_kimlikleri[S]
        S, NFA kabul durumlarından birini içeriyorsa
            kaynak kimliğini kabul kümesine ekle

        Her sembol için (a, b, c sırasıyla)
            U ← EPSILON_CLOSURE(NFA, MOVE(NFA, S, sembol))
            U küme_kimlikleri sözlüğünde yoksa
                U'ya sıradaki kimliği ver
                U'yu kuyruğa ekle
            DFA_geçişleri[(kaynak, sembol)] ← küme_kimlikleri[U]

    NFA_kümesi_eşlemesi ← küme_kimlikleri sözlüğünü ters çevir
    DFA ← tanımlı kimlikler, başlangıç 0, kabul ve DFA_geçişleri
    DFA ve NFA_kümesi_eşlemesi döndür
```

Keşif sırasında `frozenset` anahtarının kaydedilmesi, aynı küme tekrar bulunduğunda yeni DFA kimliği üretilmesini önler. `deque` kuyruğu başlangıçtan erişilebilir kümelerin genişlik öncelikli (BFS) keşfini sağlar. `a`, `b`, `c` döngü sırası tutarlı kimlik üretir. Boş küme de aynı kurallarla işlenir, özel olarak her geçişi elle eklemek gerekmez. `DFA` modelinin geçiş anahtarı kümesi denetimi, dönüşüm sonucunda her durum için üç geçişin eksiksiz olduğunu doğrular. n durumlu bir NFA için en fazla 2ⁿ farklı alt küme vardır. Yalnız erişilebilir kümeler işlense bile en kötü durumdaki büyüme üstel olabilir.

#### Durum eşleştirme ve geçiş tablosu örneği

Thompson tarafından oluşturulan `a|b` ifadesinin DFA'sı aşağıdaki dört erişilebilir durumdan oluşur. `D3` boş küme tuzağıdır. `D1` ile `D2` bu aşamada ayrı NFA alt kümeleri olarak kalır ve eşdeğerlikleri sonraki minimizasyon görevinde incelenir.

| Durum | NFA durum kümesi | a | b | c |
| --- | --- | --- | --- | --- |
| →D0 | {q0, q2, q4} | D1 | D2 | D3 |
| *D1 | {q1, q5} | D3 | D3 | D3 |
| *D2 | {q3, q5} | D3 | D3 | D3 |
| D3 | ∅ | D3 | D3 | D3 |

`D0` kümesinden `a` ile `{q1}` bulunur, q1'in ε kenarıyla q5 de kümeye dahil edilir. `b` için aynı şekilde `{q3, q5}` bulunur. `c` geçişi olmadığı için boş küme keşfedilir. Geçiş tablosunda üç sembolün her biri yer alır ve boş küme eşlemesinin satırı da açıkça görünür.

#### Doğruluk denetimi ve testler

`test_subset_construction.py` içerisinde ε-kapanış, move, çok hedefli NFA geçişleri, erişilemeyen durumlar, birden çok kabul durumu, boş dil, başlangıç kabulü, ε döngüleri ve sabit alfabenin tüm sembolleri ayrı testlerle denetlenir. Kapanış hesapları testte ε kenarlarını sabit noktaya kadar tarayan bağımsız bir yöntemle karşılaştırılır. Her DFA kümesinin bir kez üretildiği, her geçişin doğru kapalı hedef kümeye gittiği, bütün durumların başlangıçtan erişilebilir olduğu ve kabul kümelerinin kesişim koşulunu sağladığı doğrulanır.

15 düzenli ifade için uzunluğu 0–4 olan 121 kelimenin tümü, önceki test amaçlı NFA araması ve DFA geçiş tablosunu takip eden bağımsız test işlevi ile karşılaştırılır (1815 karşılaştırma). Daha uzun kelimeler ve alfabe dışı semboller de sınanır. `a`, `ab`, `a|b` ve `(a|b)*abb` testlerinde her durumun `c` geçişinin tuzak durumuna bağlandığı ayrıca kontrol edilir. Sonuçlar 16 yeni test ve önceki 42 test dahil toplam 58/58 başarılıdır.

#### Sözlü sınavda açıklanacak noktalar

- DFA durumu neden tek NFA durumu yerine bir kümedir? NFA'da bir giriş öneki sonunda birden çok olası durum vardır ve bunların tamamı saklanmalıdır.
- Neden move işleminden sonra ε-kapanış gerekir? Okunan sembolün hedeflerinden daha fazla karakter tüketmeden erişilebilen durumlar da sonraki olası durumlar arasındadır.
- Aynı küme neden tekrar oluşturulmaz? `frozenset` anahtarı aynı içeriği aynı küme olarak karşılaştırır. Mevcut DFA kimliğine geçilir.
- Boş kümenin kabul durumunda olması mümkün mü? Hiçbir NFA kabul durumunu içeremez, bu nedenle kabul edilemez.
- Regex'te `c` bulunmasa da DFA'nın neden `c` sütunu vardır? Projenin alfabesi sabittir ve tam DFA her durumdan her alfabe sembolü için tek bir geçiş tanımlamak zorundadır.
- Alt küme algoritması neden sonlanır? Olası alt küme sayısı sonludur ve her küme bir kez kuyruğa girer.

### 5.4. Tablo doldurma ile minimizasyon

Bu projede Table Filling (tablo doldurma) yöntemi, durum çiftlerinin işaretlenme gerekçelerini elle gösterebilmek için seçildi. İki DFA durumu, en az bir giriş kelimesini farklı biçimde kabul ediyorsa ayırt edilebilir. Tüm giriş kelimeleri için aynı kabul davranışına sahip durumlar eşdeğerdir ve birleştirilebilir. Önkoşul a, b, c için tam DFA'dır.

#### Küçük örnek ve algoritmanın sekiz adımı

Bölüm 5.3'teki `a|b` ifadesinin tam DFA'sında D0 başlangıç, D1 ve D2 kabul, D3 tuzak durumudur.

| Durum | a | b | c |
| --- | --- | --- | --- |
| →D0 | D1 | D2 | D3 |
| *D1 | D3 | D3 | D3 |
| *D2 | D3 | D3 | D3 |
| D3 | D3 | D3 | D3 |

1. Başlangıçtan tüm sembol geçişleriyle erişilebilir durumları bul. Örnekte dört durumun tamamı erişilebilir. Erişilemeyen durumlar işaretleme tablosuna alınmaz.
2. Dört durumun altı farklı sırasız çiftini oluştur. Aynı durumun kendisiyle çifti gerekmez.
3. `(D0,D1)`, `(D0,D2)`, `(D1,D3)`, `(D2,D3)` çiftlerini ilk turda işaretle. Çünkü bir üyesi kabul, diğeri kabul olmayan durumdur ve ε kelimesiyle ayrılır.
4. `(D0,D3)` henüz işaretsizdir. `a` geçişleri sırasıyla D1 ve D3, işaretli bir çifttir. Bu nedenle `(D0,D3)` de işaretlenir. Ayırt eden kelime `a`dır.
5. Yeni işaretleme kalmayıncaya kadar bütün işaretlenmemiş çiftleri tara. `(D1,D2)` için her sembolde aynı hedef D3 gelir, bu yüzden işaretli hâle gelmez. Sabit noktaya ulaşılır.
6. İşaretlenmemiş çiftlerden eşdeğerlik sınıflarını oluştur. D1 ve D2 birleşir, D0 ve D3 ayrı sınıflardır.
7. Her sınıfı bir minimum DFA durumuna dönüştür. M0 = `{D0}`, M1 = `{D1, D2}`, M2 = `{D3}` olur.
8. Yeni başlangıç M0, yeni kabul kümesi `{M1}` ve her sınıfın a, b, c hedef sınıfları belirlenir. M2 bütün sembollerde kendisine giden gerekli tuzaktır. Minimum DFA üç durumludur.

`X` ayırt edilebilir, `=` sabit nokta sonunda eşdeğer çift anlamındadır. Çiftler alt üçgende gösterilir.

| Durum | D0 | D1 | D2 | D3 |
| --- | --- | --- | --- | --- |
| D0 | — | | | |
| D1 | X | — | | |
| D2 | X | = | — | |
| D3 | X | X | X | — |

| Minimum DFA durumu | Eski DFA durum grubu | a | b | c |
| --- | --- | --- | --- | --- |
| →M0 | {D0} | M1 | M1 | M2 |
| *M1 | {D1, D2} | M2 | M2 | M2 |
| M2 | {D3} | M2 | M2 | M2 |

#### Sözde kod

Durum çiftleri `PAIR(p, q) = (min(p, q), max(p, q))` biçiminde tek bir anahtar olarak gösterilir. Erişilemeyen durumları giriş otomatından silmeye gerek yoktur. Hesaplamalarda yalnız erişilebilir küme kullanılır, giriş DFA'sı korunur.

```text
TABLE_FILLING(DFA)
    erişilebilir ← başlangıçtan a, b, c geçişleriyle BFS yap
    erişilemeyen ← DFA.durumlar - erişilebilir
    tablo ← erişilebilir durumların p < q olan bütün çiftleri

    Her (p, q) çifti için
        işaret[(p, q)] ← (p kabul durumudur) XOR (q kabul durumudur)

    değişiklik ← doğru
    değişiklik oldukça
        değişiklik ← yanlış
        Her işaretlenmemiş (p, q) çifti için
            Her sembol için (a, b, c)
                u ← DFA.geçiş(p, sembol)
                v ← DFA.geçiş(q, sembol)
                u ≠ v ve işaret[PAIR(u, v)] doğru ise
                    işaret[(p, q)] ← doğru
                    değişiklik ← doğru
                    bu çift için sembol döngüsünü bitir

    sınıflar ← boş sözlük
    temsilci_eşlemesi ← boş sözlük
    Her erişilebilir p durumu için (sayısal sırada)
        p bir sınıfa atanmışsa sonraki duruma geç
        grup ← {p} ve p ile işaretlenmemiş olan bütün diğer durumlar
        sınıflar[p] ← grup
        Her q grup üyesi için temsilci_eşlemesi[q] ← p

    ilk_sınıf ← temsilci_eşlemesi[DFA.başlangıç]
    yeni_kimlikler ← {ilk_sınıf: 0}
    kuyruk ← ilk_sınıf
    yeni_kabul ← boş küme
    yeni_geçiş ← boş sözlük
    yeni_gruplar ← boş sözlük

    Kuyruk boş değilken
        p ← sıradaki sınıf temsilcisini çıkar
        kaynak ← yeni_kimlikler[p]
        yeni_gruplar[kaynak] ← sınıflar[p]
        p kabul durumundaysa kaynak kimliğini yeni_kabul'e ekle
        Her sembol için (a, b, c)
            hedef_sınıf ← temsilci_eşlemesi[DFA.geçiş(p, sembol)]
            hedef_sınıf henüz numaralandırılmadıysa
                sıradaki kimliği ver ve kuyruğa ekle
            yeni_geçiş[(kaynak, sembol)] ← yeni_kimlikler[hedef_sınıf]

    minimum ← DFA(yeni durumlar, başlangıç 0, yeni_kabul, yeni_geçiş)
    minimum, yeni_gruplar, işaret tablosu ve erişilemeyen durumları döndür
```

`_reachable_states`, `_fill_table`, `_equivalence_classes` ve `_build_minimum_dfa` fonksiyonları bu dört sorumluluğu ayrı ayrı üstlenir. `minimize_dfa(dfa)` mevcut sözleşme uyarınca minimum DFA ve sınıf eşlemesini döndürür. `minimize_dfa_with_table(dfa)` aynı hesaplamayı ayrıntılı `MinimizationResult` olarak döndürür. Böylece arayüzde işaret tablosunu ayrıca yeniden hesaplamadan `distinguishability_table(result)` ve `minimization_groups_table(result)` çağrılabilir. Minimum DFA geçiş tablosu `dfa_table(result.minimum_dfa, prefix="M")` ile gösterilir, durum sayısı `state_count` üzerinden elde edilir.

#### Doğruluk gerekçesi ve kesin dil eşdeğerliği testi

İlk işaretler boş kelimeyle ayırt edilen çiftlerdir. `u` ve `v` hedef durumları `w` ile ayırt edilebiliyorsa, bu hedeflere `x` sembolüyle giden `p` ve `q` kaynakları `xw` ile ayırt edilebilir. İşaretleme bu gerekçeyle yayılır. Yeni işaret kalmayınca işaretlenmemiş çiftlerin kabul bilgileri aynıdır ve her sembolde eşdeğer hedeflere giderler. Dolayısıyla sınıflara geçiş bütün kelimelerin kabul sonucunu korur. Tüm sınıflar erişilebilir ve farklı sınıflar bir ayırt edici kelimeye sahip olduğu için sonuç minimumdur.

Erişilebilen n durum için `n(n-1)/2` farklı çift vardır. Her taramada üç sembol incelenir ve her değişiklikli tur en az bir yeni işaret üretir. Bu nedenle işaretleme sonludur. Tablo için O(n²) bellek gerekir. Tek bir taramanın O(|Σ|n²) maliyeti vardır.

Bağımsız test amaçlı `distinguishing_word(left, right, left_start, right_start)`, iki DFA'nın ürün durumlarını kuyrukla dolaşır. Başlangıç çifti, otomatların başlangıç durumlarıdır. Bir ürün çiftinin üyelerinden yalnızca biri kabul durumundaysa, o çifte ulaştıran kelime dil farkının tanığı olarak döndürülür. Ziyaret edilen çiftler tekrar kuyruğa eklenmez. Bütün erişilebilir ürün çiftleri taranıp böyle bir fark bulunamazsa `None` döndürülür ve otomatların bütün kelimelerde eşdeğer olduğu tespit edilir. Boş metin dönüşü ise ε ile ayırt edilmeyi ifade eder.

```text
AYIRT_EDİCİ_KELİME(A, B, p, q)
    kuyruk ← (p, q, boş kelime)
    ziyaret ← {(p, q)}
    Kuyruk boş değilken
        (u, v, w) ← sıradaki ürünü çıkar
        u ve v kabul bilgileri farklıysa w döndür
        Her sembol için (a, b, c)
            yeni_çift ← (A.geçiş(u, sembol), B.geçiş(v, sembol))
            yeni_çift ziyaret edilmediyse
                yeni_çifti işaretle, (yeni_çift, w + sembol) kuyruğa ekle
    None döndür
```

Bu arama aynı zamanda minimumluk denetimi için kullanılır. Minimum DFA'da her farklı durum çifti üzerinden arama yapılır ve bir ayırt edici kelime bulunması beklenir. Orijinal DFA'nın bütün işaretli ve işaretlenmemiş çiftleri de bu bağımsız testle karşılaştırılır. Böylece yalnızca durum sayısının azalmasıyla yetinilmez.

#### Test sonuçları ve beklenen sayılar

| İfade | Tam DFA durum sayısı | Tam minimum DFA durum sayısı |
| --- | ---: | ---: |
| `a\|b` | 4 | 3 |
| `(a\|b)*abb` | 6 | 5 |
| `a(b\|c)+a?` | 6 | 5 |
| `(ab\|c)*b` | 6 | 4 |
| `(a\|b\|c)*` | 4 | 1 |

`test_minimizer.py` içinde 15 test yöntemi bulunmaktadır. 17 elle belirlenen regex örneği için minimum durum sayısı, eşdeğerlik sınıfları, bütün geçişler ve kesin ürün araması denetlenir. Sabit tohumla oluşturulan 80 farklı tam DFA'da da ürün aramasıyla dil eşdeğerliği, her farklı minimum durum çiftinin ayırt edilebilirliği ve orijinal çift tablosu doğrulanır. Erişilemeyen durumlar, birden fazla tarama gerektiren işaret yayılımı, birleşen ölü durumlar, başlangıç kabulü, `c` ile ayırt edilebilen durumlar, tek durumlu DFA ve tekrar minimizasyon ayrıca sınandı. Toplam 73 test başarılıdır.

#### Sözlü sınav özeti

- İki durum ne zaman eşdeğerdir? Her olası son ek için aynı kabul sonucunu veriyorlarsa eşdeğerdirler.
- Neden ilk turda kabul eden ve kabul etmeyen çiftleri işaretleriz? Boş kelime onları ayırt eder.
- İşaretler neden yayılır? Bir sembolle ayırt edilebilir hedeflere gidiliyorsa o sembol ve ayırt edici hedef kelimesi kaynak durumları da ayırt eder.
- Bir tarama neden yeterli olmayabilir? Sonradan işaretlenen bir hedef çifti önceki taramada incelenmiş başka bir kaynak çiftinin işaretlenmesini gerektirebilir. Bu yüzden sabit noktaya kadar tekrarlanır.
- Erişilemeyen durumlar neden hesap dışında tutulur? Başlangıçtan hiçbir kelimeyle ulaşılamadıkları için otomatonun tanıdığı dili etkilemezler.
- Tuzak durum neden korunur? Tam bir otomatta her sembol bir hedefe gitmelidir. Eşdeğer ölü durumlar tek bir tuzak sınıfında birleşebilir.
- Sonucun minimumluğu nasıl anlaşılır? Bütün durumları erişilebilir, her sembolde tam ve kalan farklı durumların tamamı ayırt edilebilirdir. Ürün testi giriş DFA'sıyla aynı dili tanıdığını doğrular.

### 5.5. Simülasyon

Başlangıç minimum DFA durumunu iz listesine ekle. Kelimenin her sembolü için mevcut durum ve sembolün tek hedefini bul, adımı kaydet ve durumu güncelle. Geçerli kelimenin tüm sembolleri okunur, tuzak durumuna ulaşılsa bile kalan semboller izde gösterilir. Son durum kabul kümesindeyse `KABUL`, aksi hâlde `RED` olur. Kelime boşsa başlangıç durumunun kabul kümesindeki üyeliği sonucu belirler. Alfabe dışı girdi için Bölüm 3'teki doğrulama kararı uygulanır.

Simülasyon çalışma süresi kelime uzunluğuyla doğrusal, iz için gereken ek bellek de kelime uzunluğuyla doğrusaldır. Her üye kabulün son durumla ilişkisini, boş kelimenin nasıl denetlendiğini ve tuzak durumunun işlevini açıklayabilmelidir.

#### Sözde kod

```text
SIMÜLE_ET(minimum_DFA, kelime)
    durum ← minimum_DFA.başlangıç
    iz ← [durum]
    Her karakter ve sıfır tabanlı konumu için
        karakter a, b, c alfabesinde değilse
            kelime, iz, RED ve geçersiz konumu döndür
        durum ← minimum_DFA.geçiş(durum, karakter)
        izi yeni durumla genişlet
    kabul ← durum minimum_DFA.kabul kümesinde mi?
    kelime, iz ve kabul sonucunu döndür
```

`simulator.py` içinde `simulate_word(dfa, word)` minimum DFA'yı ve ham kelimeyi alıp `SimulationResult` döndürür. Konsol yalnız `minimize_dfa_with_table` sonucundaki `minimum_dfa` üzerinden bu işlevi çağırır. Aynı nesne tekrar kullanılır ve her çağrıda yeni yerel iz listesi oluşturulur. Geçerli bir kelime için iz uzunluğu `len(word) + 1` olur. Alfabe dışındaki ilk karakterde tanımsız geçiş yapılmaz, `invalid_index` kaydedilir. Geçerli ön ek kabul durumunda bitmiş olsa da kelimenin tamamı için karar `RED` olur. Arayüz, bu konumu bir tabanlı olarak ve karakteri görünür biçimde gösterir.

Örneğin `a` ifadesinin minimum DFA'sında `abcc` kelimesi M0 → M1 → M2 → M2 → M2 durum izini ve `RED` sonucunu verir. `ad` kelimesinde `a` okunur, M0 → M1 izi elde edilir, ikinci karakter için hata bildirilir ve sonuç `RED` olur. `a*` ifadesinin boş kelime simülasyonunda tek satır başlangıç durumudur ve sonuç `KABUL` olur.

`formatter.simulation_steps_table` ilk satırda başlangıç durumunu ve sonraki satırlarda adım numarası, sembol, önceki ve sonraki minimum DFA durumunu gösterir. `main.show_simulation` kelime, başlangıç, okunan semboller, adım tablosu, sıra ile durum izi, son durum ve karar bilgilerini bu verilerden biçimlendirir. Kullanıcı arayüzündeki menü ve çıktı işlemleri `main.py` içindedir, algoritmalar kendi modüllerinde kalır.

#### Test ve konsol doğrulaması

`test_simulator.py` içinde 9 yeni test yöntemi, `test_console.py` içinde 6 yeni test yöntemi bulunur. 10 ifade için uzunluğu 0–4 olan bütün 121 kelimede minimum DFA simülasyonu ile bağımsız NFA kabulü 1210 kez karşılaştırılmıştır. Her izin uzunluğu ve geçiş tutarlılığı denetlenmiştir. Gerçek `main.py` giriş noktası alt süreç olarak çalıştırılarak PDF'nin üç örneği, 5/5/4 minimum durum sayıları, kabul/red, boş ve geçersiz kelime, geçersiz regex, hatalı menü, yeni regex ve çıkış yolları test edilmiştir. Ek olarak dönüşümün bir kez çağrıldığı ve aynı minimum DFA nesnesinin birden fazla simülasyonda kullanıldığı doğrulanmıştır. Toplam 88/88 test başarılıdır.

## 6. Algoritmik ve bütünleşik doğrulama planı

Testler grup tarafından kendi matematiksel hesaplarıyla doğrulanır ve standart `unittest` kullanılabilir. `re` veya hazır bir regex/otomat aracı test doğrulayıcısı olarak kullanılmaz. Aşağıdaki beklenen sayılar tam minimum DFA içindir ve üç sembollü sabit alfabeyi esas alır. `ε` test satırlarında boş metin anlamındadır.

| Düzenli ifade | Beklenen minimum durum sayısı | KABUL | RED |
| --- | ---: | --- | --- |
| `a` | 3 | `a` | ε, `b`, `aa`, `c` |
| `ab` | 4 | `ab` | ε, `a`, `abb`, `ba` |
| `a\|b` | 3 | `a`, `b` | ε, `c`, `ab` |
| `a*` | 2 | ε, `a`, `aaa` | `b`, `ac` |
| `a+` | 3 | `a`, `aaa` | ε, `b`, `ab` |
| `a?` | 3 | ε, `a` | `aa`, `c` |
| `a\|bc` | 4 | `a`, `bc` | `ac`, `b`, ε |
| `ab*` | 3 | `a`, `ab`, `abbb` | ε, `abab`, `b` |
| `(a\|b)c` | 4 | `ac`, `bc` | `a`, `c`, `abc` |
| `(ab)*` | 3 | ε, `ab`, `abab` | `a`, `b`, `aba` |
| `(a\|b)*` | 2 | ε, `ab`, `baba` | `c`, `abc`, `ca` |
| `(a\|b\|c)*` | 1 | ε, `abc`, `cc` | Alfabe içindeki her kelime kabul edilir. |
| `(a\|b)*abb` (PDF örneği) | 5 | `abb`, `aabb`, `babb` | ε, `ab`, `abba`, `cabb` |
| `a(b\|c)+a?` (PDF örneği) | 5 | `ab`, `aca`, `abca`, `acc` | ε, `a`, `aa`, `abaac` |
| `(ab\|c)*b` (PDF örneği) | 4 | `b`, `abb`, `cb`, `abcb` | ε, `ab`, `c`, `bb` |

### Yapısal doğrulamalar

- Ayrıştırma için örnek postfix dizileri, parantez ve operatör önceliği elle hesaplanır. `a|`, `|a`, `()`, `a(b`, `a)`, `*a`, `a||b`, `d`, boş ifade ve boşluk içeren ifade açıklayıcı hata vermelidir. Geçici zincir kararına göre `a+?` için ε ve `aa` kabulü de sınanır.
- Thompson NFA'da başlangıç ve kabul durumları, sembol ve ε kenarları ve geçiş hedeflerinin durum kümesinde yer aldığı denetlenir. Bölüm 5.2'deki varyanta göre PDF örneklerinin NFA durum sayıları sırasıyla 14, 14 ve 12'dir. ε döngüsü içeren `(a?)*` gibi örneklerde kapanış hesabının sonlandığı ve kabul davranışı doğrulanır.
- DFA için her alt küme benzersizdir, başlangıç kümesi doğrudur, her sembol geçişi kapanış hesabıyla uyumludur ve kabul kümeleri NFA kabul durumlarıyla kesişime göre belirlenir. Başlangıçtan tüm hesaplanan durumlar erişilebilirdir.
- Minimizasyon için tüm eski erişilebilir DFA durumları bir ve yalnız bir eşdeğerlik sınıfında bulunur. Her durumun kabul bilgisi sınıfıyla uyuşur, her sembolün eski hedef sınıfı yeni DFA'daki hedefle aynıdır. Başlangıç eşlemesi ve bu geçiş özelliği, dilin korunmasını tüm kelimeler için doğrular.
- Minimum DFA için tamlık, erişilebilirlik ve her farklı durum çiftinin ayırt edilebilirliği denetlenir. Küçük örneklerde ayırt edici son ekler elle gösterilir. Testte bir çiftin ulaşabileceği durum çifti dizisinde kabul bilgisi farklı bir çifte ulaşılıp ulaşılmadığı kontrol edilerek minimallik bağımsız doğrulanabilir. `(a|b|c)*` için gereksiz durum oluşmamalıdır.
- Ek olarak kısa kelimelerin (uzunluğu 0–5, toplam 364 kelime) tümü için test amaçlı bağımsız NFA araması, DFA ve minimum DFA kabul sonucu karşılaştırılır. `test_acceptance.py` seçilen 17 ifade için 6188 karşılaştırmayı kapsar. Bu sınırlı uzunluk testi genel matematiksel eşdeğerlik kanıtı değildir. İki DFA'nın tam dil eşdeğerliği ayrıca ürün durumları aramasıyla doğrulanır. 20.12.2026 tarihli gerçek çalıştırmanın 109 başarılı test içeren ayrıntılı sonuçları [TEST_REPORT.md](TEST_REPORT.md) dosyasındadır.
- Simülasyonda `a` ifadesi ve `ab` kelimesi için başlangıç → kabul → tuzak izi, `a*` ve boş girdi için yalnız başlangıç ve `KABUL` beklenir. `a` ile `abcc` girdisinde tuzak durumuna varıldıktan sonraki tüm geçişler de görünmelidir. `ad` için ilk alfabe dışı karakter bilgisiyle `RED` beklenir. Geçerli kelimelerin iz uzunluğu `n+1` olmalıdır.
- Aynı ifadenin tekrar dönüştürülmesinde tablo düzeni ve adlandırma tutarlıdır. Yeni ifadeyi çalıştırınca önceki NFA/DFA veya simülasyon izi ekranda kalmamalıdır.

### Kullanıcı arayüzü ve çalıştırma kontrolleri

- Konsol giriş noktasında bir PDF örneği, kabul ve red kelimeleri, boş kelime, hatalı ifade ve yeni ifade ile çalışma baştan sona denenir. NFA/Minimum DFA sayıları, DFA alt küme sütunu ve sıralı simülasyon izi ekranda denetlenir.
- Masaüstü seçeneği uygulanırsa Tk penceresi açılır, her sekme doğru sonuçla güncellenir, uzun tablolarda kaydırma çalışır ve konsoldaki aynı ifadenin sayıları, eşlemeleri, kararları ve durum izleri eşleşir. Hatalı giriş sonrası geçerli ifade girilebilmelidir.
- Algoritma testleri pencere açmadan çalıştırılır. Kaynak kod baştan sona incelenerek algoritma katmanının `input`, `print`, Tkinter veya arayüz katmanına bağımlı olmadığı ve yasaklı kütüphanelerin doğrudan kullanılmadığı doğrulanır.

## 7. Teslim düzeni ve açık işler

PDF'deki nihai arşiv düzeni aşağıdaki gibidir. Üç öğrenci aynı içeriği kendi bilgilerine göre adlandırılmış arşivlerle ayrı ayrı yükler.

```text
2023123456_AhmetYilmaz.zip
├── Rapor.pdf
├── README.txt
└── kod/
    └── (kaynak kod dosyaları)
```

Kayıt tablosu, atanan ifade, rapor şablonu ve öğrencilerin gerçek bilgileri doğrulanmayı bekler. PDF'nin üçüncü sayfasından çıkarılan bağlantılar [grup kayıt tablosu](https://docs.google.com/spreadsheets/d/1ETqp0ZzkV8ryIp6dhCOjnf-BRSuvDFbT/edit) ve [rapor şablonu](https://docs.google.com/document/d/1oC8MRZNh7KO_aWzfY23YyeAOPbTFM8Jd/edit) dosyalarına yönlendirir. Her iki dosyanın doğrudan indirme isteği HTTP 401 yanıtı verdiğinden içerikleri yetkili Google hesabı üzerinden veya kullanıcının paylaşacağı dosyalarla doğrulanmalıdır.

Raporun hazırlanması, el yazısı fotoğrafları, algoritma ve bütünleşik program testleri, yapay zekâ kullanım beyanı, teslim arşivleri ve sunum provası [TASKS.md](TASKS.md) içindeki ileri aşamalardır. Son teslim 21.12.2026 saat 23.59, sunum 23.12.2026 Çarşamba ders saatidir.
