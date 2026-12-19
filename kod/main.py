"""Konsol giriş noktası ve dönüşüm adımlarının görünümü.

Konsol girdi/çıktısı burada kalacak. GUI seçeneği tamamlandığında gui.run_gui
çağrılabilecek. Her iki arayüz aynı algoritma fonksiyonlarını kullanacak.
"""

import argparse
import sys

from formatter import (
    dfa_subsets_table,
    dfa_table,
    distinguishability_table,
    format_table,
    minimization_groups_table,
    nfa_table,
    simulation_steps_table,
    state_label,
    state_set_label,
)
from minimizer import minimize_dfa_with_table
from models import SimulationResult
from regex_parser import parse_regex
from simulator import simulate_word
from subset_construction import to_dfa
from thompson import build_nfa


def show_simulation(result: SimulationResult) -> None:
    """Minimum DFA simülasyonunun bütün bilgilerini konsolda gösterir."""
    print("\nKelime simülasyonu (Minimum DFA)")
    word_label = result.word or "ε"
    if result.invalid_index is not None:
        word_label = repr(result.word)

    print(f"Girilen kelime: {word_label}")
    print(f"Başlangıç durumu: {state_label(result.start_state, 'M')}")
    print(f"Okunan semboller: {' '.join(result.read_symbols) or '—'}")
    print(format_table(simulation_steps_table(result)))
    state_path = " → ".join(state_label(state, "M") for state in result.state_trace)
    print(f"Ziyaret edilen durumlar: {state_path}")
    print(f"Son durum: {state_label(result.final_state, 'M')}")

    if result.invalid_index is not None:
        invalid_symbol = result.word[result.invalid_index]
        position = result.invalid_index + 1
        print(
            f"Geçersiz kelime: Konum {position}, {invalid_symbol!r} alfabe dışında. "
            "Alfabe a, b, c; simülasyon bu karakterde durdu."
        )
    print(f"Sonuç: {'KABUL' if result.accepted else 'RED'}")


def run_console() -> None:
    """Regex ve kelime menülerini, doğrulanmış algoritma modülleriyle çalıştırır."""
    print("BIL 305 — Düzenli İfadeden Minimum DFA'ya Dönüşüm ve Simülasyon")
    print("Alfabe: a, b, c | → başlangıç | * kabul | ∅ boş hedef")

    while True:
        expression = input("\nDüzenli ifade (çıkış için :q): ")
        if expression == ":q":
            return

        try:
            postfix = parse_regex(expression)
        except ValueError as error:
            print(f"Geçersiz düzenli ifade: {error}")
            continue

        nfa = build_nfa(postfix)
        dfa, subsets = to_dfa(nfa)
        result = minimize_dfa_with_table(dfa)
        minimum = result.minimum_dfa
        trap = next((state for state, subset in subsets.items() if not subset), None)

        print(f"\nGirilen düzenli ifade: {expression}")
        print(f"Postfix: {' '.join(postfix)}")

        print("\nNFA geçiş tablosu")
        print(f"NFA durum sayısı: {nfa.state_count}")
        print(format_table(nfa_table(nfa)))

        print("\nDFA geçiş tablosu")
        print(f"DFA durum sayısı: {dfa.state_count}")
        print(format_table(dfa_table(dfa)))

        print("\nDFA-NFA durum kümesi eşleştirmeleri")
        print(format_table(dfa_subsets_table(dfa, subsets)))
        if trap is not None:
            print(f"DFA tuzak durumu: {state_label(trap, 'D')} (∅)")

        print("\nMinimum DFA geçiş tablosu")
        print(f"Minimum DFA durum sayısı: {minimum.state_count}")
        print(format_table(dfa_table(minimum, prefix="M")))

        print("\nBirleştirilen durum grupları")
        print(format_table(minimization_groups_table(result)))
        if trap is not None:
            minimum_trap = next(state for state, group in result.groups.items() if trap in group)
            print(f"Minimum DFA tuzak durumu: {state_label(minimum_trap, 'M')}")
        if result.unreachable_states:
            print(f"Erişilemeyen durumlar: {state_set_label(result.unreachable_states, 'D')}")
        print("\nAyırt edilebilirlik tablosu (X: ayırt edilebilir, =: eşdeğer)")
        print(format_table(distinguishability_table(result)))

        # Yeni regex seçilene kadar aynı minimum DFA tekrar kullanılır.
        while True:
            print("\n1 - Kelime dene\n2 - Yeni düzenli ifade\n0 - Çıkış")
            choice = input("Seçim: ").strip()
            if choice == "0":
                return
            if choice == "2":
                break
            if choice == "1":
                word = input("Kelime (boş kelime için Enter): ")
                show_simulation(simulate_word(minimum, word))
            else:
                print("Geçersiz seçim. 1, 2 veya 0 girin.")


def main(argv: list[str] | None = None) -> None:
    """Konsolu başlatır ve terminal kapatma işlemlerini düzgün karşılar."""
    parser = argparse.ArgumentParser(description="Automata Studio")
    parser.add_argument("--gui", action="store_true", help="Tkinter masaüstü arayüzünü aç")
    args = parser.parse_args(argv)
    if args.gui:
        from gui import run_gui

        run_gui()
        return
    try:
        run_console()
    except (EOFError, KeyboardInterrupt):
        print()
    print("\nProgram sonlandırıldı.")


if __name__ == "__main__":
    # Türkçe metin, ε ve durum işaretleri için terminal kodlaması.
    if sys.stdin is not None:
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")
    if sys.stdout is not None:
        sys.stdout.reconfigure(encoding="utf-8")
    main()
