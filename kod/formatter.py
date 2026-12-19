"""Ortak veri yapılarından sıralı ve okunabilir geçiş tabloları üretir."""

from models import DFA, EPSILON, MinimizationResult, NFA, SimulationResult


def state_label(state: int, prefix: str) -> str:
    """Sayısal durum kimliğinin gösterimde kullanılacak adını verir."""
    return f"{prefix}{state}"


def state_set_label(states: set[int] | frozenset[int], prefix: str) -> str:
    """Durum kümesini sayısal kimlik sırasına göre biçimlendirir."""
    if not states:
        return "∅"
    return "{" + ", ".join(state_label(state, prefix) for state in sorted(states)) + "}"


def _state_cell(state: int, start_state: int, accept_states: set[int], prefix: str) -> str:
    start_marker = "→" if state == start_state else ""
    accept_marker = "*" if state in accept_states else ""
    return start_marker + accept_marker + state_label(state, prefix)


def nfa_table(nfa: NFA) -> list[list[str]]:
    """Başlık ve sıralı NFA geçiş satırlarını döndürür."""
    rows = [["Durum", *nfa.alphabet, "ε"]]
    for state in sorted(nfa.states):
        row = [_state_cell(state, nfa.start_state, nfa.accept_states, "q")]
        for symbol in (*nfa.alphabet, EPSILON):
            row.append(state_set_label(nfa.targets(state, symbol), "q"))
        rows.append(row)
    return rows


def dfa_table(
    dfa: DFA,
    prefix: str = "D",
    *,
    nfa_subsets: dict[int, frozenset[int]] | None = None,
) -> list[list[str]]:
    """DFA geçiş tablosunu, varsa NFA durum kümesi sütunuyla birlikte üretir.

    Minimum DFA gösteriminde prefix='M' seçilebilir.
    """
    headers = ["Durum"]
    if nfa_subsets is not None:
        headers.append("NFA durum kümesi")
    headers.extend(dfa.alphabet)
    rows = [headers]
    for state in sorted(dfa.states):
        row = [_state_cell(state, dfa.start_state, dfa.accept_states, prefix)]
        if nfa_subsets is not None:
            row.append(state_set_label(nfa_subsets[state], "q"))
        for symbol in dfa.alphabet:
            row.append(state_label(dfa.target(state, symbol), prefix))
        rows.append(row)
    return rows


def dfa_subsets_table(dfa: DFA, nfa_subsets: dict[int, frozenset[int]]) -> list[list[str]]:
    """Her DFA durumunun NFA alt kümesini ayrı bir tabloda gösterir."""
    rows = [["DFA durumu", "NFA durum kümesi"]]
    for state in sorted(dfa.states):
        rows.append([
            _state_cell(state, dfa.start_state, dfa.accept_states, "D"),
            state_set_label(nfa_subsets[state], "q"),
        ])
    return rows


def distinguishability_table(result: MinimizationResult) -> list[list[str]]:
    """Alt üçgende X (ayırt edilebilir) ve = (eşdeğer) çiftleri gösterir."""
    states = sorted(state for group in result.groups.values() for state in group)
    rows = [["Durum", *(state_label(state, "D") for state in states)]]

    for left in states:
        row = [state_label(left, "D")]
        for right in states:
            if left == right:
                row.append("—")
            elif left < right:
                row.append("")
            else:
                row.append("X" if result.pair_marks[(right, left)] else "=")
        rows.append(row)

    return rows


def minimization_groups_table(result: MinimizationResult) -> list[list[str]]:
    """Her minimum DFA durumunun eski DFA eşdeğerlik sınıfını gösterir."""
    minimum = result.minimum_dfa
    rows = [["Minimum DFA durumu", "DFA durum grubu"]]
    for state in sorted(minimum.states):
        rows.append([
            _state_cell(state, minimum.start_state, minimum.accept_states, "M"),
            state_set_label(result.groups[state], "D"),
        ])
    return rows


def simulation_steps_table(result: SimulationResult) -> list[list[str]]:
    """Başlangıç ve tamamlanan her minimum DFA geçişi için bir satır üretir."""
    rows = [["Adım", "Sembol", "Önceki durum", "Sonraki durum"]]
    rows.append(["0", "—", "—", state_label(result.start_state, "M")])
    for index, symbol in enumerate(result.read_symbols, start=1):
        rows.append([
            str(index),
            symbol,
            state_label(result.state_trace[index - 1], "M"),
            state_label(result.state_trace[index], "M"),
        ])
    return rows


def format_table(rows: list[list[str]]) -> str:
    """Başlık ve satırları konsolda gösterilebilen hizalı bir metne dönüştürür."""
    widths = [
        max(len(row[column]) for row in rows)
        for column in range(len(rows[0]))
    ]
    lines = []
    for index, row in enumerate(rows):
        cells = [cell.ljust(width) for cell, width in zip(row, widths)]
        lines.append(" | ".join(cells).rstrip())
        if index == 0:
            lines.append("-+-".join("-" * width for width in widths))
    return "\n".join(lines)
