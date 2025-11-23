# -*- coding: utf-8 -*-
"""
MediDose - Database Manager (SQLite)
"""
import sqlite3
from datetime import datetime, date
from typing import List, Optional
from pathlib import Path

from .models import User, Child, Medicine, DoseHistory, Setting
from ..config import DB_PATH


class DatabaseManager:
    """Manages all database operations for MediDose"""

    def __init__(self, db_path: Path = DB_PATH):
        self.db_path = db_path
        self.connection: Optional[sqlite3.Connection] = None
        self.initialize_database()

    def connect(self):
        """Create database connection"""
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row  # Enable column access by name
        return self.connection

    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()

    def initialize_database(self):
        """Create all tables if they don't exist"""
        conn = self.connect()
        cursor = conn.cursor()

        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Children table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS children (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                birth_date DATE,
                weight REAL NOT NULL,
                height REAL,
                gender TEXT CHECK(gender IN ('male', 'female', 'other')) DEFAULT 'other',
                is_active BOOLEAN DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        # Medicines table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS medicines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                active_substance TEXT,
                category TEXT,
                icon TEXT DEFAULT '=�',
                form TEXT,
                dose_formula TEXT,
                max_daily_dose_formula TEXT,
                frequency TEXT,
                unit TEXT DEFAULT 'mg',
                description TEXT,
                contraindications TEXT,
                side_effects TEXT,
                is_active BOOLEAN DEFAULT 1
            )
        """)

        # Dose history table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS dose_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                child_id INTEGER NOT NULL,
                medicine_id INTEGER NOT NULL,
                age_at_calc INTEGER,
                weight_at_calc REAL,
                calculated_dose REAL,
                max_daily_dose REAL,
                unit TEXT DEFAULT 'mg',
                notes TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (child_id) REFERENCES children(id) ON DELETE CASCADE,
                FOREIGN KEY (medicine_id) REFERENCES medicines(id)
            )
        """)

        # Settings table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        """)

        conn.commit()
        self.close()

    # === USER OPERATIONS ===

    def create_user(self, name: str) -> int:
        """Create new user and return ID"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (name) VALUES (?)", (name,))
        user_id = cursor.lastrowid
        conn.commit()
        self.close()
        return user_id

    def get_user(self, user_id: int) -> Optional[User]:
        """Get user by ID"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        self.close()

        if row:
            return User(
                id=row['id'],
                name=row['name'],
                created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None
            )
        return None

    def get_or_create_default_user(self) -> User:
        """Get first user or create default one"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users LIMIT 1")
        row = cursor.fetchone()
        self.close()

        if row:
            return User(
                id=row['id'],
                name=row['name'],
                created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None
            )
        else:
            # Create default user
            user_id = self.create_user("Rodzic")
            return self.get_user(user_id)

    # === CHILD OPERATIONS ===

    def create_child(self, child: Child) -> int:
        """Create new child profile and return ID"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO children (user_id, name, birth_date, weight, height, gender, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            child.user_id,
            child.name,
            child.birth_date.isoformat() if child.birth_date else None,
            child.weight,
            child.height,
            child.gender,
            child.is_active
        ))
        child_id = cursor.lastrowid
        conn.commit()
        self.close()
        return child_id

    def update_child(self, child: Child):
        """Update existing child profile"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE children
            SET name = ?, birth_date = ?, weight = ?, height = ?, gender = ?, is_active = ?
            WHERE id = ?
        """, (
            child.name,
            child.birth_date.isoformat() if child.birth_date else None,
            child.weight,
            child.height,
            child.gender,
            child.is_active,
            child.id
        ))
        conn.commit()
        self.close()

    def get_child(self, child_id: int) -> Optional[Child]:
        """Get child by ID"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM children WHERE id = ?", (child_id,))
        row = cursor.fetchone()
        self.close()

        if row:
            return self._row_to_child(row)
        return None

    def get_all_children(self, user_id: int) -> List[Child]:
        """Get all children for a user"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM children WHERE user_id = ? ORDER BY name", (user_id,))
        rows = cursor.fetchall()
        self.close()

        return [self._row_to_child(row) for row in rows]

    def get_active_child(self, user_id: int) -> Optional[Child]:
        """Get currently active child profile"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM children WHERE user_id = ? AND is_active = 1 LIMIT 1", (user_id,))
        row = cursor.fetchone()
        self.close()

        if row:
            return self._row_to_child(row)
        return None

    def set_active_child(self, child_id: int, user_id: int):
        """Set a child as active (deactivate others)"""
        conn = self.connect()
        cursor = conn.cursor()

        # Deactivate all children for this user
        cursor.execute("UPDATE children SET is_active = 0 WHERE user_id = ?", (user_id,))

        # Activate selected child
        cursor.execute("UPDATE children SET is_active = 1 WHERE id = ?", (child_id,))

        conn.commit()
        self.close()

    def update_child(self, child: Child):
        """Update existing child profile"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE children
            SET name = ?, birth_date = ?, weight = ?, height = ?, gender = ?
            WHERE id = ?
        """, (
            child.name,
            child.birth_date.isoformat() if child.birth_date else None,
            child.weight,
            child.height,
            child.gender,
            child.id
        ))
        conn.commit()
        self.close()

    def delete_child(self, child_id: int):
        """Delete child profile"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM children WHERE id = ?", (child_id,))
        conn.commit()
        self.close()

    def _row_to_child(self, row) -> Child:
        """Convert database row to Child object"""
        return Child(
            id=row['id'],
            user_id=row['user_id'],
            name=row['name'],
            birth_date=date.fromisoformat(row['birth_date']) if row['birth_date'] else None,
            weight=row['weight'],
            height=row['height'],
            gender=row['gender'],
            is_active=bool(row['is_active'])
        )

    # === MEDICINE OPERATIONS ===

    def create_medicine(self, medicine: Medicine) -> int:
        """Create new medicine and return ID"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO medicines (
                name, active_substance, category, icon, form,
                dose_formula, max_daily_dose_formula, frequency, unit,
                description, contraindications, side_effects, is_active
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            medicine.name, medicine.active_substance, medicine.category, medicine.icon, medicine.form,
            medicine.dose_formula, medicine.max_daily_dose_formula, medicine.frequency, medicine.unit,
            medicine.description, medicine.contraindications, medicine.side_effects, medicine.is_active
        ))
        medicine_id = cursor.lastrowid
        conn.commit()
        self.close()
        return medicine_id

    def update_medicine(self, medicine: Medicine):
        """Update existing medicine"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE medicines
            SET active_substance = ?, category = ?, icon = ?, form = ?,
                dose_formula = ?, max_daily_dose_formula = ?, frequency = ?, unit = ?,
                description = ?, contraindications = ?, side_effects = ?, is_active = ?
            WHERE id = ?
        """, (
            medicine.active_substance, medicine.category, medicine.icon, medicine.form,
            medicine.dose_formula, medicine.max_daily_dose_formula, medicine.frequency, medicine.unit,
            medicine.description, medicine.contraindications, medicine.side_effects, medicine.is_active,
            medicine.id
        ))
        conn.commit()
        self.close()

    def delete_medicine(self, medicine_id: int):
        """Delete medicine from database"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM medicines WHERE id = ?", (medicine_id,))
        conn.commit()
        self.close()

    def get_medicine(self, medicine_id: int) -> Optional[Medicine]:
        """Get medicine by ID"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM medicines WHERE id = ?", (medicine_id,))
        row = cursor.fetchone()
        self.close()

        if row:
            return self._row_to_medicine(row)
        return None

    def get_medicine_by_name(self, name: str) -> Optional[Medicine]:
        """Get medicine by name"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM medicines WHERE name = ?", (name,))
        row = cursor.fetchone()
        self.close()

        if row:
            return self._row_to_medicine(row)
        return None

    def get_all_medicines(self, active_only: bool = True) -> List[Medicine]:
        """Get all medicines"""
        conn = self.connect()
        cursor = conn.cursor()

        if active_only:
            cursor.execute("SELECT * FROM medicines WHERE is_active = 1 ORDER BY name")
        else:
            cursor.execute("SELECT * FROM medicines ORDER BY name")

        rows = cursor.fetchall()
        self.close()

        return [self._row_to_medicine(row) for row in rows]

    def _row_to_medicine(self, row) -> Medicine:
        """Convert database row to Medicine object"""
        return Medicine(
            id=row['id'],
            name=row['name'],
            active_substance=row['active_substance'],
            category=row['category'],
            icon=row['icon'],
            form=row['form'],
            dose_formula=row['dose_formula'],
            max_daily_dose_formula=row['max_daily_dose_formula'],
            frequency=row['frequency'],
            unit=row['unit'],
            description=row['description'],
            contraindications=row['contraindications'],
            side_effects=row['side_effects'],
            is_active=bool(row['is_active'])
        )

    # === DOSE HISTORY OPERATIONS ===

    def create_dose_history(self, history: DoseHistory) -> int:
        """Save dose calculation to history"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO dose_history (
                child_id, medicine_id, age_at_calc, weight_at_calc,
                calculated_dose, max_daily_dose, unit, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            history.child_id, history.medicine_id, history.age_at_calc, history.weight_at_calc,
            history.calculated_dose, history.max_daily_dose, history.unit, history.notes
        ))
        history_id = cursor.lastrowid
        conn.commit()
        self.close()
        return history_id

    def get_dose_history(self, child_id: Optional[int] = None, limit: int = 100) -> List[DoseHistory]:
        """Get dose history with medicine and child names"""
        conn = self.connect()
        cursor = conn.cursor()

        if child_id:
            cursor.execute("""
                SELECT dh.*, c.name as child_name, m.name as medicine_name
                FROM dose_history dh
                JOIN children c ON dh.child_id = c.id
                JOIN medicines m ON dh.medicine_id = m.id
                WHERE dh.child_id = ?
                ORDER BY dh.timestamp DESC
                LIMIT ?
            """, (child_id, limit))
        else:
            cursor.execute("""
                SELECT dh.*, c.name as child_name, m.name as medicine_name
                FROM dose_history dh
                JOIN children c ON dh.child_id = c.id
                JOIN medicines m ON dh.medicine_id = m.id
                ORDER BY dh.timestamp DESC
                LIMIT ?
            """, (limit,))

        rows = cursor.fetchall()
        self.close()

        return [self._row_to_dose_history(row) for row in rows]

    def _row_to_dose_history(self, row) -> DoseHistory:
        """Convert database row to DoseHistory object"""
        return DoseHistory(
            id=row['id'],
            child_id=row['child_id'],
            medicine_id=row['medicine_id'],
            age_at_calc=row['age_at_calc'],
            weight_at_calc=row['weight_at_calc'],
            calculated_dose=row['calculated_dose'],
            max_daily_dose=row['max_daily_dose'],
            unit=row['unit'],
            notes=row['notes'],
            timestamp=datetime.fromisoformat(row['timestamp']) if row['timestamp'] else None,
            child_name=row['child_name'],
            medicine_name=row['medicine_name']
        )

    # === SETTINGS OPERATIONS ===

    def get_setting(self, key: str, default: str = "") -> str:
        """Get setting value"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT value FROM settings WHERE key = ?", (key,))
        row = cursor.fetchone()
        self.close()

        return row['value'] if row else default

    def set_setting(self, key: str, value: str):
        """Set setting value (upsert)"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO settings (key, value) VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET value = excluded.value
        """, (key, value))
        conn.commit()
        self.close()

    def delete_dose_history(self, history_id: int):
        """Delete dose history entry"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM dose_history WHERE id = ?", (history_id,))
        conn.commit()
        self.close()


# Singleton instance
db = DatabaseManager()
