"""Epsilon-kapanış, move ve alt küme yapısıyla tam DFA oluşturur."""

from collections import deque

from models import ALPHABET, DFA, EPSILON, NFA


def epsilon_closure(nfa: NFA, states: set[int] | frozenset[int]) -> frozenset[int]:
    """Verilen durumları ve sadece epsilon ile erişilebilen tüm durumları döndürür."""
    if not states.issubset(nfa.states):
        raise ValueError("Epsilon-kapanış yalnızca tanımlı NFA durumlarından alınabilir.")

    closure = set(states)
    pending = list(states)

    while pending:
        state = pending.pop()
        for target in nfa.targets(state, EPSILON):
            # Yeni durum hemen kaydedildiği için epsilon döngüsünde tekrarlanmaz.
            if target not in closure:
                closure.add(target)
                pending.append(target)

    return frozenset(closure)


def move(nfa: NFA, states: set[int] | frozenset[int], symbol: str) -> set[int]:
    """Verilen NFA kümesinden tek bir alfabe sembolüyle ulaşılabilen durumlar."""
    if not states.issubset(nfa.states):
        raise ValueError("Move işlemi yalnızca tanımlı NFA durumlarından yapılabilir.")
    if symbol not in ALPHABET:
        raise ValueError("Move sembolü a, b veya c olmalıdır.")

    targets: set[int] = set()
    for state in states:
        targets.update(nfa.targets(state, symbol))
    return targets


def to_dfa(nfa: NFA) -> tuple[DFA, dict[int, frozenset[int]]]:
    """Tam DFA ve her DFA durumuna karşılık gelen NFA durum kümesini döndürür.

    DFA durumları başlangıçtan a, b, c sırasıyla keşfedilecek.
    Erişilebilir boş küme, gerektiğinde tuzak durum olarak sayılacak.
    """
    start_subset = epsilon_closure(nfa, {nfa.start_state})
    subset_ids = {start_subset: 0}
    pending = deque([start_subset])
    accept_states: set[int] = set()
    transitions: dict[tuple[int, str], int] = {}

    while pending:
        subset = pending.popleft()
        source = subset_ids[subset]

        if not subset.isdisjoint(nfa.accept_states):
            accept_states.add(source)

        # Kullanılan regex sembollerine bakmadan sabit alfabenin üç elemanını da işle.
        for symbol in ALPHABET:
            reached = move(nfa, subset, symbol)
            target_subset = epsilon_closure(nfa, reached)

            # Boş küme dahil her yeni küme bir kez numaralandırılır ve keşfedilir.
            if target_subset not in subset_ids:
                subset_ids[target_subset] = len(subset_ids)
                pending.append(target_subset)

            transitions[(source, symbol)] = subset_ids[target_subset]

    state_subsets = {state: subset for subset, state in subset_ids.items()}
    dfa = DFA(
        states=set(state_subsets),
        start_state=0,
        accept_states=accept_states,
        transitions=transitions,
    )
    return dfa, state_subsets
