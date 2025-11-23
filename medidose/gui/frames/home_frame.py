# -*- coding: utf-8 -*-
"""
MediDose - Home Frame (Calculator)
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox

from ...database.db_manager import db
from ...calculator.dose_engine import calculator
from ..widgets.cards import DoseResultCard, ProfileCard
from ..dialogs.child_dialog import SimpleChildDialog


class HomeFrame(ttk.Frame):
    """Home tab with dose calculator"""

    def __init__(self, parent, app):
        super().__init__(parent, padding=20)
        self.app = app

        # Create layout
        self.create_widgets()
        self.refresh()

    def create_widgets(self):
        """Create calculator interface"""
        # Two column layout
        left_column = ttk.Frame(self)
        left_column.pack(side=LEFT, fill=BOTH, expand=YES, padx=(0, 10))

        right_column = ttk.Frame(self)
        right_column.pack(side=RIGHT, fill=BOTH, expand=YES, padx=(10, 0))

        # LEFT COLUMN - Profile & Medicine Selection
        self.create_profile_section(left_column)
        self.create_medicine_section(left_column)

        # RIGHT COLUMN - Results
        self.create_result_section(right_column)

    def create_profile_section(self, parent):
        """Create child profile section"""
        section_frame = ttk.Frame(parent)
        section_frame.pack(fill=X, pady=(0, 20))

        # Section header
        header = ttk.Label(
            section_frame,
            text="Profil dziecka",
            font=("Helvetica", 16, "bold")
        )
        header.pack(anchor=W, pady=(0, 10))

        # Profile card
        self.profile_card = ProfileCard(section_frame)

        # Profile selector
        selector_frame = ttk.Frame(section_frame)
        selector_frame.pack(fill=X, pady=(10, 0))

        ttk.Label(
            selector_frame,
            text="Zmień profil:",
            font=("Helvetica", 11)
        ).pack(side=LEFT, padx=(0, 10))

        self.child_var = ttk.StringVar()
        self.child_combo = ttk.Combobox(
            selector_frame,
            textvariable=self.child_var,
            state='readonly',
            width=25
        )
        self.child_combo.pack(side=LEFT, padx=(0, 10))
        self.child_combo.bind('<<ComboboxSelected>>', self.on_child_selected)

        # Buttons
        btn_frame = ttk.Frame(section_frame)
        btn_frame.pack(fill=X, pady=(10, 0))

        ttk.Button(
            btn_frame,
            text="+ Nowy profil",
            command=self.create_new_child,
            bootstyle=SUCCESS,
            width=15
        ).pack(side=LEFT, padx=(0, 5))

        ttk.Button(
            btn_frame,
            text="✏️ Edytuj",
            command=self.edit_child,
            bootstyle=INFO,
            width=12
        ).pack(side=LEFT)

    def create_medicine_section(self, parent):
        """Create medicine selection section"""
        section_frame = ttk.Frame(parent)
        section_frame.pack(fill=BOTH, expand=YES)

        # Section header
        header = ttk.Label(
            section_frame,
            text="Wybór leku",
            font=("Helvetica", 16, "bold")
        )
        header.pack(anchor=W, pady=(0, 10))

        # Search box (filter as you type)
        search_frame = ttk.Frame(section_frame)
        search_frame.pack(fill=X, pady=(10, 5))

        ttk.Label(
            search_frame,
            text="🔍 Wyszukaj:",
            font=("Helvetica", 11)
        ).pack(side=LEFT, padx=(0, 10))

        self.medicine_search_var = ttk.StringVar()
        self.medicine_search_var.trace('w', self.on_medicine_search)

        medicine_search_entry = ttk.Entry(
            search_frame,
            textvariable=self.medicine_search_var,
            font=("Helvetica", 11),
            width=35
        )
        medicine_search_entry.pack(side=LEFT, fill=X, expand=YES)

        # Medicine dropdown (filtered results)
        ttk.Label(
            section_frame,
            text="Wybierz lek:",
            font=("Helvetica", 11)
        ).pack(anchor=W, pady=(10, 5))

        self.medicine_var = ttk.StringVar()
        self.medicine_combo = ttk.Combobox(
            section_frame,
            textvariable=self.medicine_var,
            state='readonly',
            font=("Helvetica", 12),
            width=40
        )
        self.medicine_combo.pack(fill=X)
        self.medicine_combo.bind('<<ComboboxSelected>>', self.on_medicine_selected)

        # Result count label
        self.medicine_count_label = ttk.Label(
            section_frame,
            text="",
            font=("Helvetica", 9),
            bootstyle=INFO
        )
        self.medicine_count_label.pack(anchor=W, pady=(5, 10))

        # Load medicines
        self.all_medicines = db.get_all_medicines(active_only=True)
        self.update_medicine_list()

        # Calculate button
        calc_btn = ttk.Button(
            section_frame,
            text="🔍 Oblicz dawkę",
            command=self.calculate_dose,
            bootstyle=f"{PRIMARY}-outline",
            width=20
        )
        calc_btn.pack(pady=(15, 0))

    def create_result_section(self, parent):
        """Create results display section"""
        section_frame = ttk.Frame(parent)
        section_frame.pack(fill=BOTH, expand=YES)

        # Section header
        header_frame = ttk.Frame(section_frame)
        header_frame.pack(fill=X, pady=(0, 10))

        ttk.Label(
            header_frame,
            text="Wynik obliczeń",
            font=("Helvetica", 16, "bold")
        ).pack(side=LEFT)

        # Result card
        self.result_card = DoseResultCard(section_frame)

        # Action buttons
        button_frame = ttk.Frame(section_frame)
        button_frame.pack(fill=X, pady=(15, 0))

        self.save_btn = ttk.Button(
            button_frame,
            text="💾 Zapisz do historii",
            command=self.save_to_history,
            bootstyle=SUCCESS,
            state=DISABLED
        )
        self.save_btn.pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            button_frame,
            text="🗑️ Wyczyść",
            command=self.clear_result,
            bootstyle=DANGER
        ).pack(side=LEFT)

        # Current result storage
        self.current_result = None
        self.current_medicine = None

    def on_medicine_search(self, *args):
        """Handle search text change - filter medicine list"""
        self.update_medicine_list()

    def update_medicine_list(self):
        """Update medicine dropdown based on search filter"""
        search_text = self.medicine_search_var.get().lower() if hasattr(self, 'medicine_search_var') else ""

        # Filter medicines
        filtered = []
        for med in self.all_medicines:
            if not search_text or (
                search_text in med.name.lower() or
                search_text in med.active_substance.lower() or
                search_text in med.category.lower()
            ):
                filtered.append(med)

        # Update combobox values
        medicine_names = [f"{m.icon} {m.name}" for m in filtered]
        self.medicine_combo['values'] = medicine_names

        # Update count label
        if hasattr(self, 'medicine_count_label'):
            if search_text:
                self.medicine_count_label.config(
                    text=f"Znaleziono: {len(filtered)} leków"
                )
            else:
                self.medicine_count_label.config(text="")

        # Clear selection if current medicine not in filtered results
        current = self.medicine_var.get()
        if current and current not in medicine_names:
            self.medicine_var.set("")

    def on_child_selected(self, event):
        """Handle child selection change"""
        selected = self.child_var.get()
        if not selected:
            return

        # Find child by name
        children = db.get_all_children(self.app.user.id)
        for child in children:
            if child.name == selected:
                db.set_active_child(child.id, self.app.user.id)
                self.app.load_active_child()
                self.refresh()
                break

    def on_medicine_selected(self, event):
        """Handle medicine selection - auto calculate"""
        self.calculate_dose()

    def calculate_dose(self):
        """Calculate and display dose"""
        if not self.app.active_child:
            messagebox.showwarning(
                "Brak profilu",
                "Najpierw utwórz profil dziecka"
            )
            return

        medicine_display = self.medicine_var.get()
        if not medicine_display:
            messagebox.showwarning(
                "Wybierz lek",
                "Najpierw wybierz lek z listy"
            )
            return

        # Extract medicine name (remove icon)
        medicine_name = medicine_display.split(" ", 1)[1] if " " in medicine_display else medicine_display
        medicine = db.get_medicine_by_name(medicine_name)

        if not medicine:
            return

        # Calculate
        result = calculator.calculate_dose(medicine, self.app.active_child)

        # Display
        self.current_result = result
        self.current_medicine = medicine
        self.result_card.set_result(result)
        self.save_btn.config(state=NORMAL)

    def save_to_history(self):
        """Save current result to dose history"""
        if not self.current_result or not self.current_medicine:
            return

        from ...database.models import DoseHistory
        from datetime import datetime

        age = calculator.calculate_age(self.app.active_child.birth_date)

        history = DoseHistory(
            child_id=self.app.active_child.id,
            medicine_id=self.current_medicine.id,
            age_at_calc=age,
            weight_at_calc=self.app.active_child.weight,
            calculated_dose=self.current_result.dose,
            max_daily_dose=self.current_result.max_daily_dose,
            unit=self.current_result.unit,
            notes="",
            timestamp=datetime.now()
        )

        db.create_dose_history(history)

        messagebox.showinfo(
            "Zapisano",
            "Dawka została zapisana do historii"
        )

    def clear_result(self):
        """Clear result display"""
        self.result_card.clear()
        self.current_result = None
        self.current_medicine = None
        self.save_btn.config(state=DISABLED)
        self.medicine_var.set("")

    def create_new_child(self):
        """Open dialog to create new child"""
        dialog = SimpleChildDialog(self.app.root, self.app.user.id)
        self.app.root.wait_window(dialog.dialog)

        if dialog.result:
            self.app.refresh_all_frames()
            self.refresh()

    def edit_child(self):
        """Edit current child profile"""
        if not self.app.active_child:
            messagebox.showwarning(
                "Brak profilu",
                "Brak aktywnego profilu do edycji"
            )
            return

        dialog = SimpleChildDialog(self.app.root, self.app.user.id, child=self.app.active_child)
        self.app.root.wait_window(dialog.dialog)

        if dialog.result:
            self.app.refresh_all_frames()
            self.refresh()

    def refresh(self):
        """Refresh frame content"""
        # Update profile card
        if self.app.active_child:
            age = calculator.calculate_age(self.app.active_child.birth_date)
            self.profile_card.set_child(self.app.active_child, age)
        else:
            self.profile_card.set_child(None, 0)

        # Update child selector
        children = db.get_all_children(self.app.user.id)
        child_names = [c.name for c in children]
        self.child_combo['values'] = child_names

        if self.app.active_child:
            self.child_var.set(self.app.active_child.name)
        elif child_names:
            self.child_var.set(child_names[0])
