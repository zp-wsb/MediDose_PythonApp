# -*- coding: utf-8 -*-
"""
MediDose - Main GUI Application (Modern Redesign)
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from ..config import APP_NAME, APP_VERSION, THEME, WINDOW_SIZE
from ..database.db_manager import db
from .dialogs import WelcomeDialog, OnboardingWizard


class MediDoseApp:
    """Main application window with modern design"""

    def __init__(self):
        self.root = ttk.Window(themename=THEME)
        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry(WINDOW_SIZE)

        # Get or create user
        self.user = db.get_or_create_default_user()
        self.active_child = None

        # Check if first run (user has no name)
        if not self.user.name or self.user.name in ("Uzytkownik", "Rodzic"):
            # Show welcome dialog first
            welcome = WelcomeDialog(self.root)
            self.root.wait_window(welcome.window)

            if not welcome.result:
                # User closed welcome dialog - exit app
                self.root.destroy()
                return

            # Show onboarding wizard
            wizard = OnboardingWizard(self.root, self.user.id)
            self.root.wait_window(wizard.window)

            if not wizard.result:
                # User closed wizard - exit app
                self.root.destroy()
                return

            # Reload user after wizard
            self.user = db.get_user(self.user.id)

        # Create main UI
        self.create_widgets()
        self.load_active_child()

    def create_widgets(self):
        """Create main application layout"""
        # Main container
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=BOTH, expand=YES)

        # Header
        self.create_header(main_container)

        # Notebook (tabs)
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill=BOTH, expand=YES, padx=20, pady=(0, 20))

        # Create all tabs
        self.create_tabs()

    def create_header(self, parent):
        """Create application header"""
        header_frame = ttk.Frame(parent)
        header_frame.pack(fill=X, padx=20, pady=20)

        # Left side - welcome
        left_frame = ttk.Frame(header_frame)
        left_frame.pack(side=LEFT)

        self.welcome_label = ttk.Label(
            left_frame,
            text=f"Witaj, {self.user.name}! 👋",
            font=("Helvetica", 20, "bold"),
            bootstyle=PRIMARY
        )
        self.welcome_label.pack(anchor=W)

        subtitle = ttk.Label(
            left_frame,
            text="Kalkulator dawek lekow pediatrycznych",
            font=("Helvetica", 12),
            bootstyle=SECONDARY
        )
        subtitle.pack(anchor=W, pady=(5, 0))

        # Right side - active child info
        right_frame = ttk.Frame(header_frame)
        right_frame.pack(side=RIGHT)

        self.child_header_label = ttk.Label(
            right_frame,
            text="",
            font=("Helvetica", 11),
            bootstyle=INFO
        )
        self.child_header_label.pack()

    def create_tabs(self):
        """Create all application tabs"""
        # Import tab modules (will create these next)
        from .frames.home_frame import HomeFrame
        from .frames.wiki_frame import WikiFrame
        from .frames.assistant_frame import AssistantFrame
        from .frames.reports_frame import ReportsFrame
        from .frames.settings_frame import SettingsFrame

        # Home (Calculator)
        home_frame = HomeFrame(self.notebook, self)
        self.notebook.add(home_frame, text="🏠 Kalkulator")
        self.home_frame = home_frame

        # Wiki
        wiki_frame = WikiFrame(self.notebook, self)
        self.notebook.add(wiki_frame, text="📚 Wiki Lekow")

        # Assistant
        assistant_frame = AssistantFrame(self.notebook, self)
        self.notebook.add(assistant_frame, text="🤖 Asystent")

        # Reports
        reports_frame = ReportsFrame(self.notebook, self)
        self.notebook.add(reports_frame, text="📊 Raporty")

        # Settings
        settings_frame = SettingsFrame(self.notebook, self)
        self.notebook.add(settings_frame, text="⚙️ Ustawienia")

    def load_active_child(self):
        """Load active child profile"""
        self.active_child = db.get_active_child(self.user.id)
        self.update_child_header()

    def update_child_header(self):
        """Update child info in header"""
        if not self.active_child:
            self.child_header_label.config(text="Brak aktywnego profilu dziecka")
            return

        from ..calculator.dose_engine import calculator
        age = calculator.calculate_age(self.active_child.birth_date)

        info = f"👶 {self.active_child.name} | {age} lat | {self.active_child.weight} kg"
        self.child_header_label.config(text=info)

    def update_user_header(self):
        """Update user name in header"""
        self.welcome_label.config(text=f"Witaj, {self.user.name}! 👋")

    def refresh_all_frames(self):
        """Refresh all frames after data change"""
        self.load_active_child()
        if hasattr(self, 'home_frame'):
            self.home_frame.refresh()

    def run(self):
        """Start the application"""
        self.root.mainloop()
