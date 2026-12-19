"""Automata Studio. Dönüşüm ve simülasyon algoritmaları modüllerinden çağrılır."""

import tkinter as tk
from tkinter import font, ttk

from formatter import (
    dfa_table, distinguishability_table, minimization_groups_table,
    nfa_table, simulation_steps_table, state_set_label,
)
from minimizer import minimize_dfa_with_table
from regex_parser import parse_regex
from simulator import simulate_word
from subset_construction import to_dfa
from thompson import build_nfa


EXAMPLES = ("(a|b)*abb", "a(b|c)+a?", "(ab|c)*b", "a*", "(a|b|c)*")


class Table(ttk.Frame):
    """İki yönde kaydırılan, içerik genişliğine göre ölçülen ortak tablo."""

    def __init__(self, parent):
        super().__init__(parent)
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        self.tree = ttk.Treeview(self, show="headings", selectmode="browse")
        vertical = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        horizontal = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vertical.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")
        self.tree.tag_configure("alternate", background="#f3f7fc")

    def clear(self):
        self.tree.delete(*self.tree.get_children())
        self.tree.configure(columns=())

    def populate(self, rows):
        self.clear()
        columns = [str(index) for index in range(len(rows[0]))]
        self.tree.configure(columns=columns)
        cell_font = font.nametofont("TkDefaultFont")
        for index, column in enumerate(columns):
            width = max(cell_font.measure(row[index]) for row in rows) + 36
            self.tree.heading(column, text=rows[0][index], anchor="w")
            self.tree.column(column, width=max(90, width), minwidth=75, stretch=True)
        for index, row in enumerate(rows[1:]):
            tags = ("alternate",) if index % 2 else ()
            self.tree.insert("", "end", iid=str(index), values=row, tags=tags)
        self.tree.xview_moveto(0)
        self.tree.yview_moveto(0)


class AutomataStudio:
    """Dönüşüm sonuçlarını ve minimum DFA simülasyonunu yöneten pencere."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.minimum = None
        self.simulation_result = None
        self.current_step = 0
        self.expression = tk.StringVar()
        self.word = tk.StringVar()
        self.status = tk.StringVar(value="Bir düzenli ifade girin veya hazır örnek seçin.")
        self.nfa_info = tk.StringVar(value="NFA sonuçları burada gösterilecek.")
        self.postfix_info = tk.StringVar(value="Postfix —")
        self.dfa_info = tk.StringVar(value="DFA sonuçları burada gösterilecek.")
        self.minimum_info = tk.StringVar(value="Minimum DFA sonuçları burada gösterilecek.")
        self.feedback = tk.StringVar(value="Simülasyon için önce bir ifade dönüştürün.")
        self.simulation_info = tk.StringVar(value="")
        self.step_info = tk.StringVar(value="")
        self._configure_style()
        self._build_window()
        self.expression.trace_add("write", self._expression_changed)
        self.word.trace_add("write", self._word_changed)

    def _configure_style(self):
        self.root.title("Automata Studio")
        self.root.geometry("1220x900")
        self.root.minsize(1000, 800)
        self.root.configure(background="#f3f6fb")
        font.nametofont("TkDefaultFont").configure(family="Segoe UI", size=10)
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure(".", font=("Segoe UI", 10), background="#f3f6fb", foreground="#24334a")
        style.configure("TFrame", background="#f3f6fb")
        style.configure("TLabel", padding=(0, 2))
        style.configure("Title.TLabel", font=("Segoe UI", 23, "bold"), foreground="#163d75")
        style.configure("Muted.TLabel", foreground="#596b81")
        style.configure("Section.TLabel", font=("Segoe UI", 11, "bold"))
        style.configure("TButton", padding=(14, 8), background="#e7edf6", borderwidth=0)
        style.map("TButton", background=[("active", "#d8e5f6")])
        style.configure("Primary.TButton", background="#2563eb", foreground="white")
        style.map("Primary.TButton", background=[("disabled", "#9bafd0"), ("active", "#1d4ed8")])
        style.configure("TEntry", padding=8, fieldbackground="white")
        style.configure("TCombobox", padding=6, fieldbackground="white")
        style.configure("TNotebook", borderwidth=0, tabmargins=(0, 6, 0, 0))
        style.configure("TNotebook.Tab", padding=(22, 11), background="#e6edf7")
        style.map("TNotebook.Tab", background=[("selected", "white")], foreground=[("selected", "#1d4ed8")])
        style.configure("Treeview", background="white", fieldbackground="white", rowheight=31, borderwidth=0)
        style.configure("Treeview.Heading", background="#e8eff9", font=("Segoe UI", 10, "bold"), padding=8)
        style.map("Treeview", background=[("selected", "#2563eb")], foreground=[("selected", "white")])

    def _build_window(self):
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        body = ttk.Frame(self.root, padding=24)
        body.grid(sticky="nsew")
        body.columnconfigure(0, weight=1)
        body.rowconfigure(3, weight=1)
        ttk.Label(body, text="Automata Studio", style="Title.TLabel").grid(sticky="w")
        ttk.Label(body, text="Düzenli ifadeden minimum DFA’ya", style="Muted.TLabel").grid(sticky="w", pady=(0, 14))
        controls = ttk.Frame(body)
        controls.grid(row=2, sticky="ew")
        controls.columnconfigure(0, weight=1)
        ttk.Label(controls, text="Düzenli ifade", style="Section.TLabel").grid(row=0, column=0, sticky="w")
        self.regex_entry = ttk.Entry(controls, textvariable=self.expression, font=("Consolas", 13))
        self.regex_entry.grid(row=1, column=0, sticky="ew", pady=(3, 8))
        self.regex_entry.bind("<Return>", lambda event: self.convert())
        self.convert_button = ttk.Button(controls, text="Dönüştür", style="Primary.TButton", command=self.convert)
        self.convert_button.grid(row=1, column=1, padx=(12, 8))
        self.clear_button = ttk.Button(controls, text="Temizle", command=self.clear)
        self.clear_button.grid(row=1, column=2)
        ttk.Label(controls, text="Alfabe a, b, c    •    İşlemler |  *  +  ?  ( )    •    Birleştirme için art arda yazın", style="Muted.TLabel").grid(row=2, column=0, columnspan=3, sticky="w")
        examples_row = ttk.Frame(controls)
        examples_row.grid(row=3, column=0, columnspan=3, sticky="w", pady=(8, 4))
        ttk.Label(examples_row, text="Hazır örnekler").pack(side="left", padx=(0, 10))
        self.examples = ttk.Combobox(examples_row, values=EXAMPLES, state="readonly", width=28)
        self.examples.pack(side="left")
        self.examples.bind("<<ComboboxSelected>>", self._choose_example)
        self.notebook = ttk.Notebook(body)
        self.notebook.grid(row=3, sticky="nsew", pady=(8, 10))
        tabs = []
        for title in ("NFA", "DFA", "Minimum DFA", "Simülasyon"):
            tab = ttk.Frame(self.notebook, padding=16)
            tab.columnconfigure(0, weight=1)
            self.notebook.add(tab, text=title)
            tabs.append(tab)
        self._summary(tabs[0], self.nfa_info)
        # Uzun postfix dizisi tablo yüksekliğini tüketmeden yatay incelenebilir.
        postfix_entry = ttk.Entry(tabs[0], textvariable=self.postfix_info, state="readonly")
        postfix_entry.grid(row=1, sticky="ew", pady=(0, 6))
        tabs[0].rowconfigure(2, weight=1)
        self.nfa_table = Table(tabs[0])
        self.nfa_table.grid(row=2, sticky="nsew", pady=(10, 0))
        self._summary(tabs[1], self.dfa_info)
        tabs[1].rowconfigure(1, weight=1)
        self.dfa_table = Table(tabs[1])
        self.dfa_table.grid(row=1, sticky="nsew", pady=(10, 0))
        self._summary(tabs[2], self.minimum_info)
        tabs[2].rowconfigure(1, weight=1)
        panes = ttk.Panedwindow(tabs[2], orient="horizontal")
        panes.grid(row=1, sticky="nsew", pady=(10, 0))
        self.minimum_table = self._table_section(panes, "Minimum DFA geçişleri")
        lower = ttk.Panedwindow(panes, orient="vertical")
        panes.add(lower, weight=1)
        self.groups_table = self._table_section(lower, "Birleştirilen durum grupları")
        self.marks_table = self._table_section(lower, "Ayırt edilebilirlik · X farklı, = eşdeğer")
        self._build_simulation(tabs[3])
        self.tables = (self.nfa_table, self.dfa_table, self.minimum_table, self.groups_table, self.marks_table, self.steps_table)
        status_label = ttk.Label(body, textvariable=self.status, style="Muted.TLabel", wraplength=1080)
        status_label.grid(row=4, sticky="ew")
        status_label.bind("<Configure>", lambda event: status_label.configure(wraplength=max(100, event.width)))
        ttk.Label(body, text="→ başlangıç    * kabul    ε epsilon    ∅ boş küme", style="Muted.TLabel").grid(row=5, sticky="w")
        self.regex_entry.focus_set()

    def _summary(self, parent, variable, row=0):
        label = ttk.Label(parent, textvariable=variable, wraplength=1000)
        label.grid(row=row, sticky="ew", pady=(0, 6))
        label.bind("<Configure>", lambda event: label.configure(wraplength=max(100, event.width)))

    def _table_section(self, panes, title):
        section = ttk.Frame(panes)
        section.columnconfigure(0, weight=1)
        section.rowconfigure(1, weight=1)
        ttk.Label(section, text=title, style="Section.TLabel").grid(sticky="w", pady=(0, 8))
        table = Table(section)
        table.grid(row=1, sticky="nsew")
        panes.add(section, weight=1)
        return table

    def _build_simulation(self, tab):
        tab.rowconfigure(4, weight=1)
        controls = ttk.Frame(tab)
        controls.grid(sticky="ew")
        controls.columnconfigure(0, weight=1)
        ttk.Label(controls, text="Kelime · boş kelime için alanı boş bırakın", style="Section.TLabel").grid(sticky="w")
        self.word_entry = ttk.Entry(controls, textvariable=self.word, font=("Consolas", 12))
        self.word_entry.grid(row=1, column=0, sticky="ew", pady=(5, 10))
        self.word_entry.bind("<Return>", lambda event: self.simulate())
        self.simulate_button = ttk.Button(controls, text="Simüle et", style="Primary.TButton", command=self.simulate, state="disabled")
        self.simulate_button.grid(row=1, column=1, padx=10)
        self.empty_button = ttk.Button(controls, text="Boş kelime (ε)", command=self.simulate_empty, state="disabled")
        self.empty_button.grid(row=1, column=2)
        self.feedback_label = ttk.Label(tab, textvariable=self.feedback, font=("Segoe UI", 12, "bold"), wraplength=1000)
        self.feedback_label.grid(row=1, sticky="ew", pady=(0, 10))
        self.feedback_label.bind("<Configure>", lambda event: self.feedback_label.configure(wraplength=max(100, event.width)))
        self._summary(tab, self.simulation_info, row=2)
        navigation = ttk.Frame(tab)
        navigation.grid(row=3, sticky="ew", pady=(0, 10))
        self.restart_button = ttk.Button(navigation, text="Baştan", command=lambda: self.select_step(0), state="disabled")
        self.back_button = ttk.Button(navigation, text="← Geri", command=lambda: self.select_step(self.current_step - 1), state="disabled")
        self.next_button = ttk.Button(navigation, text="İleri →", command=lambda: self.select_step(self.current_step + 1), state="disabled")
        for button in (self.restart_button, self.back_button, self.next_button):
            button.pack(side="left", padx=(0, 6))
        ttk.Label(navigation, textvariable=self.step_info).pack(side="left", padx=10)
        self.steps_table = Table(tab)
        self.steps_table.grid(row=4, sticky="nsew")

    def _reset_simulation(self):
        self.simulation_result = None
        self.steps_table.clear()
        self.simulation_info.set("")
        self.step_info.set("")
        self.feedback.set("Kelime girin veya boş kelimeyi test edin." if self.minimum else "Simülasyon için önce bir ifade dönüştürün.")
        self.feedback_label.configure(foreground="#24334a")
        for button in (self.back_button, self.next_button, self.restart_button):
            button.configure(state="disabled")

    def _expression_changed(self, *_):
        # Girdi değişir değişmez eski sonuçlar geçersizleşir.
        self.minimum = None
        for table in self.tables:
            table.clear()
        self.nfa_info.set("NFA sonuçları burada gösterilecek.")
        self.postfix_info.set("Postfix —")
        self.dfa_info.set("DFA sonuçları burada gösterilecek.")
        self.minimum_info.set("Minimum DFA sonuçları burada gösterilecek.")
        self._reset_simulation()
        self.simulate_button.configure(state="disabled")
        self.empty_button.configure(state="disabled")
        self.status.set("Güncel ifadeyi dönüştürün.")

    def _word_changed(self, *_):
        self._reset_simulation()

    def _choose_example(self, _event=None):
        self.expression.set(self.examples.get())
        self.convert()

    def clear(self):
        self.expression.set("")
        self.word.set("")
        self.examples.set("")
        self.status.set("Bir düzenli ifade girin veya hazır örnek seçin.")
        self.regex_entry.focus_set()

    def convert(self):
        self._expression_changed()
        try:
            postfix = parse_regex(self.expression.get())
            nfa = build_nfa(postfix)
            dfa, subsets = to_dfa(nfa)
            result = minimize_dfa_with_table(dfa)
        except (ValueError, MemoryError, RecursionError) as error:
            self.status.set(f"Dönüşüm tamamlanamadı. {error or 'İfade mevcut kaynaklarla işlenemedi.'}")
            return
        self.minimum = result.minimum_dfa
        self.nfa_info.set(self._automaton_info(nfa, "q"))
        self.postfix_info.set("Postfix   " + " ".join(postfix))
        self.nfa_table.populate(nfa_table(nfa))
        trap = next((state for state, subset in subsets.items() if not subset), None)
        trap_text = "Tuzak yok" if trap is None else f"Tuzak D{trap} = ∅"
        self.dfa_info.set(self._automaton_info(dfa, "D") + "    •    " + trap_text)
        self.dfa_table.populate(dfa_table(dfa, nfa_subsets=subsets))
        minimum_trap = ""
        if trap is not None:
            state = next(state for state, group in result.groups.items() if trap in group)
            minimum_trap = f"    •    Tuzak M{state}"
        complete = all((state, symbol) in self.minimum.transitions for state in self.minimum.states for symbol in ("a", "b", "c"))
        self.minimum_info.set(
            f"Durum sayısı {dfa.state_count} → {self.minimum.state_count}    •    Tam DFA {'Evet' if complete else 'Hayır'}{minimum_trap}\n"
            + self._automaton_info(self.minimum, "M")
        )
        self.minimum_table.populate(dfa_table(self.minimum, prefix="M"))
        self.groups_table.populate(minimization_groups_table(result))
        self.marks_table.populate(distinguishability_table(result))
        self.simulate_button.configure(state="normal")
        self.empty_button.configure(state="normal")
        self._reset_simulation()
        self.status.set(f"Dönüşüm tamamlandı. {nfa.state_count} NFA → {dfa.state_count} DFA → {self.minimum.state_count} minimum DFA durumu.")

    @staticmethod
    def _automaton_info(automaton, prefix):
        return f"{automaton.state_count} durum    •    Başlangıç {prefix}{automaton.start_state}    •    Kabul {state_set_label(automaton.accept_states, prefix)}"

    def simulate_empty(self):
        self.word.set("")
        self.simulate()

    def simulate(self):
        if self.minimum is None:
            return
        result = simulate_word(self.minimum, self.word.get())
        self.simulation_result = result
        self.steps_table.populate(simulation_steps_table(result))
        self.simulation_info.set(
            f"Kelime {result.word!r}" + (" (ε)" if not result.word else "")
            + f"    •    Başlangıç M{result.start_state}    •    Son durum M{result.final_state}\n"
            + f"Okunan semboller   {' '.join(result.read_symbols) or 'ε'}"
        )
        if result.invalid_index is not None:
            index = result.invalid_index
            self.feedback.set(f"RED · Geçersiz karakter {result.word[index]!r}, konum {index + 1}. Alfabe a, b, c.")
        else:
            self.feedback.set("KABUL · Kelime bu dile aittir." if result.accepted else "RED · Kelime bu dile ait değildir.")
        self.feedback_label.configure(foreground="#167347" if result.accepted else "#b42318")
        self.select_step(0)

    def select_step(self, step):
        if self.simulation_result is None:
            return
        last = len(self.simulation_result.state_trace) - 1
        self.current_step = max(0, min(step, last))
        item = str(self.current_step)
        self.steps_table.tree.selection_set(item)
        self.steps_table.tree.see(item)
        state = self.simulation_result.state_trace[self.current_step]
        self.step_info.set(f"Adım {self.current_step} / {last}    •    Durum M{state}")
        self.back_button.configure(state="normal" if self.current_step else "disabled")
        self.restart_button.configure(state="normal" if self.current_step else "disabled")
        self.next_button.configure(state="normal" if self.current_step < last else "disabled")


def run_gui() -> None:
    """Automata Studio penceresini başlatır."""
    root = tk.Tk()
    AutomataStudio(root)
    root.mainloop()


if __name__ == "__main__":
    run_gui()
