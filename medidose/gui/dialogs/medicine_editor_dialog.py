# -*- coding: utf-8 -*-
"""
MediDose - Medicine Editor Dialog (Admin Panel)
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox

from ...database.db_manager import db
from ...database.models import Medicine


# Standard categories (8 unified categories)
MEDICINE_CATEGORIES = [
    "Przeciwbólowe i przeciwgorączkowe",
    "Leki przeciwzapalne (NLPZ)",
    "Antybiotyki",
    "Leki przeciwhistaminowe",
    "Kortykosteroidy",
    "Leki oddechowe",
    "Leki mukolityczne",
    "Leki przeciwkaszlowe"
]


class MedicineEditorDialog:
    """Comprehensive medicine editor for admin panel"""

    def __init__(self, parent, medicine=None):
        """
        Args:
            parent: Parent window
            medicine: Medicine object for editing (None for new)
        """
        self.parent = parent
        self.medicine = medicine
        self.result = None
        self.edit_mode = medicine is not None

        # Create dialog
        self.dialog = ttk.Toplevel(parent)
        self.dialog.title("Edytuj lek" if self.edit_mode else "Dodaj nowy lek")
        self.dialog.geometry("800x900")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        # Allow closing
        self.dialog.protocol("WM_DELETE_WINDOW", self.on_cancel)

        self.create_widgets()

        # Pre-fill if editing
        if self.edit_mode:
            self.prefill_data()

    def create_widgets(self):
        """Create editor widgets"""
        # Main scrollable frame
        main_frame = ttk.Frame(self.dialog)
        main_frame.pack(fill=BOTH, expand=YES)

        # Canvas for scrolling
        canvas = ttk.Canvas(main_frame)
        scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas, padding=20)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor=NW)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=LEFT, fill=BOTH, expand=YES)
        scrollbar.pack(side=RIGHT, fill=Y)

        # Title
        title_text = "Edytuj lek" if self.edit_mode else "Dodaj nowy lek do bazy"
        ttk.Label(
            scrollable_frame,
            text=title_text,
            font=("Helvetica", 18, "bold")
        ).pack(pady=(0, 20))

        # Form sections
        self.create_basic_info_section(scrollable_frame)
        self.create_dosing_section(scrollable_frame)
        self.create_medical_info_section(scrollable_frame)

        # Buttons
        button_frame = ttk.Frame(self.dialog, padding=20)
        button_frame.pack(fill=X, side=BOTTOM)

        ttk.Button(
            button_frame,
            text="💾 Zapisz zmiany" if self.edit_mode else "➕ Dodaj lek",
            command=self.save,
            bootstyle=SUCCESS,
            width=20
        ).pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            button_frame,
            text="✖ Anuluj",
            command=self.on_cancel,
            bootstyle=SECONDARY,
            width=15
        ).pack(side=LEFT)

        if self.edit_mode:
            # Delete button (only in edit mode)
            ttk.Button(
                button_frame,
                text="🗑 Usuń lek",
                command=self.delete_medicine,
                bootstyle=DANGER,
                width=15
            ).pack(side=RIGHT)

    def create_basic_info_section(self, parent):
        """Create basic information section"""
        section = ttk.Labelframe(parent, text="📋 Podstawowe informacje", padding=15)
        section.pack(fill=X, pady=(0, 15))

        # Name
        ttk.Label(section, text="Nazwa leku:", font=("Helvetica", 11)).grid(
            row=0, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.name_var = ttk.StringVar()
        ttk.Entry(section, textvariable=self.name_var, width=40, font=("Helvetica", 11)).grid(
            row=0, column=1, pady=10, sticky=W
        )

        # Active substance
        ttk.Label(section, text="Substancja czynna:", font=("Helvetica", 11)).grid(
            row=1, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.substance_var = ttk.StringVar()
        ttk.Entry(section, textvariable=self.substance_var, width=40, font=("Helvetica", 11)).grid(
            row=1, column=1, pady=10, sticky=W
        )

        # Category
        ttk.Label(section, text="Kategoria:", font=("Helvetica", 11)).grid(
            row=2, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.category_var = ttk.StringVar()
        category_combo = ttk.Combobox(
            section,
            textvariable=self.category_var,
            values=MEDICINE_CATEGORIES,
            state="readonly",
            width=37,
            font=("Helvetica", 11)
        )
        category_combo.grid(row=2, column=1, pady=10, sticky=W)

        # Icon
        ttk.Label(section, text="Ikona (emoji):", font=("Helvetica", 11)).grid(
            row=3, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.icon_var = ttk.StringVar()
        ttk.Entry(section, textvariable=self.icon_var, width=10, font=("Helvetica", 16)).grid(
            row=3, column=1, pady=10, sticky=W
        )

        # Form
        ttk.Label(section, text="Forma (np. syrop, tabletki):", font=("Helvetica", 11)).grid(
            row=4, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.form_var = ttk.StringVar()
        ttk.Entry(section, textvariable=self.form_var, width=40, font=("Helvetica", 11)).grid(
            row=4, column=1, pady=10, sticky=W
        )

    def create_dosing_section(self, parent):
        """Create dosing information section"""
        section = ttk.Labelframe(parent, text="💊 Parametry dawkowania", padding=15)
        section.pack(fill=X, pady=(0, 15))

        # Dose formula
        ttk.Label(section, text="Wzór dawki (Python expression):", font=("Helvetica", 11)).grid(
            row=0, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        ttk.Label(section, text="Dostępne zmienne: weight, age", font=("Helvetica", 9, "italic"), bootstyle=SECONDARY).grid(
            row=0, column=1, sticky=W, pady=(0, 5)
        )
        self.dose_formula_var = ttk.StringVar()
        ttk.Entry(section, textvariable=self.dose_formula_var, width=50, font=("Courier", 10)).grid(
            row=1, column=1, pady=(0, 10), sticky=W
        )
        ttk.Label(section, text="Przykład: weight * 10", font=("Helvetica", 9, "italic"), bootstyle=INFO).grid(
            row=2, column=1, sticky=W, pady=(0, 10)
        )

        # Max daily dose formula
        ttk.Label(section, text="Wzór maks. dawki dobowej:", font=("Helvetica", 11)).grid(
            row=3, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.max_daily_var = ttk.StringVar()
        ttk.Entry(section, textvariable=self.max_daily_var, width=50, font=("Courier", 10)).grid(
            row=3, column=1, pady=10, sticky=W
        )

        # Frequency
        ttk.Label(section, text="Częstotliwość (np. co 8h):", font=("Helvetica", 11)).grid(
            row=4, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.frequency_var = ttk.StringVar()
        ttk.Entry(section, textvariable=self.frequency_var, width=30, font=("Helvetica", 11)).grid(
            row=4, column=1, pady=10, sticky=W
        )

    def create_medical_info_section(self, parent):
        """Create medical information section"""
        section = ttk.Labelframe(parent, text="🩺 Informacje medyczne", padding=15)
        section.pack(fill=BOTH, expand=YES, pady=(0, 15))

        # Description
        ttk.Label(section, text="Opis działania:", font=("Helvetica", 11)).pack(anchor=W, pady=(0, 5))
        self.description_text = ttk.Text(section, height=4, width=70, font=("Helvetica", 10), wrap=WORD)
        self.description_text.pack(fill=X, pady=(0, 10))

        # Contraindications
        ttk.Label(section, text="Przeciwwskazania:", font=("Helvetica", 11)).pack(anchor=W, pady=(10, 5))
        self.contraindications_text = ttk.Text(section, height=4, width=70, font=("Helvetica", 10), wrap=WORD)
        self.contraindications_text.pack(fill=X, pady=(0, 10))

        # Side effects
        ttk.Label(section, text="Działania niepożądane:", font=("Helvetica", 11)).pack(anchor=W, pady=(10, 5))
        self.side_effects_text = ttk.Text(section, height=4, width=70, font=("Helvetica", 10), wrap=WORD)
        self.side_effects_text.pack(fill=X, pady=(0, 10))

        # Active checkbox
        self.is_active_var = ttk.BooleanVar(value=True)
        ttk.Checkbutton(
            section,
            text="✓ Lek aktywny (widoczny w kalkulatorze)",
            variable=self.is_active_var,
            bootstyle="success-round-toggle"
        ).pack(anchor=W, pady=(10, 0))

    def prefill_data(self):
        """Pre-fill form with existing medicine data"""
        if not self.medicine:
            return

        self.name_var.set(self.medicine.name)
        self.substance_var.set(self.medicine.active_substance or "")
        self.category_var.set(self.medicine.category or "")
        self.icon_var.set(self.medicine.icon or "💊")
        self.form_var.set(self.medicine.form or "")
        self.dose_formula_var.set(self.medicine.dose_formula or "")
        self.max_daily_var.set(self.medicine.max_daily_dose_formula or "")
        self.frequency_var.set(self.medicine.frequency or "")

        if self.medicine.description:
            self.description_text.insert("1.0", self.medicine.description)
        if self.medicine.contraindications:
            self.contraindications_text.insert("1.0", self.medicine.contraindications)
        if self.medicine.side_effects:
            self.side_effects_text.insert("1.0", self.medicine.side_effects)

        self.is_active_var.set(self.medicine.is_active)

    def validate(self):
        """Validate form data"""
        # Name required
        if not self.name_var.get().strip():
            messagebox.showwarning("Błąd", "Podaj nazwę leku")
            return False

        # Substance required
        if not self.substance_var.get().strip():
            messagebox.showwarning("Błąd", "Podaj substancję czynną")
            return False

        # Category required
        if not self.category_var.get():
            messagebox.showwarning("Błąd", "Wybierz kategorię leku")
            return False

        # Dose formula required
        if not self.dose_formula_var.get().strip():
            messagebox.showwarning("Błąd", "Podaj wzór dawki")
            return False

        # Validate dose formula (try to compile it)
        try:
            compile(self.dose_formula_var.get(), '<string>', 'eval')
        except SyntaxError:
            messagebox.showwarning("Błąd", "Wzór dawki zawiera błędy składni Python")
            return False

        # Validate max daily dose formula if provided
        if self.max_daily_var.get().strip():
            try:
                compile(self.max_daily_var.get(), '<string>', 'eval')
            except SyntaxError:
                messagebox.showwarning("Błąd", "Wzór maksymalnej dawki zawiera błędy składni Python")
                return False

        return True

    def save(self):
        """Save medicine"""
        if not self.validate():
            return

        # Collect data
        medicine_data = {
            'name': self.name_var.get().strip(),
            'active_substance': self.substance_var.get().strip(),
            'category': self.category_var.get(),
            'icon': self.icon_var.get() or "💊",
            'form': self.form_var.get().strip() or None,
            'dose_formula': self.dose_formula_var.get().strip(),
            'max_daily_dose_formula': self.max_daily_var.get().strip() or None,
            'frequency': self.frequency_var.get().strip() or None,
            'description': self.description_text.get("1.0", END).strip() or None,
            'contraindications': self.contraindications_text.get("1.0", END).strip() or None,
            'side_effects': self.side_effects_text.get("1.0", END).strip() or None,
            'is_active': self.is_active_var.get()
        }

        if self.edit_mode:
            # Update existing medicine
            medicine_data['id'] = self.medicine.id
            medicine = Medicine(**medicine_data)
            db.update_medicine(medicine)
            messagebox.showinfo("Sukces", "Lek został zaktualizowany!")
        else:
            # Create new medicine
            medicine = Medicine(**medicine_data)
            db.create_medicine(medicine)
            messagebox.showinfo("Sukces", "Nowy lek został dodany do bazy!")

        self.result = True
        self.dialog.destroy()

    def delete_medicine(self):
        """Delete medicine (only in edit mode)"""
        if not self.edit_mode:
            return

        confirm = messagebox.askyesno(
            "Potwierdzenie",
            f"Czy na pewno chcesz usunąć lek '{self.medicine.name}' z bazy?\n\nTa operacja jest nieodwracalna!"
        )

        if confirm:
            db.delete_medicine(self.medicine.id)
            messagebox.showinfo("Sukces", "Lek został usunięty z bazy")
            self.result = True
            self.dialog.destroy()

    def on_cancel(self):
        """Handle cancel/close"""
        self.result = False
        self.dialog.destroy()
