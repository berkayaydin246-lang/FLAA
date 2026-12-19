"""Tam DFA'yı tablo doldurma (Table Filling) yöntemiyle minimize eder."""

from collections import deque
from itertools import combinations

from models import DFA, MinimizationResult


def _reachable_states(dfa: DFA) -> set[int]:
    """Başlangıçtan alfabe geçişleriyle ulaşılabilen durumları bulur."""
    reachable = {dfa.start_state}
    pending = deque([dfa.start_state])
    while pending:
        state = pending.popleft()
        for symbol in dfa.alphabet:
            target = dfa.target(state, symbol)
            if target not in reachable:
                reachable.add(target)
                pending.append(target)
    return reachable


def _ordered_pair(left: int, right: int) -> tuple[int, int]:
    """Sırasız bir durum çiftini küçük kimlik önce olacak şekilde temsil eder."""
    return min(left, right), max(left, right)


def _fill_table(dfa: DFA, reachable: set[int]) -> dict[tuple[int, int], bool]:
    # Kabul bilgisi farklı olan çiftleri boş kelime ayırt eder.
    marks = {
        (left, right): (left in dfa.accept_states) != (right in dfa.accept_states)
        for left, right in combinations(sorted(reachable), 2)
    }

    changed = True
    while changed:
        changed = False
        for (left, right), marked in marks.items():
            if marked:
                continue

            for symbol in dfa.alphabet:
                left_target = dfa.target(left, symbol)
                right_target = dfa.target(right, symbol)
                if left_target == right_target:
                    continue

                # Hedefleri ayırt eden kelimenin başına sembol eklenirse kaynaklar da ayrılır.
                if marks[_ordered_pair(left_target, right_target)]:
                    marks[(left, right)] = True
                    changed = True
                    break

    return marks


def _equivalence_classes(
    reachable: set[int], marks: dict[tuple[int, int], bool]
) -> tuple[dict[int, frozenset[int]], dict[int, int]]:
    """İşaretlenmemiş çiftleri sınıflandırır ve temsilcilerini belirler."""
    classes: dict[int, frozenset[int]] = {}
    representative_of: dict[int, int] = {}

    for representative in sorted(reachable):
        if representative in representative_of:
            continue

        members = {representative}
        for state in reachable:
            if state != representative and not marks[_ordered_pair(representative, state)]:
                members.add(state)
        classes[representative] = frozenset(members)
        for state in members:
            representative_of[state] = representative

    return classes, representative_of


def _build_minimum_dfa(
    dfa: DFA,
    classes: dict[int, frozenset[int]],
    representative_of: dict[int, int],
) -> tuple[DFA, dict[int, frozenset[int]]]:
    """Eşdeğerlik sınıflarından a, b, c keşif sırasıyla yeni DFA kurar."""
    start = representative_of[dfa.start_state]
    class_ids = {start: 0}
    pending = deque([start])
    groups: dict[int, frozenset[int]] = {}
    accept_states: set[int] = set()
    transitions: dict[tuple[int, str], int] = {}

    while pending:
        representative = pending.popleft()
        source = class_ids[representative]
        members = classes[representative]
        groups[source] = members
        if representative in dfa.accept_states:
            accept_states.add(source)

        # İşaretlenmemiş çiftler her sembolde eşdeğer hedef sınıflarına gider.
        for symbol in dfa.alphabet:
            old_target = dfa.target(representative, symbol)
            target_class = representative_of[old_target]
            if target_class not in class_ids:
                class_ids[target_class] = len(class_ids)
                pending.append(target_class)
            transitions[(source, symbol)] = class_ids[target_class]

    minimum = DFA(
        states=set(groups),
        start_state=0,
        accept_states=accept_states,
        transitions=transitions,
    )
    return minimum, groups


def minimize_dfa_with_table(dfa: DFA) -> MinimizationResult:
    """Minimum DFA ile birlikte eşdeğerlik sınıflarını ve çift işaretlerini üretir."""
    reachable = _reachable_states(dfa)
    marks = _fill_table(dfa, reachable)
    classes, representative_of = _equivalence_classes(reachable, marks)
    minimum, groups = _build_minimum_dfa(dfa, classes, representative_of)
    return MinimizationResult(
        minimum_dfa=minimum,
        groups=groups,
        pair_marks=marks,
        unreachable_states=frozenset(dfa.states - reachable),
    )


def minimize_dfa(dfa: DFA) -> tuple[DFA, dict[int, frozenset[int]]]:
    """Minimum DFA ve yeni durumlara karşılık gelen eski DFA sınıflarını döndürür.

    Ayrıntılı çıktı için minimize_dfa_with_table kullanılabilir.
    """
    result = minimize_dfa_with_table(dfa)
    return result.minimum_dfa, result.groups
