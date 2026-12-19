"""Minimum DFA üzerinde kelime simülasyonu ve durum izi üretme sorumluluğu."""

from models import DFA, SimulationResult


def simulate_word(dfa: DFA, word: str) -> SimulationResult:
    """Verilen minimum DFA'da durum izini ve kabul/red kararını döndürür.

    Boş kelimede yalnız başlangıç kaydedilir. Alfabe dışı karakterde ilk
    geçersiz konum ve bu karakterden önce izlenen durumlar döndürülür.
    """
    state = dfa.start_state
    state_trace = [state]

    for index, symbol in enumerate(word):
        if symbol not in dfa.alphabet:
            return SimulationResult(word, state_trace, False, invalid_index=index)

        state = dfa.target(state, symbol)
        # Tuzak durumunda da kalan geçerli semboller sırayla okunur.
        state_trace.append(state)

    return SimulationResult(word, state_trace, state in dfa.accept_states)
