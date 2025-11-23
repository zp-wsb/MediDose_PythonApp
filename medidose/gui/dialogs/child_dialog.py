# -*- coding: utf-8 -*-
"""
MediDose - Simple Child Profile Dialog
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets import DateEntry
from tkinter import messagebox
from datetime import date

from ...database.db_manager import db
from ...database.models import Child


class SimpleChildDialog:
    """Simple dialog for creating/editing child profiles"""

    def __init__(self, parent, user_id, child=None):
        """
        Args:
            parent: Parent window
            user_id: User ID
            child: Child object for editing (None for new)
        """
        self.parent = parent
        self.user_id = user_id
        self.child = child
        self.result = None
        self.edit_mode = child is not None

        # Create dialog
        self.dialog = ttk.Toplevel(parent)
        self.dialog.title("Edytuj profil dziecka" if self.edit_mode else "Nowy profil dziecka")
        self.dialog.geometry("450x500")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        # Allow closing
        self.dialog.protocol("WM_DELETE_WINDOW", self.on_cancel)

        self.create_widgets()

        # Pre-fill if editing
        if self.edit_mode:
            self.prefill_data()

    def create_widgets(self):
        """Create dialog widgets"""
        main_frame = ttk.Frame(self.dialog, padding=20)
        main_frame.pack(fill=BOTH, expand=YES)

        # Title
        title_text = "Edytuj profil dziecka" if self.edit_mode else "Dodaj nowy profil dziecka"
        ttk.Label(
            main_frame,
            text=title_text,
            font=("Helvetica", 16, "bold")
        ).pack(pady=(0, 20))

        # Form
        form_frame = ttk.Frame(main_frame)
        form_frame.pack(fill=BOTH, expand=YES)

        # Name
        ttk.Label(
            form_frame,
            text="Imię dziecka:",
            font=("Helvetica", 11)
        ).grid(row=0, column=0, sticky=W, pady=10, padx=(0, 15))

        self.name_var = ttk.StringVar()
        ttk.Entry(
            form_frame,
            textvariable=self.name_var,
            width=25,
            font=("Helvetica", 11)
        ).grid(row=0, column=1, pady=10)

        # Birth date
        ttk.Label(
            form_frame,
            text="Data urodzenia:",
            font=("Helvetica", 11)
        ).grid(row=1, column=0, sticky=W, pady=10, padx=(0, 15))

        self.birth_date_picker = DateEntry(
            form_frame,
            dateformat='%d/%m/%Y',
            firstweekday=0,
            startdate=date.today(),
            bootstyle=PRIMARY
        )
        self.birth_date_picker.grid(row=1, column=1, pady=10, sticky=W)

        # Weight
        ttk.Label(
            form_frame,
            text="Waga (kg):",
            font=("Helvetica", 11)
        ).grid(row=2, column=0, sticky=W, pady=10, padx=(0, 15))

        self.weight_var = ttk.DoubleVar()
        ttk.Entry(
            form_frame,
            textvariable=self.weight_var,
            width=10,
            font=("Helvetica", 11)
        ).grid(row=2, column=1, pady=10, sticky=W)

        # Height (optional)
        ttk.Label(
            form_frame,
            text="Wzrost (cm) - opcjonalnie:",
            font=("Helvetica", 11)
        ).grid(row=3, column=0, sticky=W, pady=10, padx=(0, 15))

        self.height_var = ttk.StringVar()
        ttk.Entry(
            form_frame,
            textvariable=self.height_var,
            width=10,
            font=("Helvetica", 11)
        ).grid(row=3, column=1, pady=10, sticky=W)

        # Gender
        ttk.Label(
            form_frame,
            text="Płeć:",
            font=("Helvetica", 11)
        ).grid(row=4, column=0, sticky=W, pady=10, padx=(0, 15))

        gender_frame = ttk.Frame(form_frame)
        gender_frame.grid(row=4, column=1, pady=10, sticky=W)

        self.gender_var = ttk.StringVar(value="other")
        ttk.Radiobutton(
            gender_frame,
            text="Chłopiec",
            variable=self.gender_var,
            value="male"
        ).pack(side=LEFT, padx=5)
        ttk.Radiobutton(
            gender_frame,
            text="Dziewczynka",
            variable=self.gender_var,
            value="female"
        ).pack(side=LEFT, padx=5)

        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=X, pady=(30, 0))

        ttk.Button(
            button_frame,
            text="💾 Zapisz",
            command=self.save,
            bootstyle=SUCCESS,
            width=15
        ).pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            button_frame,
            text="✖ Anuluj",
            command=self.on_cancel,
            bootstyle=SECONDARY,
            width=15
        ).pack(side=LEFT)

    def prefill_data(self):
        """Pre-fill form with existing child data"""
        if not self.child:
            return

        self.name_var.set(self.child.name)

        if self.child.birth_date:
            self.birth_date_picker.set_date(self.child.birth_date)

        self.weight_var.set(self.child.weight)

        if self.child.height:
            self.height_var.set(str(self.child.height))

        self.gender_var.set(self.child.gender)

    def _get_birth_date(self):
        """Get birth date - handle both calendar picker and manual text entry"""
        entry_text = self.birth_date_picker.entry.get().strip()

        try:
            # Parse manual entry (format: dd/mm/yyyy)
            from datetime import datetime
            manual_date = datetime.strptime(entry_text, '%d/%m/%Y').date()
            return manual_date
        except:
            # Fallback to picker date if parsing fails
            return self.birth_date_picker.get_date().date()

    def validate(self):
        """Validate form data"""
        # Name
        if not self.name_var.get().strip():
            messagebox.showwarning("Błąd", "Podaj imię dziecka")
            return False

        # Weight
        try:
            weight = self.weight_var.get()
            if weight <= 0:
                raise ValueError()
        except:
            messagebox.showwarning("Błąd", "Podaj prawidłową wagę")
            return False

        # Birth date
        try:
            birth_date = self._get_birth_date()
            # Check if date is not in future or today
            if birth_date >= date.today():
                messagebox.showwarning("Błąd", "Data urodzenia musi być w przeszłości")
                return False
        except:
            messagebox.showwarning("Błąd", "Nieprawidłowa data urodzenia")
            return False

        return True

    def save(self):
        """Save child profile"""
        if not self.validate():
            return

        # Parse height
        height = None
        if self.height_var.get():
            try:
                height = float(self.height_var.get())
            except:
                pass

        # Create child object
        child_data = {
            'user_id': self.user_id,
            'name': self.name_var.get().strip(),
            'birth_date': self._get_birth_date(),
            'weight': self.weight_var.get(),
            'height': height,
            'gender': self.gender_var.get(),
            'is_active': True
        }

        if self.edit_mode:
            # Update existing child
            child_data['id'] = self.child.id
            child = Child(**child_data)
            db.update_child(child)
        else:
            # Create new child
            child = Child(**child_data)
            child_id = db.create_child(child)
            db.set_active_child(child_id, self.user_id)

        self.result = True
        self.dialog.destroy()

    def on_cancel(self):
        """Handle cancel/close"""
        self.result = False
        self.dialog.destroy()
