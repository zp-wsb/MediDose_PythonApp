#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script for MediDose calculator (without GUI)
"""
from datetime import date
from medidose.database.db_manager import db
from medidose.calculator.dose_engine import calculator
from medidose.database.models import Child

def test_calculator():
    """Test dose calculator with sample data"""

    print("=" * 70)
    print("🏥 MediDose - Test Kalkulatora Dawek")
    print("=" * 70)
    print()

    # Sample child profiles
    test_children = [
        Child(
            name="Kacper",
            birth_date=date(2020, 3, 15),  # ~4-5 lat
            weight=15.0,
            gender="male"
        ),
        Child(
            name="Zosia",
            birth_date=date(2023, 8, 20),  # ~1-2 lata
            weight=10.5,
            gender="female"
        ),
        Child(
            name="Janek",
            birth_date=date(2015, 11, 10),  # ~9-10 lat
            weight=32.0,
            gender="male"
        ),
    ]

    # Test medicines
    test_medicines = [
        "Paracetamol (tabletki)",
        "Ibuprofen",
        "Amoksycylina",
        "Cetirizyna",
    ]

    for child in test_children:
        age = calculator.calculate_age(child.birth_date)
        print(f"\n👤 PROFIL: {child.name}")
        print(f"   Wiek: {age} lat | Waga: {child.weight} kg | Płeć: {child.gender}")
        print("   " + "-" * 60)

        for medicine_name in test_medicines:
            medicine = db.get_medicine_by_name(medicine_name)

            if not medicine:
                print(f"   ❌ Nie znaleziono leku: {medicine_name}")
                continue

            result = calculator.calculate_dose(medicine, child)

            print(f"\n   {medicine.icon} {medicine_name}")
            print(f"      Dawka jednorazowa: {result.dose} {result.unit}")
            print(f"      Maksymalna dawka dobowa: {result.max_daily_dose} {result.unit}")
            print(f"      Częstotliwość: {result.frequency}")

            if result.warnings:
                print(f"      ⚠️  OSTRZEŻENIA:")
                for warning in result.warnings:
                    print(f"          {warning}")

        print("\n" + "=" * 70)

    print("\n✅ Test zakończony!")
    print(f"📊 Lokalizacja bazy danych: {db.db_path}")
    print(f"📦 Liczba leków w bazie: {len(db.get_all_medicines())}")
    print()


if __name__ == "__main__":
    test_calculator()
