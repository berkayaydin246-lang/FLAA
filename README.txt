BIL 305 — Düzenli İfadeden Minimum DFA'ya Dönüşüm ve Simülasyon

Gereksinimler
-------------
Python 3.11 önerilir. Python 3.11.9 ile doğrulanmıştır.
Program Python standart kütüphanesini kullanır. Ek paket kurulumu gerekmez.

Automata Studio masaüstü arayüzü
-------------------------------
Proje veya teslim klasöründeki terminalden:

    python kod/main.py --gui

Alternatif olarak kod klasöründen:

    python main.py --gui

Python kurulumunda Tkinter ve Tcl/Tk desteği bulunmalıdır. Standart Windows
Python kurulumundaki Tcl/Tk seçeneği bu bileşenleri sağlar.

Üst alana düzenli ifadeyi yazıp Dönüştür'e basın veya hazır örnek seçin.
NFA, DFA, Minimum DFA ve Simülasyon sekmelerinden sonuçları inceleyin.
Simülasyonda kelime girip Simüle et'e basın. Boş kelime (ε) düğmesi boş
girdiyi doğrudan test eder. İleri, Geri ve Baştan düğmeleri adım tablosunda
ilgili geçişi seçer; kabul/red sonucu kelimenin tamamı için gösterilir.
Regex değiştirildiğinde önceki sonuçlar temizlenir ve yeniden dönüşüm
gerekir. Kelime değiştirildiğinde önceki simülasyon temizlenir.
Tabloların yatay/dikey kaydırma çubukları ve minimum DFA sekmesinin
sürüklenebilir ayırıcılarıyla bütün hücreleri inceleyebilirsiniz.
Uzun postfix satırını seçerek sağ/sol oklarla yatay inceleyebilirsiniz.

Konsoldan çalıştırma
-------------------
Proje veya teslim klasöründen bir terminal açın.

    python kod/main.py

Alternatif olarak kod klasörüne girip başlatabilirsiniz.

    cd kod
    python main.py

Kullanım
--------
1. Düzenli ifadeyi girin. Alfabe a, b, c harflerinden oluşur.
   İşlemler |, art arda yazma, *, +, ?, ( ve ) şeklindedir.
2. Program postfix gösterimini, NFA, DFA ve minimum DFA geçiş tablolarını,
   durum sayılarını, NFA alt küme eşlemelerini ve minimizasyon gruplarını
   gösterir. Ayırt edilebilirlik tablosunu da inceleyebilirsiniz.
3. Menüde 1 seçerek kelime girin. Aynı minimum DFA üzerinde birden fazla
   kelime test edebilirsiniz. Boş kelime için doğrudan Enter'a basın.
4. Menüde 2 yeni düzenli ifade girmenizi, 0 programdan çıkmanızı sağlar.
   Düzenli ifade isteminde :q yazarak da programı kapatabilirsiniz.
   Ctrl+C veya terminal girdisinin sona ermesi programı sonlandırır.

Tablo işaretleri: → başlangıç durumu, * kabul durumu, ∅ boş hedef/küme,
ε epsilon geçişi veya boş kelime. Minimizasyon tablosunda X ayırt edilebilir,
= eşdeğer durum çiftini gösterir. q, D ve M sırasıyla NFA, DFA ve minimum
DFA durum adlarıdır.

Örnek oturum
------------
Düzenli ifade a(b|c)+a? için minimum DFA 5 durumdan oluşur.
Menüde 1 seçip aca girince KABUL, aa girince RED beklenir.
a* ifadesinde boş kelimeyi deneyerek ε kabulünü kontrol edebilirsiniz.

Hatalı ifade bulunduğunda hata konumu gösterilir ve yeni ifade istenir.
Boş regex geçersizdir. Kelimedeki a, b, c dışındaki ilk karakter için
uyarı verilir, geçerli önekin durum izi korunur ve sonuç RED olur.

Testleri çalıştırma
------------------
Proje klasöründeki terminalden:

    cd kod
    python -B -m unittest discover -s tests -v

Yalnız konsol ve simülasyon testleri:

    python -B -m unittest discover -s tests -p "test_console.py" -v
    python -B -m unittest discover -s tests -p "test_simulator.py" -v

Gerçek Tk penceresiyle arayüz testleri (grafik masaüstü oturumu gerektirir):

    python -B -m unittest discover -s tests -p "test_gui.py" -v

Referans durum sayıları ve 0–5 uzunluğundaki bütün kelime karşılaştırmaları:

    python -B -m unittest discover -s tests -p "test_acceptance.py" -v

Son kapsamlı test çalıştırmasının gerçek sonuçları proje klasöründeki
TEST_REPORT.md dosyasındadır. Sınırlı kelime taraması tam eşdeğerlik
kanıtı değildir. DFA/minimum DFA için ürün grafiği denetimi de uygulanır.
