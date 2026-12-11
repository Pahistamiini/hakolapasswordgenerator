import math
import string
import secrets
import customtkinter as ctk

APP_NAME = "Hakola Password Generator"
APP_VERSION = "v0.2.0"

AMBIGUOUS_CHARS = set("0Oo1lI")
SYMBOLS = "!@#$%^&*()-_=+[]{}:,.?"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class HakolaPasswordGeneratorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} {APP_VERSION}")
        self.geometry("600x610")
        self.resizable(False, False)

        self.hidden_var = ctk.BooleanVar(value=False)

        self._build_ui()
        self.generate_all()

    def _build_ui(self):
        pad = {"padx": 16, "pady": 6}

        # Otsikko ja versio
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=16, pady=(14, 2))

        title_lbl = ctk.CTkLabel(header_frame, text=APP_NAME, font=("Segoe UI", 20, "bold"))
        title_lbl.pack(side="left")

        ver_lbl = ctk.CTkLabel(header_frame, text=APP_VERSION, font=("Consolas", 13), text_color="#888888")
        ver_lbl.pack(side="right", anchor="s", pady=(0, 2))

        # Pääsalasana + piilotus + kopiointi + uusi
        out_frame = ctk.CTkFrame(self)
        out_frame.pack(fill="x", **pad)

        self.result_entry = ctk.CTkEntry(
            out_frame,
            font=("Consolas", 15),
            height=38,
            justify="center",
        )
        self.result_entry.pack(side="left", fill="x", expand=True, padx=(10, 6), pady=10)

        self.toggle_btn = ctk.CTkButton(
            out_frame,
            text="Piilota",
            width=75,
            height=38,
            fg_color="#3a3f4b",
            hover_color="#2b2f38",
            command=self.toggle_visibility,
        )
        self.toggle_btn.pack(side="left", padx=(0, 6), pady=10)

        self.copy_btn = ctk.CTkButton(
            out_frame,
            text="Kopioi",
            width=80,
            height=38,
            command=lambda: self.copy_to_clipboard(self.result_entry.get()),
        )
        self.copy_btn.pack(side="left", padx=(0, 6), pady=10)

        self.regen_btn = ctk.CTkButton(
            out_frame,
            text="Uusi",
            width=70,
            height=38,
            fg_color="#2b4c7e",
            hover_color="#1f385e",
            command=self.generate_all,
        )
        self.regen_btn.pack(side="left", padx=(0, 10), pady=10)

        # Vahvuusmittari
        strength_frame = ctk.CTkFrame(self)
        strength_frame.pack(fill="x", **pad)

        top_str = ctk.CTkFrame(strength_frame, fg_color="transparent")
        top_str.pack(fill="x", padx=12, pady=(8, 2))

        ctk.CTkLabel(top_str, text="Vahvuus:", font=("Segoe UI", 12, "bold")).pack(side="left")
        self.strength_text_lbl = ctk.CTkLabel(top_str, text="-", font=("Segoe UI", 12, "bold"))
        self.strength_text_lbl.pack(side="right")

        self.strength_bar = ctk.CTkProgressBar(strength_frame, height=10)
        self.strength_bar.pack(fill="x", padx=12, pady=(2, 10))
        self.strength_bar.set(0)

        # Pituus ja kappalemäärä
        len_frame = ctk.CTkFrame(self)
        len_frame.pack(fill="x", **pad)

        self.len_label = ctk.CTkLabel(len_frame, text="Pituus: 16 merkkiä", font=("Segoe UI", 13))
        self.len_label.pack(anchor="w", padx=12, pady=(8, 2))

        self.len_slider = ctk.CTkSlider(
            len_frame,
            from_=6,
            to=64,
            number_of_steps=58,
            command=self._on_length_change,
        )
        self.len_slider.set(16)
        self.len_slider.pack(fill="x", padx=12, pady=(2, 8))

        count_row = ctk.CTkFrame(len_frame, fg_color="transparent")
        count_row.pack(fill="x", padx=12, pady=(0, 10))

        ctk.CTkLabel(count_row, text="Salasanoja kerralla:", font=("Segoe UI", 12)).pack(side="left")
        self.count_menu = ctk.CTkOptionMenu(
            count_row,
            values=["1", "5", "10"],
            width=80,
            command=lambda _v: self.generate_all(),
        )
        self.count_menu.set("5")
        self.count_menu.pack(side="left", padx=(10, 0))

        # Merkkivalinnat
        opts_frame = ctk.CTkFrame(self)
        opts_frame.pack(fill="x", **pad)

        self.upper_var = ctk.BooleanVar(value=True)
        self.lower_var = ctk.BooleanVar(value=True)
        self.digits_var = ctk.BooleanVar(value=True)
        self.symbols_var = ctk.BooleanVar(value=True)
        self.no_ambiguous_var = ctk.BooleanVar(value=False)

        ctk.CTkCheckBox(
            opts_frame, text="Isot kirjaimet (A-Z)", variable=self.upper_var, command=self.generate_all
        ).grid(row=0, column=0, padx=14, pady=(10, 4), sticky="w")

        ctk.CTkCheckBox(
            opts_frame, text="Pienet kirjaimet (a-z)", variable=self.lower_var, command=self.generate_all
        ).grid(row=0, column=1, padx=14, pady=(10, 4), sticky="w")

        ctk.CTkCheckBox(
            opts_frame, text="Numerot (0-9)", variable=self.digits_var, command=self.generate_all
        ).grid(row=1, column=0, padx=14, pady=4, sticky="w")

        ctk.CTkCheckBox(
            opts_frame, text="Erikoismerkit (!@#...)", variable=self.symbols_var, command=self.generate_all
        ).grid(row=1, column=1, padx=14, pady=4, sticky="w")

        ctk.CTkCheckBox(
            opts_frame,
            text="Ei sekavia merkkejä (0, O, o, 1, l, I)",
            variable=self.no_ambiguous_var,
            command=self.generate_all,
        ).grid(row=2, column=0, columnspan=2, padx=14, pady=(4, 10), sticky="w")

        # Usean salasanan lista
        list_frame = ctk.CTkFrame(self)
        list_frame.pack(fill="both", expand=True, **pad)

        list_header = ctk.CTkFrame(list_frame, fg_color="transparent")
        list_header.pack(fill="x", padx=12, pady=(8, 2))

        ctk.CTkLabel(list_header, text="Vaihtoehdot (klikkaa riviä siirtääksesi ylös):", font=("Segoe UI", 12)).pack(
            side="left"
        )

        self.copy_all_btn = ctk.CTkButton(
            list_header,
            text="Kopioi kaikki",
            width=105,
            height=26,
            fg_color="#3a3f4b",
            hover_color="#2b2f38",
            command=self.copy_all_passwords,
        )
        self.copy_all_btn.pack(side="right")

        self.multi_box = ctk.CTkTextbox(list_frame, font=("Consolas", 13), height=110)
        self.multi_box.pack(fill="both", expand=True, padx=12, pady=(4, 10))
        self.multi_box.bind("<ButtonRelease-1>", self._on_line_click)

        # Tilarivi
        self.status_label = ctk.CTkLabel(self, text="Valmis", anchor="w", text_color="#a0a0a0")
        self.status_label.pack(fill="x", padx=18, pady=(2, 10))

    def _on_length_change(self, value):
        length = int(round(float(value)))
        self.len_label.configure(text=f"Pituus: {length} merkkiä")
        self.generate_all()

    def _filter_chars(self, chars: str) -> str:
        if not self.no_ambiguous_var.get():
            return chars
        return "".join(c for c in chars if c not in AMBIGUOUS_CHARS)

    def _build_pools(self):
        pools = []
        if self.upper_var.get():
            p = self._filter_chars(string.ascii_uppercase)
            if p:
                pools.append(p)
        if self.lower_var.get():
            p = self._filter_chars(string.ascii_lowercase)
            if p:
                pools.append(p)
        if self.digits_var.get():
            p = self._filter_chars(string.digits)
            if p:
                pools.append(p)
        if self.symbols_var.get():
            p = self._filter_chars(SYMBOLS)
            if p:
                pools.append(p)
        return pools

    def _create_single_password(self, length: int, pools: list[str]) -> str:
        chars = []
        for pool in pools:
            if len(chars) < length:
                chars.append(secrets.choice(pool))

        all_chars = "".join(pools)
        while len(chars) < length:
            chars.append(secrets.choice(all_chars))

        secrets.SystemRandom().shuffle(chars)
        return "".join(chars)

    def _update_strength(self, length: int, pool_size: int):
        if length <= 0 or pool_size <= 1:
            self.strength_bar.set(0)
            self.strength_text_lbl.configure(text="Ei arviota", text_color="#a0a0a0")
            return

        entropy = length * math.log2(pool_size)
        ratio = min(1.0, max(0.05, entropy / 128.0))
        self.strength_bar.set(ratio)

        if entropy < 50:
            label, color = f"Heikko (~{int(entropy)} bittiä)", "#d9534f"
        elif entropy < 75:
            label, color = f"Kohtalainen (~{int(entropy)} bittiä)", "#f0ad4e"
        elif entropy < 105:
            label, color = f"Vahva (~{int(entropy)} bittiä)", "#5cb85c"
        else:
            label, color = f"Erittäin vahva (~{int(entropy)} bittiä)", "#4ea8de"

        self.strength_bar.configure(progress_color=color)
        self.strength_text_lbl.configure(text=label, text_color=color)

    def _apply_mask_state(self):
        if self.hidden_var.get():
            self.result_entry.configure(show="*")
            self.toggle_btn.configure(text="Näytä")
        else:
            self.result_entry.configure(show="")
            self.toggle_btn.configure(text="Piilota")

    def toggle_visibility(self):
        self.hidden_var.set(not self.hidden_var.get())
        self._apply_mask_state()

    def generate_all(self):
        length = int(round(float(self.len_slider.get())))
        pools = self._build_pools()

        if not pools:
            self.result_entry.delete(0, "end")
            self.multi_box.delete("1.0", "end")
            self._update_strength(0, 0)
            self.status_label.configure(text="Valitse vähintään yksi merkkiryhmä.")
            return

        pool_size = len("".join(set("".join(pools))))
        count = int(self.count_menu.get())
        passwords = [self._create_single_password(length, pools) for _ in range(count)]

        self.result_entry.delete(0, "end")
        self.result_entry.insert(0, passwords[0])
        self._apply_mask_state()

        self.multi_box.delete("1.0", "end")
        self.multi_box.insert("1.0", "\n".join(passwords))

        self._update_strength(length, pool_size)
        self.status_label.configure(text=f"Luotu {count} salasanaa ({length} merkkiä).")

    def _on_line_click(self, _event):
        try:
            line_idx = self.multi_box.index("insert").split(".")[0]
            line_text = self.multi_box.get(f"{line_idx}.0", f"{line_idx}.end").strip()
        except Exception:
            return

        if line_text:
            self.result_entry.delete(0, "end")
            self.result_entry.insert(0, line_text)
            self.status_label.configure(text=f"Valittiin rivi {line_idx} ylimmäksi.")

    def copy_to_clipboard(self, text: str):
        if not text:
            return
        self.clipboard_clear()
        self.clipboard_append(text)
        self.update()
        self.status_label.configure(text="Kopioitu leikepöydälle.")

    def copy_all_passwords(self):
        content = self.multi_box.get("1.0", "end").strip()
        if not content:
            return
        self.copy_to_clipboard(content)
        self.status_label.configure(text="Kaikki vaihtoehdot kopioitu leikepöydälle.")


if __name__ == "__main__":
    app = HakolaPasswordGeneratorApp()
    app.mainloop()