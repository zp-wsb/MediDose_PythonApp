# -*- coding: utf-8 -*-
"""
MediDose - Settings Frame (Configuration & Admin Panel)
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
import os

from ...database.db_manager import db
from ...config import APP_NAME, APP_VERSION, MEDICAL_DISCLAIMER, DEFAULT_GPT_SYSTEM_PROMPT
from ...services.gpt_service import gpt_service
from ..dialogs import MedicineEditorDialog


class SettingsFrame(ttk.Frame):
    """Settings tab with configuration and admin panel"""

    def __init__(self, parent, app):
        super().__init__(parent, padding=20)
        self.app = app

        # Admin mode flag
        self.admin_mode = False

        # Create layout
        self.create_widgets()

    def create_widgets(self):
        """Create settings interface"""
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=X, pady=(0, 20))

        ttk.Label(
            header_frame,
            text="⚙️ Ustawienia",
            font=("Helvetica", 18, "bold"),
            bootstyle=PRIMARY
        ).pack(side=LEFT)

        # Create notebook for settings sections
        settings_notebook = ttk.Notebook(self)
        settings_notebook.pack(fill=BOTH, expand=YES)

        # Tabs
        self.create_profile_tab(settings_notebook)
        self.create_children_tab(settings_notebook)
        self.create_api_tab(settings_notebook)
        self.create_admin_tab(settings_notebook)
        self.create_about_tab(settings_notebook)

    def create_profile_tab(self, parent):
        """User profile settings"""
        tab = ttk.Frame(parent, padding=20)
        parent.add(tab, text="👤 Profil rodzica")

        ttk.Label(
            tab,
            text="Ustawienia profilu rodzica",
            font=("Helvetica", 14, "bold")
        ).pack(anchor=W, pady=(0, 20))

        # Name
        form_frame = ttk.Frame(tab)
        form_frame.pack(fill=X, pady=(0, 20))

        ttk.Label(
            form_frame,
            text="Twoje imię:",
            font=("Helvetica", 11)
        ).grid(row=0, column=0, sticky=W, pady=10, padx=(0, 15))

        self.parent_name_var = ttk.StringVar(value=self.app.user.name)
        ttk.Entry(
            form_frame,
            textvariable=self.parent_name_var,
            width=30,
            font=("Helvetica", 11)
        ).grid(row=0, column=1, pady=10)

        # Save button
        ttk.Button(
            tab,
            text="💾 Zapisz zmiany",
            command=self.save_parent_profile,
            bootstyle=SUCCESS,
            width=20
        ).pack(anchor=W)

    def create_children_tab(self, parent):
        """Children profiles management"""
        tab = ttk.Frame(parent, padding=20)
        parent.add(tab, text="👶 Profile dzieci")

        ttk.Label(
            tab,
            text="Zarządzanie profilami dzieci",
            font=("Helvetica", 14, "bold")
        ).pack(anchor=W, pady=(0, 20))

        # List of children
        list_frame = ttk.Frame(tab)
        list_frame.pack(fill=BOTH, expand=YES, pady=(0, 20))

        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.children_listbox = ttk.Treeview(
            list_frame,
            columns=('name', 'age', 'weight', 'active'),
            show='headings',
            yscrollcommand=scrollbar.set,
            height=10
        )
        self.children_listbox.pack(side=LEFT, fill=BOTH, expand=YES)
        scrollbar.config(command=self.children_listbox.yview)

        # Configure columns
        self.children_listbox.heading('name', text='Imię')
        self.children_listbox.heading('age', text='Wiek')
        self.children_listbox.heading('weight', text='Waga (kg)')
        self.children_listbox.heading('active', text='Status')

        self.children_listbox.column('name', width=150)
        self.children_listbox.column('age', width=80)
        self.children_listbox.column('weight', width=100)
        self.children_listbox.column('active', width=100)

        # Buttons
        btn_frame = ttk.Frame(tab)
        btn_frame.pack(fill=X)

        ttk.Button(
            btn_frame,
            text="🔄 Odśwież listę",
            command=self.refresh_children_list,
            bootstyle=INFO,
            width=18
        ).pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            btn_frame,
            text="✓ Ustaw jako aktywny",
            command=self.set_active_child,
            bootstyle=SUCCESS,
            width=20
        ).pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            btn_frame,
            text="🗑️ Usuń profil",
            command=self.delete_child_profile,
            bootstyle=DANGER,
            width=15
        ).pack(side=LEFT)

        # Load children
        self.refresh_children_list()

    def create_api_tab(self, parent):
        """API configuration"""
        tab = ttk.Frame(parent, padding=20)
        parent.add(tab, text="🔑 API")

        ttk.Label(
            tab,
            text="Konfiguracja OpenAI API",
            font=("Helvetica", 14, "bold")
        ).pack(anchor=W, pady=(0, 20))

        # API Key
        form_frame = ttk.Frame(tab)
        form_frame.pack(fill=X, pady=(0, 20))

        ttk.Label(
            form_frame,
            text="OpenAI API Key:",
            font=("Helvetica", 11)
        ).grid(row=0, column=0, sticky=W, pady=10, padx=(0, 15))

        self.api_key_var = ttk.StringVar(value=os.getenv('OPENAI_API_KEY', ''))
        api_entry = ttk.Entry(
            form_frame,
            textvariable=self.api_key_var,
            width=50,
            font=("Helvetica", 11),
            show='*'
        )
        api_entry.grid(row=0, column=1, pady=10)

        # Info
        info_text = """Klucz API potrzebny do korzystania z Asystenta GPT.
Uzyskaj klucz na: https://platform.openai.com/api-keys"""

        ttk.Label(
            tab,
            text=info_text,
            font=("Helvetica", 10),
            bootstyle=INFO,
            wraplength=500
        ).pack(anchor=W, pady=(0, 20))

        # GPT System Prompt
        ttk.Label(
            tab,
            text="System Prompt dla asystenta:",
            font=("Helvetica", 11, "bold")
        ).pack(anchor=W, pady=(0, 10))

        text_container = ttk.Frame(tab)
        text_container.pack(fill=BOTH, expand=YES, pady=(0, 20))

        scrollbar = ttk.Scrollbar(text_container)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.prompt_text = ttk.Text(
            text_container,
            wrap=WORD,
            height=10,
            font=("Helvetica", 10),
            yscrollcommand=scrollbar.set
        )
        self.prompt_text.pack(side=LEFT, fill=BOTH, expand=YES)
        scrollbar.config(command=self.prompt_text.yview)

        self.prompt_text.insert(END, DEFAULT_GPT_SYSTEM_PROMPT)

        # Buttons
        btn_frame = ttk.Frame(tab)
        btn_frame.pack(fill=X)

        ttk.Button(
            btn_frame,
            text="💾 Zapisz konfigurację",
            command=self.save_api_config,
            bootstyle=SUCCESS,
            width=20
        ).pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            btn_frame,
            text="🔄 Przywróć domyślny",
            command=self.reset_prompt,
            bootstyle=SECONDARY,
            width=20
        ).pack(side=LEFT)

    def create_admin_tab(self, parent):
        """Admin panel for medicine management"""
        self.admin_tab = ttk.Frame(parent, padding=20)
        parent.add(self.admin_tab, text="🔐 Panel Admina")

        # Password protection
        if not self.admin_mode:
            self.create_admin_login(self.admin_tab)
        else:
            self.create_admin_panel(self.admin_tab)

    def create_admin_login(self, parent):
        """Admin login screen"""
        ttk.Label(
            parent,
            text="🔐 Panel administracyjny",
            font=("Helvetica", 14, "bold")
        ).pack(anchor=W, pady=(0, 20))

        ttk.Label(
            parent,
            text="Dostęp do edycji bazy leków wymaga hasła administratora.",
            font=("Helvetica", 11)
        ).pack(anchor=W, pady=(0, 20))

        # Password field
        form_frame = ttk.Frame(parent)
        form_frame.pack(fill=X, pady=(0, 20))

        ttk.Label(
            form_frame,
            text="Hasło:",
            font=("Helvetica", 11)
        ).grid(row=0, column=0, sticky=W, pady=10, padx=(0, 15))

        self.admin_pass_var = ttk.StringVar()
        pass_entry = ttk.Entry(
            form_frame,
            textvariable=self.admin_pass_var,
            width=30,
            font=("Helvetica", 11),
            show='*'
        )
        pass_entry.grid(row=0, column=1, pady=10)
        pass_entry.bind('<Return>', lambda e: self.check_admin_password())

        # Login button
        ttk.Button(
            parent,
            text="🔓 Zaloguj",
            command=self.check_admin_password,
            bootstyle=PRIMARY,
            width=15
        ).pack(anchor=W)

        ttk.Label(
            parent,
            text="Domyślne hasło: admin123",
            font=("Helvetica", 9),
            bootstyle=SECONDARY
        ).pack(anchor=W, pady=(10, 0))

    def create_admin_panel(self, parent):
        """Admin panel content"""
        ttk.Label(
            parent,
            text="Panel administracyjny",
            font=("Helvetica", 14, "bold"),
            bootstyle=SUCCESS
        ).pack(anchor=W, pady=(0, 10))

        ttk.Label(
            parent,
            text="✓ Zalogowano jako administrator",
            font=("Helvetica", 11),
            bootstyle=SUCCESS
        ).pack(anchor=W, pady=(0, 20))

        # Medicine list
        ttk.Label(
            parent,
            text="Baza leków:",
            font=("Helvetica", 12, "bold")
        ).pack(anchor=W, pady=(0, 10))

        list_container = ttk.Frame(parent)
        list_container.pack(fill=BOTH, expand=YES, pady=(0, 15))

        scrollbar = ttk.Scrollbar(list_container)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.med_admin_listbox = ttk.Treeview(
            list_container,
            columns=('name', 'category', 'active'),
            show='headings',
            yscrollcommand=scrollbar.set,
            height=12
        )
        self.med_admin_listbox.pack(side=LEFT, fill=BOTH, expand=YES)
        scrollbar.config(command=self.med_admin_listbox.yview)

        self.med_admin_listbox.heading('name', text='Nazwa leku')
        self.med_admin_listbox.heading('category', text='Kategoria')
        self.med_admin_listbox.heading('active', text='Status')

        self.med_admin_listbox.column('name', width=250)
        self.med_admin_listbox.column('category', width=200)
        self.med_admin_listbox.column('active', width=100)

        # Load medicines
        self.refresh_medicine_admin_list()

        # Buttons
        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=X)

        ttk.Button(
            btn_frame,
            text="🔄 Odśwież",
            command=self.refresh_medicine_admin_list,
            bootstyle=INFO,
            width=15
        ).pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            btn_frame,
            text="✏️ Edytuj lek",
            command=self.edit_medicine,
            bootstyle=WARNING,
            width=15
        ).pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            btn_frame,
            text="🔄 Aktywuj/Dezaktywuj",
            command=self.toggle_medicine_active,
            bootstyle=SECONDARY,
            width=20
        ).pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            btn_frame,
            text="➕ Dodaj nowy lek",
            command=self.add_new_medicine,
            bootstyle=SUCCESS,
            width=18
        ).pack(side=LEFT)

    def create_about_tab(self, parent):
        """About application"""
        tab = ttk.Frame(parent, padding=20)
        parent.add(tab, text="ℹ️ O aplikacji")

        # Logo/Title
        ttk.Label(
            tab,
            text=f"💊 {APP_NAME}",
            font=("Helvetica", 24, "bold"),
            bootstyle=PRIMARY
        ).pack(pady=(20, 10))

        ttk.Label(
            tab,
            text=f"Wersja {APP_VERSION}",
            font=("Helvetica", 12)
        ).pack(pady=(0, 30))

        # Description
        about_text = """Kalkulator dawek leków pediatrycznych

Aplikacja wspiera rodziców i opiekunów w obliczaniu prawidłowych
dawek leków dla dzieci na podstawie wagi, wieku i wzrostu.

Funkcje:
• Automatyczne obliczanie dawek dla 20 leków pediatrycznych
• System ostrzeżeń bezpieczeństwa
• Historia dawkowania z eksportem do PDF
• Asystent farmaceutyczny GPT
• Baza wiedzy o lekach

⚠️ WAŻNE: Aplikacja służy wyłącznie celom informacyjnym.
Zawsze konsultuj dawkowanie z lekarzem lub farmaceutą!"""

        ttk.Label(
            tab,
            text=about_text,
            font=("Helvetica", 11),
            justify=CENTER
        ).pack(pady=(0, 30))

        # Credits
        ttk.Label(
            tab,
            text="© 2024 MediDose Project",
            font=("Helvetica", 10),
            bootstyle=SECONDARY
        ).pack()

    # Event handlers

    def save_parent_profile(self):
        """Save parent profile changes"""
        new_name = self.parent_name_var.get().strip()
        if not new_name:
            messagebox.showwarning("Błąd", "Imię nie może być puste")
            return

        # Update in database
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET name = ? WHERE id = ?", (new_name, self.app.user.id))
        conn.commit()
        db.close()

        # Reload user
        self.app.user = db.get_user(self.app.user.id)

        # Refresh header
        self.app.update_user_header()

        messagebox.showinfo("Zapisano", "Profil został zaktualizowany")

    def refresh_children_list(self):
        """Refresh children list"""
        from ...calculator.dose_engine import calculator

        # Clear
        for item in self.children_listbox.get_children():
            self.children_listbox.delete(item)

        # Load
        children = db.get_all_children(self.app.user.id)

        for child in children:
            age = calculator.calculate_age(child.birth_date)
            status = "Aktywny" if child.is_active else "Nieaktywny"

            self.children_listbox.insert(
                '',
                'end',
                values=(child.name, f"{age} lat", child.weight, status),
                tags=(str(child.id),)
            )

    def set_active_child(self):
        """Set selected child as active"""
        selection = self.children_listbox.selection()
        if not selection:
            messagebox.showwarning("Brak wyboru", "Wybierz profil z listy")
            return

        item = selection[0]
        tags = self.children_listbox.item(item, 'tags')
        child_id = int(tags[0])

        db.set_active_child(child_id, self.app.user.id)
        self.app.load_active_child()
        self.refresh_children_list()

        messagebox.showinfo("Zmieniono", "Profil został ustawiony jako aktywny")

    def delete_child_profile(self):
        """Delete selected child profile"""
        selection = self.children_listbox.selection()
        if not selection:
            messagebox.showwarning("Brak wyboru", "Wybierz profil do usunięcia")
            return

        if not messagebox.askyesno(
            "Potwierdź usunięcie",
            "Czy na pewno chcesz usunąć ten profil?\nTa operacja jest nieodwracalna!"
        ):
            return

        item = selection[0]
        tags = self.children_listbox.item(item, 'tags')
        child_id = int(tags[0])

        db.delete_child(child_id)
        self.refresh_children_list()
        self.app.load_active_child()

        messagebox.showinfo("Usunięto", "Profil został usunięty")

    def save_api_config(self):
        """Save API configuration"""
        # Save API key to .env (in production, should be more secure)
        api_key = self.api_key_var.get().strip()

        if api_key:
            # Update environment
            os.environ['OPENAI_API_KEY'] = api_key

            # Reinitialize GPT service
            from ...services.gpt_service import GPTService
            global gpt_service
            gpt_service = GPTService(api_key=api_key)

            # Save system prompt
            prompt = self.prompt_text.get(1.0, END).strip()
            gpt_service.set_system_prompt(prompt)

            messagebox.showinfo(
                "Zapisano",
                "Konfiguracja API została zapisana.\nUwaga: Klucz API nie jest przechowywany permanentnie."
            )
        else:
            messagebox.showwarning("Błąd", "Podaj klucz API")

    def reset_prompt(self):
        """Reset system prompt to default"""
        self.prompt_text.delete(1.0, END)
        self.prompt_text.insert(END, DEFAULT_GPT_SYSTEM_PROMPT)

    def check_admin_password(self):
        """Check admin password"""
        password = self.admin_pass_var.get()

        if password == "admin123":
            self.admin_mode = True

            # Clear admin tab and reload with admin panel
            for widget in self.admin_tab.winfo_children():
                widget.destroy()

            self.create_admin_panel(self.admin_tab)

            messagebox.showinfo("Zalogowano", "Dostęp przyznany - panel odblokowany!")
        else:
            messagebox.showerror("Błąd", "Nieprawidłowe hasło")

    def refresh_medicine_admin_list(self):
        """Refresh medicine list in admin panel"""
        if not self.admin_mode:
            return

        # Clear
        for item in self.med_admin_listbox.get_children():
            self.med_admin_listbox.delete(item)

        # Load
        medicines = db.get_all_medicines(active_only=False)

        for med in medicines:
            status = "Aktywny" if med.is_active else "Nieaktywny"

            self.med_admin_listbox.insert(
                '',
                'end',
                values=(med.name, med.category, status),
                tags=(str(med.id),)
            )

    def edit_medicine(self):
        """Edit selected medicine"""
        selection = self.med_admin_listbox.selection()
        if not selection:
            messagebox.showwarning("Błąd", "Wybierz lek z listy")
            return

        # Get medicine ID from tags
        item = selection[0]
        tags = self.med_admin_listbox.item(item, 'tags')
        if not tags:
            return

        medicine_id = int(tags[0])
        medicine = db.get_medicine(medicine_id)

        if not medicine:
            messagebox.showerror("Błąd", "Nie znaleziono leku w bazie")
            return

        # Open editor
        editor = MedicineEditorDialog(self, medicine)
        self.wait_window(editor.dialog)

        if editor.result:
            self.refresh_medicine_admin_list()

    def toggle_medicine_active(self):
        """Toggle medicine active status"""
        selection = self.med_admin_listbox.selection()
        if not selection:
            messagebox.showwarning("Błąd", "Wybierz lek z listy")
            return

        # Get medicine ID from tags
        item = selection[0]
        tags = self.med_admin_listbox.item(item, 'tags')
        if not tags:
            return

        medicine_id = int(tags[0])
        medicine = db.get_medicine(medicine_id)

        if not medicine:
            messagebox.showerror("Błąd", "Nie znaleziono leku w bazie")
            return

        # Toggle active status
        medicine.is_active = not medicine.is_active
        db.update_medicine(medicine)

        status = "aktywowany" if medicine.is_active else "dezaktywowany"
        messagebox.showinfo("Sukces", f"Lek '{medicine.name}' został {status}")
        self.refresh_medicine_admin_list()

    def add_new_medicine(self):
        """Add new medicine to database"""
        editor = MedicineEditorDialog(self, medicine=None)
        self.wait_window(editor.dialog)

        if editor.result:
            self.refresh_medicine_admin_list()
