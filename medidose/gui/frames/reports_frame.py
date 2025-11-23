# -*- coding: utf-8 -*-
"""
MediDose - Reports Frame (Dose History & Export)
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox, filedialog
from datetime import datetime, timedelta

from ...database.db_manager import db
from ...calculator.dose_engine import calculator
from ...services.pdf_service import pdf_service


class ReportsFrame(ttk.Frame):
    """Reports tab with dose history and PDF export"""

    def __init__(self, parent, app):
        super().__init__(parent, padding=20)
        self.app = app

        # Create layout
        self.create_widgets()
        self.refresh_history()

    def create_widgets(self):
        """Create reports interface"""
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=X, pady=(0, 20))

        ttk.Label(
            header_frame,
            text="📊 Historia dawkowania",
            font=("Helvetica", 18, "bold"),
            bootstyle=PRIMARY
        ).pack(side=LEFT)

        # Export button
        ttk.Button(
            header_frame,
            text="📄 Eksportuj do PDF",
            command=self.export_to_pdf,
            bootstyle=SUCCESS,
            width=20
        ).pack(side=RIGHT)

        # Filters
        filter_frame = ttk.Labelframe(self, text="Filtry", padding=15)
        filter_frame.pack(fill=X, pady=(0, 20))

        # Date range
        date_container = ttk.Frame(filter_frame)
        date_container.pack(fill=X, pady=(0, 10))

        ttk.Label(
            date_container,
            text="Zakres dat:",
            font=("Helvetica", 11)
        ).pack(side=LEFT, padx=(0, 10))

        self.date_range_var = ttk.StringVar(value="Ostatnie 30 dni")
        date_combo = ttk.Combobox(
            date_container,
            textvariable=self.date_range_var,
            state='readonly',
            width=20
        )
        date_combo['values'] = [
            "Ostatnie 7 dni",
            "Ostatnie 30 dni",
            "Ostatnie 90 dni",
            "Ostatni rok",
            "Wszystkie"
        ]
        date_combo.pack(side=LEFT, padx=(0, 20))
        date_combo.bind('<<ComboboxSelected>>', lambda e: self.refresh_history())

        # Child filter
        ttk.Label(
            date_container,
            text="Dziecko:",
            font=("Helvetica", 11)
        ).pack(side=LEFT, padx=(0, 10))

        self.child_filter_var = ttk.StringVar(value="Aktywny profil")
        self.child_filter_combo = ttk.Combobox(
            date_container,
            textvariable=self.child_filter_var,
            state='readonly',
            width=20
        )
        self.child_filter_combo.pack(side=LEFT)
        self.child_filter_combo.bind('<<ComboboxSelected>>', lambda e: self.refresh_history())

        # Refresh button
        ttk.Button(
            filter_frame,
            text="🔄 Odśwież",
            command=self.refresh_history,
            bootstyle=INFO,
            width=15
        ).pack(side=LEFT)

        # History table
        table_frame = ttk.Frame(self)
        table_frame.pack(fill=BOTH, expand=YES)

        # Scrollbars
        vsb = ttk.Scrollbar(table_frame)
        vsb.pack(side=RIGHT, fill=Y)

        hsb = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        hsb.pack(side=BOTTOM, fill=X)

        # Treeview
        self.history_tree = ttk.Treeview(
            table_frame,
            columns=('date', 'child', 'medicine', 'dose', 'notes'),
            show='headings',
            yscrollcommand=vsb.set,
            xscrollcommand=hsb.set
        )
        self.history_tree.pack(side=LEFT, fill=BOTH, expand=YES)

        vsb.config(command=self.history_tree.yview)
        hsb.config(command=self.history_tree.xview)

        # Configure columns
        self.history_tree.heading('date', text='Data i godzina')
        self.history_tree.heading('child', text='Dziecko')
        self.history_tree.heading('medicine', text='Lek')
        self.history_tree.heading('dose', text='Dawka')
        self.history_tree.heading('notes', text='Uwagi')

        self.history_tree.column('date', width=150)
        self.history_tree.column('child', width=120)
        self.history_tree.column('medicine', width=200)
        self.history_tree.column('dose', width=100)
        self.history_tree.column('notes', width=200)

        # Make sortable
        for col in ('date', 'child', 'medicine', 'dose'):
            self.history_tree.heading(col, text=self.history_tree.heading(col)['text'],
                                     command=lambda c=col: self.sort_by_column(c))

        # Context menu
        self.create_context_menu()

        # Stats section
        stats_frame = ttk.Labelframe(self, text="Statystyki", padding=15)
        stats_frame.pack(fill=X, pady=(20, 0))

        self.stats_label = ttk.Label(
            stats_frame,
            text="",
            font=("Helvetica", 11),
            justify=LEFT
        )
        self.stats_label.pack(anchor=W)

        # Storage for current data
        self.current_history = []

    def create_context_menu(self):
        """Create right-click context menu"""
        self.context_menu = ttk.Menu(self.history_tree)
        self.context_menu.add_command(label="Usuń wpis", command=self.delete_entry)

        def show_context(event):
            item = self.history_tree.identify_row(event.y)
            if item:
                self.history_tree.selection_set(item)
                self.context_menu.post(event.x_root, event.y_root)

        self.history_tree.bind('<Button-3>', show_context)

    def refresh_history(self):
        """Refresh history table"""
        # Clear table
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)

        # Get child filter
        child_filter = self.child_filter_var.get()
        child_id = None

        if child_filter == "Aktywny profil":
            if self.app.active_child:
                child_id = self.app.active_child.id
        elif child_filter != "Wszystkie":
            # Find child by name
            children = db.get_all_children(self.app.user.id)
            for child in children:
                if child.name == child_filter:
                    child_id = child.id
                    break

        # Get history
        all_history = db.get_dose_history(child_id=child_id, limit=1000)

        # Filter by date range
        date_range = self.date_range_var.get()
        now = datetime.now()

        if date_range == "Ostatnie 7 dni":
            cutoff = now - timedelta(days=7)
        elif date_range == "Ostatnie 30 dni":
            cutoff = now - timedelta(days=30)
        elif date_range == "Ostatnie 90 dni":
            cutoff = now - timedelta(days=90)
        elif date_range == "Ostatni rok":
            cutoff = now - timedelta(days=365)
        else:  # Wszystkie
            cutoff = None

        # Filter and populate
        self.current_history = []
        medicine_counts = {}

        for record in all_history:
            # Date filter
            if cutoff and record.timestamp < cutoff:
                continue

            # Convert to dict for export
            record_dict = {
                'id': record.id,
                'timestamp': record.timestamp,
                'child_name': record.child_name,
                'medicine_name': record.medicine_name,
                'dose': record.calculated_dose,
                'unit': record.unit,
                'notes': record.notes
            }
            self.current_history.append(record_dict)

            # Insert into table
            timestamp_str = record.timestamp.strftime("%d.%m.%Y %H:%M")
            dose_str = f"{record.calculated_dose} {record.unit}"

            self.history_tree.insert(
                '',
                'end',
                values=(
                    timestamp_str,
                    record.child_name,
                    record.medicine_name,
                    dose_str,
                    record.notes or ''
                ),
                tags=(str(record.id),)
            )

            # Count medicines for stats
            med_name = record.medicine_name
            medicine_counts[med_name] = medicine_counts.get(med_name, 0) + 1

        # Update stats
        self.update_stats(len(self.current_history), medicine_counts)

        # Update child filter options
        children = db.get_all_children(self.app.user.id)
        child_names = ["Aktywny profil", "Wszystkie"] + [c.name for c in children]
        self.child_filter_combo['values'] = child_names

    def update_stats(self, total_count: int, medicine_counts: dict):
        """Update statistics display"""
        if total_count == 0:
            self.stats_label.config(text="Brak danych do wyświetlenia")
            return

        # Most common medicine
        most_common = max(medicine_counts.items(), key=lambda x: x[1]) if medicine_counts else None

        stats_text = f"Łącznie zapisanych dawek: {total_count}\n"

        if most_common:
            stats_text += f"Najczęściej podawany lek: {most_common[0]} ({most_common[1]}x)"

        self.stats_label.config(text=stats_text)

    def sort_by_column(self, col):
        """Sort table by column"""
        # Get all items
        items = [(self.history_tree.set(item, col), item)
                for item in self.history_tree.get_children('')]

        # Sort
        items.sort()

        # Rearrange
        for index, (val, item) in enumerate(items):
            self.history_tree.move(item, '', index)

    def delete_entry(self):
        """Delete selected history entry"""
        selection = self.history_tree.selection()
        if not selection:
            return

        if not messagebox.askyesno(
            "Usuń wpis",
            "Czy na pewno chcesz usunąć ten wpis z historii?"
        ):
            return

        # Get ID from tags
        item = selection[0]
        tags = self.history_tree.item(item, 'tags')
        if not tags:
            return

        history_id = int(tags[0])

        # Delete from database
        db.delete_dose_history(history_id)

        # Refresh table
        self.refresh_history()

        messagebox.showinfo("Usunięto", "Wpis został usunięty z historii")

    def export_to_pdf(self):
        """Export current view to PDF"""
        if not self.current_history:
            messagebox.showwarning(
                "Brak danych",
                "Brak danych do eksportu"
            )
            return

        # Get active child data
        if not self.app.active_child:
            messagebox.showwarning(
                "Brak profilu",
                "Wybierz profil dziecka"
            )
            return

        # Ask for save location
        default_filename = f"raport_dawkowania_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

        filepath = filedialog.asksaveasfilename(
            title="Zapisz raport PDF",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
            initialfile=default_filename
        )

        if not filepath:
            return

        # Prepare child data
        age = calculator.calculate_age(self.app.active_child.birth_date)
        child_data = {
            'name': self.app.active_child.name,
            'age': age,
            'weight': self.app.active_child.weight,
            'height': self.app.active_child.height
        }

        # Generate PDF
        result = pdf_service.generate_dose_history_report(
            child_data=child_data,
            history_records=self.current_history,
            filepath=filepath
        )

        if result['success']:
            messagebox.showinfo(
                "Sukces",
                f"Raport został zapisany:\n{filepath}"
            )
        else:
            messagebox.showerror(
                "Błąd",
                f"Nie udało się wygenerować raportu:\n{result['error']}"
            )
