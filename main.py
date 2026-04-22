import tkinter as tk
from tkinter import ttk, messagebox
import converters as cv

# ─────────────────────────────────────────────
# GUI APPLICATION
# ─────────────────────────────────────────────

class UnitConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Unit Converter")
        self.root.geometry("480x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        # --- Color Palette ---
        self.BG       = "#1e1e2e"
        self.CARD     = "#2a2a3e"
        self.ACCENT   = "#8b5cf6" 
        self.TEXT     = "#f1f5f9"
        self.SUBTEXT  = "#94a3b8"
        self.ENTRY_BG = "#3b3b54"  
        self.RESULT   = "#c4b5fd"

       
        self.root.option_add('*TCombobox*Listbox.background', self.ENTRY_BG)
        self.root.option_add('*TCombobox*Listbox.foreground', self.TEXT)
        self.root.option_add('*TCombobox*Listbox.selectBackground', self.ACCENT)
        self.root.option_add('*TCombobox*Listbox.selectForeground', "white")
        self.root.option_add('*TCombobox*Listbox.font', ("Segoe UI", 10))

        self._build_ui()

    def _build_ui(self):
        """Constructs all the widgets for the app."""

        # --- Title ---
        title_label = tk.Label(
            self.root, text="⚖  Unit Converter",
            font=("Segoe UI", 20, "bold"),
            bg=self.BG, fg=self.TEXT
        )
        title_label.pack(pady=(24, 4))

        subtitle = tk.Label(
            self.root, text="Length · Weight · Temperature",
            font=("Segoe UI", 10),
            bg=self.BG, fg=self.SUBTEXT
        )
        subtitle.pack(pady=(0, 20))

        # --- Category Selector (Tab Buttons) ---
        self.category_var = tk.StringVar(value="Length")
        tab_frame = tk.Frame(self.root, bg=self.BG)
        tab_frame.pack(pady=(0, 16))

        self.tab_buttons = {}
        for cat in ["Length", "Weight", "Temperature"]:
            btn = tk.Button(
                tab_frame, text=cat,
                font=("Segoe UI", 10, "bold"),
                width=12, relief="flat", cursor="hand2",
                command=lambda c=cat: self._switch_category(c)
            )
            btn.pack(side="left", padx=4)
            self.tab_buttons[cat] = btn

        # --- Input Card ---
        card = tk.Frame(self.root, bg=self.CARD, padx=24, pady=20)
        card.pack(padx=32, fill="x")

        # Value Input
        tk.Label(card, text="Value", font=("Segoe UI", 9),
                 bg=self.CARD, fg=self.SUBTEXT).grid(row=0, column=0, sticky="w")

        self.value_entry = tk.Entry(
            card, font=("Segoe UI", 14, "bold"),
            bg=self.ENTRY_BG, fg=self.TEXT,
            insertbackground=self.TEXT,
            relief="flat", width=18
        )
        self.value_entry.grid(row=1, column=0, columnspan=2, pady=(4, 14), ipady=6, sticky="ew")
        self.value_entry.insert(0, "1")

        # From / To Dropdowns
        tk.Label(card, text="From", font=("Segoe UI", 9),
                 bg=self.CARD, fg=self.SUBTEXT).grid(row=2, column=0, sticky="w")
        tk.Label(card, text="To", font=("Segoe UI", 9),
                 bg=self.CARD, fg=self.SUBTEXT).grid(row=2, column=1, sticky="w", padx=(12, 0))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox",
                        fieldbackground=self.ENTRY_BG,
                        background=self.ENTRY_BG,
                        foreground=self.TEXT,
                        bordercolor=self.CARD,
                        lightcolor=self.CARD,
                        darkcolor=self.CARD,
                        arrowcolor=self.TEXT)
        
        
        style.map('TCombobox', 
                  fieldbackground=[('readonly', self.ENTRY_BG), ('focus', self.ENTRY_BG)],
                  background=[('readonly', self.ENTRY_BG), ('focus', self.ENTRY_BG)],
                  foreground=[('readonly', self.TEXT), ('focus', self.TEXT)])

        self.from_var = tk.StringVar()
        self.to_var   = tk.StringVar()

        self.from_combo = ttk.Combobox(card, textvariable=self.from_var,
                                       state="readonly", width=16)
        self.to_combo   = ttk.Combobox(card, textvariable=self.to_var,
                                       state="readonly", width=16)

        self.from_combo.grid(row=3, column=0, pady=(4, 0), ipady=4)
        self.to_combo.grid(row=3, column=1, pady=(4, 0), ipady=4, padx=(12, 0))

        # --- Convert Button ---
        self.convert_btn = tk.Button(
            self.root, text="Convert  →",
            font=("Segoe UI", 12, "bold"),
            bg=self.ACCENT, fg="white",
            activebackground="#6d28d9",
            relief="flat", cursor="hand2",
            padx=20, pady=10,
            command=self.perform_conversion
        )
        self.convert_btn.pack(pady=20)

        # --- Result Card ---
        result_card = tk.Frame(self.root, bg=self.CARD, padx=15, pady=15)
        result_card.pack(padx=32, fill="x", pady=(0, 10))

        self.result_var = tk.StringVar(value="Enter a value and click Convert")
        self.result_label = tk.Label(
            result_card, textvariable=self.result_var,
            font=("Segoe UI", 12, "bold"),
            bg=self.CARD, fg=self.RESULT,
            wraplength=380,
            justify="center"
        )
        self.result_label.pack(pady=5)

        # --- Initialize first category ---
        self._switch_category("Length")

    def _switch_category(self, category: str):
        """Updates the dropdown options when the user switches category."""
        self.category_var.set(category)
        msg = f"Ready to convert {category}"
        self.result_var.set(msg)
        self.result_label.config(text=msg)

        # Highlight the active tab button
        for cat, btn in self.tab_buttons.items():
            if cat == category:
                btn.config(bg=self.ACCENT, fg="white")
            else:
                btn.config(bg=self.CARD, fg=self.SUBTEXT)

        # Populate dropdowns based on category
        if category == "Length":
            units = list(cv.LENGTH_TO_METER.keys())
        elif category == "Weight":
            units = list(cv.WEIGHT_TO_KG.keys())
        else:
            units = cv.TEMPERATURE_UNITS

        self.from_combo["values"] = units
        self.to_combo["values"]   = units
        self.from_var.set(units[0])
        self.to_var.set(units[1])

    def perform_conversion(self):
        """Reads user input, calls the correct converter, and displays the result."""
        # --- Input Validation ---
        try:
            value_str = self.value_entry.get()
            value = float(value_str)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number.")
            return

        from_unit = self.from_var.get()
        to_unit   = self.to_var.get()
        category  = self.category_var.get()

        # --- Perform Conversion ---
        if category == "Length":
            result = cv.convert_length(value, from_unit, to_unit)
        elif category == "Weight":
            result = cv.convert_weight(value, from_unit, to_unit)
        else:
            result = cv.convert_temperature(value, from_unit, to_unit)

        # --- Format and Display Result ---
        # Use scientific notation for very small/large numbers
        if abs(result) < 0.0001 or abs(result) > 1_000_000:
            formatted = f"{result:.4e}"
        else:
            formatted = f"{result:.6g}"

        result_text = f"{value} {from_unit}  =  {formatted} {to_unit}"
        self.result_var.set(result_text)
        self.result_label.config(text=result_text)


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    root = tk.Tk()
    app = UnitConverterApp(root)
    root.mainloop()
