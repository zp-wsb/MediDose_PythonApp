# -*- coding: utf-8 -*-
"""
MediDose - Onboarding Wizard (Multi-step)
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets import DateEntry
from datetime import date
from tkinter import messagebox

from ...database.db_manager import db
from ...database.models import Child
from ...config import MEDICAL_DISCLAIMER


class OnboardingWizard:
    """Multi-step onboarding wizard for first-time users"""

    def __init__(self, parent, user_id):
        self.parent = parent
        self.user_id = user_id
        self.current_step = 0
        self.total_steps = 5
        self.result = None
        self._closing = False

        # Data storage
        self.parent_name = ""
        self.child_data = {}

        # Create wizard window
        self.window = ttk.Toplevel(parent)
        self.window.title("Witaj w MediDose!")
        self.window.geometry("700x750")
        self.window.transient(parent)
        self.window.grab_set()

        # Prevent closing
        self.window.protocol("WM_DELETE_WINDOW", self.on_close)

        # Create main container
        self.container = ttk.Frame(self.window, padding=20)
        self.container.pack(fill=BOTH, expand=YES)

        # Progress indicator
        self.create_progress_bar()

        # Content frame (will be replaced for each step)
        self.content_frame = ttk.Frame(self.container)
        self.content_frame.pack(fill=BOTH, expand=YES, pady=20)

        # Navigation buttons
        self.create_navigation()

        # Show first step
        self.show_step(0)

    def create_progress_bar(self):
        """Create progress indicator at top"""
        progress_frame = ttk.Frame(self.container)
        progress_frame.pack(fill=X, pady=(0, 20))

        self.progress = ttk.Progressbar(
            progress_frame,
            length=560,
            mode='determinate',
            bootstyle=SUCCESS
        )
        self.progress.pack(fill=X)

        self.progress_label = ttk.Label(
            progress_frame,
            text=f"Krok 1 z {self.total_steps}",
            font=("Helvetica", 10)
        )
        self.progress_label.pack(pady=(5, 0))

    def create_navigation(self):
        """Create navigation buttons"""
        nav_frame = ttk.Frame(self.container)
        nav_frame.pack(fill=X, pady=(20, 0))

        self.btn_back = ttk.Button(
            nav_frame,
            text="<< Wstecz",
            command=self.go_back,
            bootstyle=SECONDARY,
            width=15
        )
        self.btn_back.pack(side=LEFT)

        self.btn_next = ttk.Button(
            nav_frame,
            text="Dalej >>",
            command=self.go_next,
            bootstyle=PRIMARY,
            width=15
        )
        self.btn_next.pack(side=RIGHT)

    def update_progress(self):
        """Update progress bar and label"""
        progress_value = ((self.current_step + 1) / self.total_steps) * 100
        self.progress['value'] = progress_value
        self.progress_label.config(text=f"Krok {self.current_step + 1} z {self.total_steps}")

        # Update button states
        self.btn_back.config(state=NORMAL if self.current_step > 0 else DISABLED)

        if self.current_step == self.total_steps - 1:
            self.btn_next.config(text="Zakoncz ✓")
        else:
            self.btn_next.config(text="Dalej >>")

    def show_step(self, step):
        """Show specific step"""
        self.current_step = step

        # Clear content frame
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Show appropriate step
        if step == 0:
            self.step_welcome()
        elif step == 1:
            self.step_parent_name()
        elif step == 2:
            self.step_disclaimer()
        elif step == 3:
            self.step_child_profile()
        elif step == 4:
            self.step_complete()

        self.update_progress()

    def step_welcome(self):
        """Step 0: Welcome screen"""
        # Logo/Title
        title = ttk.Label(
            self.content_frame,
            text="💊 MediDose",
            font=("Helvetica", 32, "bold"),
            bootstyle=PRIMARY
        )
        title.pack(pady=(40, 20))

        subtitle = ttk.Label(
            self.content_frame,
            text="Kalkulator Dawek Lekow Pediatrycznych",
            font=("Helvetica", 14)
        )
        subtitle.pack(pady=(0, 40))

        # Description
        desc_frame = ttk.Frame(self.content_frame)
        desc_frame.pack(pady=20)

        features = [
            "✓ 20 lekow pediatrycznych w bazie",
            "✓ Automatyczne obliczanie dawek",
            "✓ Ostrzezenia bezpieczenstwa",
            "✓ Historia dawkowania",
            "✓ Eksport raportow do PDF"
        ]

        for feature in features:
            lbl = ttk.Label(
                desc_frame,
                text=feature,
                font=("Helvetica", 12),
                bootstyle=INFO
            )
            lbl.pack(anchor=W, pady=5)

        # Info
        info = ttk.Label(
            self.content_frame,
            text="Przejdziemy teraz przez krotki przewodnik konfiguracji.",
            font=("Helvetica", 10, "italic")
        )
        info.pack(pady=(40, 0))

    def step_parent_name(self):
        """Step 1: Get parent name"""
        title = ttk.Label(
            self.content_frame,
            text="Jak masz na imie?",
            font=("Helvetica", 20, "bold")
        )
        title.pack(pady=(60, 20))

        desc = ttk.Label(
            self.content_frame,
            text="Podaj swoje imie - bedziemy Cie tak witac przy kazdym uruchomieniu.",
            font=("Helvetica", 11)
        )
        desc.pack(pady=(0, 40))

        # Entry
        entry_frame = ttk.Frame(self.content_frame)
        entry_frame.pack(pady=20)

        ttk.Label(
            entry_frame,
            text="Twoje imie:",
            font=("Helvetica", 12)
        ).pack(anchor=W, pady=(0, 10))

        self.name_var = ttk.StringVar()
        name_entry = ttk.Entry(
            entry_frame,
            textvariable=self.name_var,
            font=("Helvetica", 14),
            width=30
        )
        name_entry.pack()
        name_entry.focus()

        # Bind Enter key
        name_entry.bind('<Return>', lambda e: self.go_next())

    def step_disclaimer(self):
        """Step 2: Medical disclaimer"""
        title = ttk.Label(
            self.content_frame,
            text="Wazne informacje medyczne",
            font=("Helvetica", 18, "bold"),
            bootstyle=WARNING
        )
        title.pack(pady=(20, 20))

        # Scrollable text
        text_frame = ttk.Frame(self.content_frame)
        text_frame.pack(fill=BOTH, expand=YES, pady=10)

        scrollbar = ttk.Scrollbar(text_frame)
        scrollbar.pack(side=RIGHT, fill=Y)

        text = ttk.Text(
            text_frame,
            wrap=WORD,
            font=("Helvetica", 11),
            height=15,
            yscrollcommand=scrollbar.set
        )
        text.pack(side=LEFT, fill=BOTH, expand=YES)
        scrollbar.config(command=text.yview)

        text.insert(END, MEDICAL_DISCLAIMER)
        text.config(state=DISABLED)

        # Checkbox
        self.disclaimer_var = ttk.BooleanVar(value=False)
        check = ttk.Checkbutton(
            self.content_frame,
            text="Rozumiem i akceptuje powyzsze warunki",
            variable=self.disclaimer_var,
            bootstyle="success-round-toggle"
        )
        check.pack(pady=20)

    def step_child_profile(self):
        """Step 3: Create first child profile"""
        title = ttk.Label(
            self.content_frame,
            text="Utworz profil pierwszego dziecka",
            font=("Helvetica", 18, "bold")
        )
        title.pack(pady=(20, 30))

        # Form
        form_frame = ttk.Frame(self.content_frame)
        form_frame.pack(fill=BOTH, expand=YES)

        # Name
        ttk.Label(form_frame, text="Imie dziecka:", font=("Helvetica", 11)).grid(
            row=0, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.child_name_var = ttk.StringVar()
        ttk.Entry(form_frame, textvariable=self.child_name_var, width=25, font=("Helvetica", 11)).grid(
            row=0, column=1, pady=10
        )

        # Birth date
        ttk.Label(form_frame, text="Data urodzenia:", font=("Helvetica", 11)).grid(
            row=1, column=0, sticky=W, pady=10, padx=(0, 15)
        )

        self.birth_date_picker = DateEntry(
            form_frame,
            dateformat='%d/%m/%Y',
            firstweekday=0,
            startdate=date.today(),
            bootstyle=PRIMARY
        )
        self.birth_date_picker.grid(row=1, column=1, pady=10, sticky=W)

        # Weight
        ttk.Label(form_frame, text="Waga (kg):", font=("Helvetica", 11)).grid(
            row=2, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.weight_var = ttk.DoubleVar()
        ttk.Entry(form_frame, textvariable=self.weight_var, width=10, font=("Helvetica", 11)).grid(
            row=2, column=1, pady=10, sticky=W
        )

        # Height (optional)
        ttk.Label(form_frame, text="Wzrost (cm) - opcjonalnie:", font=("Helvetica", 11)).grid(
            row=3, column=0, sticky=W, pady=10, padx=(0, 15)
        )
        self.height_var = ttk.StringVar()
        ttk.Entry(form_frame, textvariable=self.height_var, width=10, font=("Helvetica", 11)).grid(
            row=3, column=1, pady=10, sticky=W
        )

        # Gender
        ttk.Label(form_frame, text="Plec:", font=("Helvetica", 11)).grid(
            row=4, column=0, sticky=W, pady=10, padx=(0, 15)
        )

        gender_frame = ttk.Frame(form_frame)
        gender_frame.grid(row=4, column=1, pady=10, sticky=W)

        self.gender_var = ttk.StringVar(value="other")
        ttk.Radiobutton(gender_frame, text="Chlopiec", variable=self.gender_var, value="male").pack(side=LEFT, padx=5)
        ttk.Radiobutton(gender_frame, text="Dziewczynka", variable=self.gender_var, value="female").pack(side=LEFT, padx=5)

    def step_complete(self):
        """Step 4: Completion"""
        # Success icon
        icon = ttk.Label(
            self.content_frame,
            text="✓",
            font=("Helvetica", 72, "bold"),
            bootstyle=SUCCESS
        )
        icon.pack(pady=(40, 20))

        title = ttk.Label(
            self.content_frame,
            text="Wszystko gotowe!",
            font=("Helvetica", 24, "bold")
        )
        title.pack(pady=(0, 20))

        desc = ttk.Label(
            self.content_frame,
            text=f"Witaj {self.parent_name}!\n\nMozesz juz zaczac korzystac z MediDose.",
            font=("Helvetica", 13),
            justify=CENTER
        )
        desc.pack(pady=(0, 40))

        # Summary
        summary_frame = ttk.Labelframe(self.content_frame, text="Podsumowanie", padding=15)
        summary_frame.pack(pady=20)

        ttk.Label(
            summary_frame,
            text=f"Rodzic: {self.parent_name}",
            font=("Helvetica", 11)
        ).pack(anchor=W, pady=5)

        if self.child_data:
            ttk.Label(
                summary_frame,
                text=f"Dziecko: {self.child_data.get('name', 'N/A')}",
                font=("Helvetica", 11)
            ).pack(anchor=W, pady=5)

    def go_back(self):
        """Go to previous step"""
        if self.current_step > 0:
            self.show_step(self.current_step - 1)

    def go_next(self):
        """Go to next step"""
        # Validate current step
        if not self.validate_step():
            return

        # Save data from current step
        self.save_step_data()

        if self.current_step < self.total_steps - 1:
            self.show_step(self.current_step + 1)
        else:
            # Finish wizard
            self.finish_wizard()

    def validate_step(self):
        """Validate current step data"""
        if self.current_step == 1:
            # Parent name
            if not self.name_var.get().strip():
                messagebox.showwarning("Blad", "Podaj swoje imie")
                return False

        elif self.current_step == 2:
            # Disclaimer
            if not self.disclaimer_var.get():
                messagebox.showwarning(
                    "Wymagana akceptacja",
                    "Musisz zaakceptowac warunki aby kontynuowac"
                )
                return False

        elif self.current_step == 3:
            # Child profile
            if not self.child_name_var.get().strip():
                messagebox.showwarning("Blad", "Podaj imie dziecka")
                return False

            if self.weight_var.get() <= 0:
                messagebox.showwarning("Blad", "Podaj prawidlowa wage")
                return False

            try:
                birth_date = self._get_birth_date()
                if birth_date >= date.today():
                    messagebox.showwarning("Blad", "Data urodzenia musi byc w przeszlosci")
                    return False
            except:
                messagebox.showwarning("Blad", "Nieprawidlowa data urodzenia")
                return False

        return True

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

    def save_step_data(self):
        """Save data from current step"""
        if self.current_step == 1:
            self.parent_name = self.name_var.get().strip()

        elif self.current_step == 3:
            # Parse height
            height = None
            if self.height_var.get():
                try:
                    height = float(self.height_var.get())
                except:
                    pass

            self.child_data = {
                'name': self.child_name_var.get().strip(),
                'birth_date': self._get_birth_date(),
                'weight': self.weight_var.get(),
                'height': height,
                'gender': self.gender_var.get()
            }

    def finish_wizard(self):
        """Complete wizard and save to database"""
        # Update user name
        if self.parent_name:
            user = db.get_user(self.user_id)
            if user:
                # Update via raw SQL (no update_user method)
                conn = db.connect()
                cursor = conn.cursor()
                cursor.execute("UPDATE users SET name = ? WHERE id = ?", (self.parent_name, self.user_id))
                conn.commit()
                db.close()

        # Create child profile
        if self.child_data:
            child = Child(
                user_id=self.user_id,
                **self.child_data,
                is_active=True
            )
            child_id = db.create_child(child)
            db.set_active_child(child_id, self.user_id)

        self.result = True
        self.window.destroy()

    def on_close(self):
        """Handle window close attempt"""
        if self._closing:
            return

        try:
            if self.window.winfo_exists():
                self._closing = True
                if messagebox.askyesno(
                    "Zamknac?",
                    "Czy na pewno chcesz zamknac przewodnik?\nAplikacja zostanie zamknieta."
                ):
                    self.result = False
                    self.window.destroy()
                else:
                    self._closing = False
        except:
            # Window already destroyed
            pass
