# Automata Studio — Test raporu

## Gerçek çalıştırma bilgileri

Testler 20.12.2026 tarihinde saat 00.17.40'da (UTC+03.00, İstanbul) başlatıldı. Python 3.11.9 ve Windows 10.0.26300 üzerinde, grafik masaüstü oturumunda çalıştırıldı. Kaynak ve test kodları Python standart `unittest` altyapısını kullanır.

Çalışma klasörü `C:\BDVO\kod` ve çalıştırılan komut aşağıdadır.

```powershell
python -B -m unittest discover -s tests -v
```

Gerçek unittest özeti aşağıdadır. Süre unittest tarafından ölçülmüştür, Python sürecinin toplam duvar saati yaklaşık 10,94 saniyedir.

```text
Ran 109 tests in 10.332s

OK
```

| Sonuç | Test yöntemi sayısı |
| --- | ---: |
| Çalıştırılan | 109 |
| Başarılı | 109 |
| Başarısız doğrulama (failure) | 0 |
| Çalışma hatası (error) | 0 |
| Atlanan (skip) | 0 |

Test yöntemleri içindeki kelime döngüleri ve `subTest` karşılaştırmaları 109 sayısına ayrı test yöntemi olarak eklenmez. Başarılı sayıları gerçekten çalıştırılan test çıktısından elde edilmiştir. Konsol alt süreç testleri ve sekiz gerçek Tk arayüz testi bu çalıştırmaya dahildir. Çıktıda ek Tcl/Tk hatası veya traceback görülmemiştir.

## Modül bazında sonuçlar

| Test dosyası | Başarılı | Başarısız / hata / atlanan |
| --- | ---: | --- |
| [test_acceptance.py](kod/tests/test_acceptance.py) | 13 | 0 / 0 / 0 |
| [test_console.py](kod/tests/test_console.py) | 6 | 0 / 0 / 0 |
| [test_formatter.py](kod/tests/test_formatter.py) | 4 | 0 / 0 / 0 |
| [test_gui.py](kod/tests/test_gui.py) | 8 | 0 / 0 / 0 |
| [test_minimizer.py](kod/tests/test_minimizer.py) | 15 | 0 / 0 / 0 |
| [test_models.py](kod/tests/test_models.py) | 12 | 0 / 0 / 0 |
| [test_regex_parser.py](kod/tests/test_regex_parser.py) | 12 | 0 / 0 / 0 |
| [test_simulator.py](kod/tests/test_simulator.py) | 9 | 0 / 0 / 0 |
| [test_subset_construction.py](kod/tests/test_subset_construction.py) | 16 | 0 / 0 / 0 |
| [test_thompson.py](kod/tests/test_thompson.py) | 14 | 0 / 0 / 0 |
| Toplam | 109 | 0 / 0 / 0 |

## On referans ifadenin sonuçları

Beklenen sayılar kullanıcı tarafından verilen a, b, c alfabesi ve **tam minimum DFA** koşuluyla korunmuştur. Her satır ayrı bir test yöntemiyle durum sayısı, NFA/DFA/minimum DFA kabul/red örnekleri, tamlık, ürün grafiği eşdeğerliği ve kalan minimum durum çiftlerinin ayırt edilebilirliği açısından doğrulanmıştır. Aşağıdaki ε, boş metin anlamındadır.

| Regex | Beklenen durum | Bulunan durum | Test edilen KABUL örnekleri | Test edilen RED örnekleri | Sonuç |
| --- | ---: | ---: | --- | --- | --- |
| `a` | 3 | 3 | `a` | ε, `b`, `c`, `aa` | Başarılı |
| `a*` | 2 | 2 | ε, `a`, `aaaaa` | `b`, `c`, `ab` | Başarılı |
| `a+` | 3 | 3 | `a`, `aaaaa` | ε, `b`, `c`, `ac` | Başarılı |
| `a?` | 3 | 3 | ε, `a` | `aa`, `b`, `c` | Başarılı |
| `ab` | 4 | 4 | `ab` | ε, `a`, `ba`, `abc` | Başarılı |
| `a\|b` | 3 | 3 | `a`, `b` | ε, `ab`, `c` | Başarılı |
| `(a\|b)*` | 2 | 2 | ε, `ab`, `baba` | `c`, `abc`, `ca` | Başarılı |
| `(a\|b\|c)*` | 1 | 1 | ε, `abc`, `ccaba` | `d`, `a d`, `ε` karakteri (geçersiz girdi) | Başarılı |
| `(a\|b)*abb` | 5 | 5 | `abb`, `aabb`, `bbabb` | ε, `ab`, `abba`, `cabb` | Başarılı |
| `a(b\|c)+a?` | 5 | 5 | `ab`, `aca`, `abca` | ε, `a`, `aa`, `abaac` | Başarılı |

`(a|b|c)*` dilinde a, b, c ile oluşturulabilecek bütün kelimeler kabul edilir. Bu satırın RED örnekleri alfabe dışı girdilerdir. Bu örneklerde simülasyonun `invalid_index` alanı da doğrulanmıştır. Kullanıcının yazdığı gerçek `ε` karakteri alfabenin dışında olduğu için reddedilir. Boş kelime ise boş metinle test edilir ve kabul edilir.

## Uzunluğu 0–5 olan bütün kelimeler

`all_short_words` işlevi standart `itertools.product` ile her uzunluğu 0, 1, 2, 3, 4 ve 5 olan bütün kelimeleri üretir. Her ifade için 1 + 3 + 9 + 27 + 81 + 243 = **364 farklı kelime**, boş kelime dahil sınanmıştır.

On referans ifadeye ek olarak şu yedi ifade seçilmiştir.

- `a|bc`
- `ab*`
- `(ab)*`
- `((a|b)c)*`
- `(a?)*`
- `(a*)+`
- `(ab|c)*b`

Toplam **17 × 364 = 6.188 ifade/kelime örneğinde** NFA, DFA ve minimum DFA kabul sonuçları eşleşmiştir. Her örnekte NFA'nın bağımsız durum/okuma konumu araması, DFA geçiş tablosunun doğrudan yürütülmesi ve üretim kodundaki minimum DFA simülatörü kullanılmıştır. Minimum DFA izinin kelime uzunluğu + 1 durum içerdiği de doğrulanmıştır. On referans dilde NFA kabulü ayrıca elle tanımlanan dil koşullarıyla karşılaştırılmıştır.

Bu sınırlı uzunluktaki tarama, genel matematiksel eşdeğerlik kanıtı değildir. Beşten uzun kelimelerdeki bir farkı tek başına dışlayamaz. Bu sınırlama ayrı bir testle de gösterilmiştir. Yalnız `aaaaaa` kabul eden DFA ile yalnız `aaaaaaa` kabul eden DFA, 0–5 uzunluğundaki 364 kelimenin hepsini reddeder. Aynı testte ürün grafiği araması **`aaaaaa`** karşı örneğini bulmuştur.

## Tam dil eşdeğerliği ve minimumluk

`test_minimizer.py` içindeki `distinguishing_word` yardımcı fonksiyonu iki DFA'nın ürün durumlarını genişlik öncelikli tarar. Başlangıç durumlarının çiftinden başlayıp a, b ve c geçişlerini izler. Kabul bilgisi farklı bir çift bulunursa o çifte ulaştıran ayırt edici kelimeyi döndürür. Ziyaret edilmiş çiftler tekrar işlenmez. Bütün erişilebilir ürün çiftleri taranıp fark bulunmazsa `None` döner.

Bu sonlu arama, incelenen iki tam DFA'nın **bütün sonlu kelimeler için** dil eşdeğerliğini denetler. Boş metin sonucu ε ile ayırt edilmeyi, `None` sonucu eşdeğerliği ifade eder.

- On referans için ayrı testlerde ve 17 ifadeyi kapsayan kelime taramasında DFA/minimum DFA ürün kontrolü başarılıdır.
- Mevcut minimizasyon testleri 17 regex ve sabit tohumla oluşturulan 80 farklı tam DFA üzerinde de ürün kontrolünü çalıştırmıştır.
- Minimum DFA'daki her farklı durum çiftinden başlayan ürün aramasında ayırt edici kelime bulunması sınanmıştır.
- Giriş DFA'sının işaret tablosundaki çiftleri bağımsız ürün aramasıyla karşılaştırılmış, her birleşen sınıfın kabul ve geçiş tutarlılığı denetlenmiştir.
- Minimum DFA'nın bütün durumlarının erişilebilir ve her durumun a, b, c için tek hedefe sahip olduğu doğrulanmıştır.

Ürün denetiminin kapsamı verilen DFA çiftidir. NFA/DFA dönüşümü için sınırlı kelime karşılaştırmaları, alt küme başlangıcı ve her geçişin bağımsız ε-kapanış hesabıyla denetlenmesiyle desteklenir.

## İstenen kapsamın testlerle eşleştirilmesi

| Alan | Uygulanan denetimler |
| --- | --- |
| Bütün regex operatörleri | `test_regex_parser`, `test_thompson`, `ReferenceAcceptanceTests` ile harf, birleştirme, birleşim, `*`, `+`, `?` için yapı, postfix ve kabul/red. |
| Öncelik ve parantezler | `a|bc`, `ab*`, `(ab)*`, `((a|b)c)*` ile postfix beklentileri ve üç otomatın kabul sonuçları. |
| Epsilon döngüleri | `(a?)*`, `(a*)+`, `a**`; kapanışın ve test amaçlı NFA aramasının sonlanması. |
| Boş kelime | Başlangıç kabul durumunda ise kabul; `a`, `a+` gibi örneklerde red. Boş regex için açıklayıcı hata. |
| Geçersiz regex | Geçersiz karakter, eksik operand, boş grup, dengesiz parantez ve dahili `·` sembolünün ham girdide reddi. |
| Alfabe dışı kelime | `d`, büyük harf, boşluk, sekme ve gerçek `ε` karakteri için uyarı, red ve ilk geçersiz konum. |
| Tuzak ve c geçişleri | a/b içeren ifadelerde bütün c geçişleri tamamlanır. Tuzak durumun üç sembolde kendisine dönmesi ve sayıma dahil edilmesi denetlenir. |
| Tuzak gerekmeyen DFA | `(a|b|c)*` için tek kabul durumu, her sembolde kendisine geçiş ve erişilemeyen tuzağın eklenmemesi. |
| Birden fazla kabul durumu | Alt küme ve minimizasyon testlerinde birden çok NFA/DFA kabul durumu ve `a(b|c)+a?` dili. |
| Eşdeğer durum birleşmesi | `a|b` kabul durumları, `a*` başlangıç/kabul sınıfı ve eşdeğer ölü durumların birleşmesi. |
| Dilin korunması | Ürün araması, 0–5 kelime taraması, sınıf geçişlerinin korunması ve ayırt edici kelimeler. |
| Tekrarlanabilirlik | Aynı ifadenin postfix, NFA/DFA/minimum DFA yapıları ve tablo çıktılarının tekrar karşılaştırılması. |
| Farklı regex girişleri | Referanslar ters sırayla derlenirken aralarda tekrar aynı regex'in oluşturulması, konsolda yeni regex ve GUI'de eski sonuçların temizlenmesi. |
| Aynı DFA'da çok kelime | Boş, kabul, red ve geçersiz kelimelerin sırayla denenmesi. Konsol testinde minimizasyonun bir kez çağrılması ve minimum DFA nesnesinin tekrar kullanılması. |
| Konsol ve masaüstü | Gerçek konsol alt süreçleri ve gerçek Tk widget'larında giriş, dönüşüm, örnek seçimi, temizleme, gezinme ve kaydırma testleri. |

## Başarısızlıklar ve kalan işler

Bu çalıştırmada başarısız test, test çalışma hatası, atlanan test veya bilinen açık test problemi bulunmadı. Yeni referans ve 0–5 kapsamını eklemek için `test_acceptance.py` oluşturuldu. Algoritma kodunda düzeltme gerektiren bir hata saptanmadı, verilen beklenen durum sayıları değiştirilmedi.

Test altyapısı ve uygulama kaynaklarının içe aktarımları ayrıca incelendi. Python `re`, hazır regex ayrıştırıcısı veya hazır otomat kütüphanesi doğrudan kullanılmıyor. Testlerde `skip`, `skipTest` ve `expectedFailure` işaretlemesi bulunmuyor.

Gerçek Tk testleri grafik masaüstü ve Tkinter kurulumu gerektirir. Bu rapordaki 8 GUI testi bu ortamda gerçekten çalıştırılmıştır. Çok büyük girdilerin kaynak tüketimi ve başka işletim sistemlerindeki görünüm bu çalıştırmanın kapsamına alınmamıştır. Gruba özgü ifade ile el yazısı karşılaştırması, rapor şablonu ve son teslim denetimi [TASKS.md](TASKS.md) içindeki ayrı görevlerdir.

## Yeniden çalıştırma

```powershell
cd C:\BDVO\kod
python -B -m unittest discover -s tests -v
```

Yalnızca yeni referans ve kapsam testleri için aşağıdaki komut kullanılabilir.

```powershell
python -B -m unittest discover -s tests -p "test_acceptance.py" -v
```

Bu test tasarımı, kodu, test çalıştırması ve rapor hazırlığında alınan yapay zekâ desteği, akademik rapordaki Yapay Zekâ Kullanım Beyanı'na dahil edilmelidir.
