"""Postfix dizisinden Thompson yapısı ile epsilon-NFA oluşturur."""

from dataclasses import dataclass

from models import ALPHABET, EPSILON, NFA
from regex_parser import CONCATENATION


TransitionMap = dict[tuple[int, str | None], set[int]]


@dataclass(frozen=True)
class _Fragment:
    """Ortak geçiş grafiğindeki bir Thompson parçasının giriş ve çıkışı."""

    start_state: int
    end_state: int


def _new_fragment(states: set[int]) -> _Fragment:
    # Durumlar sıfırdan başlayıp ardışık eklenir ve hiçbir durum silinmez.
    start = len(states)
    end = start + 1
    states.update((start, end))
    return _Fragment(start, end)


def _add_transition(
    transitions: TransitionMap, source: int, symbol: str | None, target: int
) -> None:
    # Aynı kaynak ve sembolde var olan hedefleri koru.
    transitions.setdefault((source, symbol), set()).add(target)


def _literal(symbol: str, states: set[int], transitions: TransitionMap) -> _Fragment:
    fragment = _new_fragment(states)
    _add_transition(transitions, fragment.start_state, symbol, fragment.end_state)
    return fragment


def _concatenate(left: _Fragment, right: _Fragment, transitions: TransitionMap) -> _Fragment:
    _add_transition(transitions, left.end_state, EPSILON, right.start_state)
    return _Fragment(left.start_state, right.end_state)


def _union(
    left: _Fragment, right: _Fragment, states: set[int], transitions: TransitionMap
) -> _Fragment:
    fragment = _new_fragment(states)
    _add_transition(transitions, fragment.start_state, EPSILON, left.start_state)
    _add_transition(transitions, fragment.start_state, EPSILON, right.start_state)
    _add_transition(transitions, left.end_state, EPSILON, fragment.end_state)
    _add_transition(transitions, right.end_state, EPSILON, fragment.end_state)
    return fragment


def _star(part: _Fragment, states: set[int], transitions: TransitionMap) -> _Fragment:
    fragment = _new_fragment(states)
    _add_transition(transitions, fragment.start_state, EPSILON, part.start_state)
    _add_transition(transitions, fragment.start_state, EPSILON, fragment.end_state)
    _add_transition(transitions, part.end_state, EPSILON, part.start_state)
    _add_transition(transitions, part.end_state, EPSILON, fragment.end_state)
    return fragment


def _plus(part: _Fragment, states: set[int], transitions: TransitionMap) -> _Fragment:
    fragment = _new_fragment(states)
    _add_transition(transitions, fragment.start_state, EPSILON, part.start_state)
    _add_transition(transitions, part.end_state, EPSILON, part.start_state)
    _add_transition(transitions, part.end_state, EPSILON, fragment.end_state)
    return fragment


def _optional(part: _Fragment, states: set[int], transitions: TransitionMap) -> _Fragment:
    fragment = _new_fragment(states)
    _add_transition(transitions, fragment.start_state, EPSILON, part.start_state)
    _add_transition(transitions, fragment.start_state, EPSILON, fragment.end_state)
    _add_transition(transitions, part.end_state, EPSILON, fragment.end_state)
    return fragment


def build_nfa(postfix: list[str]) -> NFA:
    """Thompson parçalarını birleştirerek tamamlanmış NFA'yı döndürür.

    Durum kimlikleri her yeni dönüşüm için sıfırdan başlayacak ve
    geçişler yerel veri yapılarında tamamlandıktan sonra NFA kurulacak.
    """
    states: set[int] = set()
    transitions: TransitionMap = {}
    stack: list[_Fragment] = []
    unary_operations = {"*": _star, "+": _plus, "?": _optional}

    for position, token in enumerate(postfix, start=1):
        if token in ALPHABET:
            stack.append(_literal(token, states, transitions))
        elif token in (CONCATENATION, "|"):
            if len(stack) < 2:
                raise ValueError(f"Postfix konum {position}: {token} için iki operand gerekir.")

            # Yığından önce sağ, ardından sol operand çıkarılır.
            right = stack.pop()
            left = stack.pop()
            if token == CONCATENATION:
                result = _concatenate(left, right, transitions)
            else:
                result = _union(left, right, states, transitions)
            stack.append(result)
        elif token in unary_operations:
            if not stack:
                raise ValueError(f"Postfix konum {position}: {token} için operand gerekir.")
            part = stack.pop()
            operation = unary_operations[token]
            stack.append(operation(part, states, transitions))
        else:
            raise ValueError(f"Postfix konum {position}: Geçersiz token {token!r}.")

    if len(stack) != 1:
        raise ValueError("Postfix dizi sonunda tam olarak bir NFA parçası kalmalıdır.")

    fragment = stack.pop()
    return NFA(
        states=states,
        start_state=fragment.start_state,
        accept_states={fragment.end_state},
        transitions=transitions,
    )
