"""NFA, DFA ve simülasyon için arayüzden bağımsız ortak veri yapıları."""

from dataclasses import dataclass, field


ALPHABET = ("a", "b", "c")
# Epsilon, girdi alfabesinin bir sembolü değildir.
EPSILON = None


def _validate_states(
    alphabet: tuple[str, ...],
    states: set[int],
    start_state: int,
    accept_states: set[int],
) -> None:
    """Her iki otomatın ortak yapısal koşullarını denetler."""
    if alphabet != ALPHABET:
        raise ValueError("Alfabe sırasıyla a, b ve c olmalıdır.")
    if any(type(state) is not int or state < 0 for state in states):
        raise ValueError("Durum kimlikleri negatif olmayan tam sayılar olmalıdır.")
    if type(start_state) is not int or start_state not in states:
        raise ValueError("Başlangıç durumu, durum kümesinde bulunmalıdır.")
    if any(type(state) is not int or state not in states for state in accept_states):
        raise ValueError("Tüm kabul durumları, durum kümesinde bulunmalıdır.")


@dataclass
class NFA:
    """Bir sembol veya epsilon için birden fazla hedef içerebilen otomat."""

    states: set[int]
    start_state: int
    accept_states: set[int]
    transitions: dict[tuple[int, str | None], set[int]] = field(default_factory=dict)
    alphabet: tuple[str, ...] = ALPHABET

    def __post_init__(self) -> None:
        _validate_states(
            self.alphabet, self.states, self.start_state, self.accept_states
        )

        for (source, symbol), targets in self.transitions.items():
            if type(source) is not int or source not in self.states:
                raise ValueError(f"Tanımsız NFA kaynak durumu: {source}")
            if symbol is not EPSILON and symbol not in self.alphabet:
                raise ValueError(f"Geçersiz NFA geçiş sembolü: {symbol}")
            if not isinstance(targets, set):
                raise ValueError("NFA geçiş hedefleri küme olmalıdır.")
            if any(
                type(target) is not int or target not in self.states
                for target in targets
            ):
                raise ValueError("NFA geçiş hedefleri tanımlı durumların kümesi olmalıdır.")

    @property
    def state_count(self) -> int:
        return len(self.states)

    def targets(self, state: int, symbol: str | None) -> set[int]:
        """Bir geçişin hedef kümesini, geçiş yoksa boş kümeyi döndürür."""
        return self.transitions.get((state, symbol), set()).copy()


@dataclass
class DFA:
    """Her durum ve alfabe sembolü için tek hedefi olan tam otomat."""

    states: set[int]
    start_state: int
    accept_states: set[int]
    transitions: dict[tuple[int, str], int]
    alphabet: tuple[str, ...] = ALPHABET

    def __post_init__(self) -> None:
        _validate_states(
            self.alphabet, self.states, self.start_state, self.accept_states
        )

        # Tam bir DFA'da geçiş anahtarları durumlar ile alfabenin çarpımıdır.
        required_keys = {
            (state, symbol)
            for state in self.states
            for symbol in self.alphabet
        }
        if self.transitions.keys() != required_keys:
            raise ValueError("DFA her durum ve a, b, c sembolü için bir geçiş içermelidir.")

        for (source, _), target in self.transitions.items():
            if type(source) is not int:
                raise ValueError("DFA kaynak durumu tam sayı kimliği olmalıdır.")
            if type(target) is not int or target not in self.states:
                raise ValueError("Her DFA geçişi tanımlı tek bir durum hedeflemelidir.")

    @property
    def state_count(self) -> int:
        return len(self.states)

    def target(self, state: int, symbol: str) -> int:
        """Tanımlı bir DFA geçişinin tek hedefini döndürür."""
        return self.transitions[(state, symbol)]


@dataclass
class MinimizationResult:
    """Minimum DFA, eski durum grupları ve tablo doldurma sonuçları."""

    minimum_dfa: DFA
    groups: dict[int, frozenset[int]]
    pair_marks: dict[tuple[int, int], bool]
    unreachable_states: frozenset[int]


@dataclass
class SimulationResult:
    """Minimum DFA üzerinde okunan kelime, durum izi ve kabul/red kararı."""

    word: str
    state_trace: list[int]
    accepted: bool
    invalid_index: int | None = None

    @property
    def start_state(self) -> int:
        return self.state_trace[0]

    @property
    def read_symbols(self) -> str:
        """Geçerli geçişleri tamamlanan kelime öneki."""
        return self.word[:len(self.state_trace) - 1]

    @property
    def final_state(self) -> int:
        """Simülasyon sırasında ulaşılan son durum."""
        return self.state_trace[-1]
