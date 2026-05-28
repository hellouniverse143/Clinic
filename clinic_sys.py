"""
File: clinic_sys.py
Purpose: Defines the ClinicManager container class. This class manages the 
         collections of staff and patients, handles data persistence via Pickle, 
         and generates the daily system report.
Group Members: [Oshin Shrestha - s8249296], [Deeya Adhikari - s8241688]
Date: May 17, 2026
"""

import pickle
import os
from patientt import Patient, VIPPatient
from medical_staff import Doctor, Nurse

class ClinicManager:
    def __init__(self):
        # Decision: Use two separate lists to organize data types 
        # while keeping them within a single manager container.
        self.patients = []
        self.staff = []
        self.data_file = "clinic_data.pkl"
        self.load_data()

    def add_patient(self, p):
        """Adds a patient after validating that the name isn't a duplicate."""
        # Validation: Prevents logic errors in search/removal by ensuring unique names
        if any(existing.name.lower() == p.name.lower() for existing in self.patients):
            raise ValueError(f"Patient '{p.name}' already exists.")
        self.patients.append(p)
        self.save_data()

    def add_staff(self, s):
        """Adds a staff member after validating that the name isn't a duplicate."""
        if any(existing.name.lower() == s.name.lower() for existing in self.staff):
            raise ValueError(f"Staff '{s.name}' already exists.")
        self.staff.append(s)
        self.save_data()

    def search_person(self, name):
        """
        Meaningful Action: Searches across both staff and patient collections.
        Decision: Use list concatenation to return all matches in one result list.
        """
        return [p for p in self.patients if p.name.lower() == name.lower()] + \
               [s for s in self.staff if s.name.lower() == name.lower()]

    def record_doctor_expense(self, doctor_name, amount):
        """Finds a doctor and adds an expense to their account."""
        # Logic: Iterates through staff to find the correct Doctor object to update
        for s in self.staff:
            if isinstance(s, Doctor) and s.name.lower() == doctor_name.lower():
                s.add_expense(amount) 
                self.save_data() # Ensure the expense is permanently saved
                return True
        return False
    
    def generate_daily_report(self):
        """
        Requirement: Produce a freshly computed summary report.
        Decision: Re-calculate all stats every time the method is called 
        to ensure the Dashboard displays live data.
        """
        docs = [s for s in self.staff if isinstance(s, Doctor)]
        nurses = [s for s in self.staff if isinstance(s, Nurse)]
        
        # Nurse Performance Logic
        total_attended = sum(n.patients_attended for n in nurses)
        top_nurse_obj = max(nurses, key=lambda n: n.patients_attended, default=None)
        
        # Financial Health Logic: Compare aggregate budget vs aggregate expenses
        total_budget = sum(d.budget for d in docs)
        total_expenses = sum(d.expenses for d in docs)
        
        # Status assignment for GUI visual cues
        if not docs:
            status = "No Doctors"
        elif total_expenses > total_budget:
            status = "EXCEEDED"
        else:
            status = "Within Limits"

        return {
            "doc_count": len(docs),
            "nurse_count": len(nurses),
            "total_attended": total_attended,
            "top_nurse": top_nurse_obj.name if (top_nurse_obj and total_attended > 0) else "None",
            "budget_status": status,
            "total_patients": len(self.patients),
            "vip_count": len([p for p in self.patients if isinstance(p, VIPPatient)])
        }

    def remove_person(self, name, reason):
        """
        Requirement: Remove person with a mandatory reason.
        Decision: Manually search and remove from the specific list to maintain data integrity.
        """
        person_to_remove = None
        # Check patients list first
        for p in self.patients:
            if p.name.lower() == name.lower():
                person_to_remove = p
                self.patients.remove(p)
                break
        
        # If not found in patients, check staff
        if not person_to_remove:
            for s in self.staff:
                if s.name.lower() == name.lower():
                    person_to_remove = s
                    self.staff.remove(s)
                    break
        
        if person_to_remove:
            # Clinical Requirement: Log the reason for the discharge/removal
            print(f"\n[LOG] {person_to_remove.name} removed. Reason: {reason}")
            self.save_data()
            return True
        return False
    
    def save_data(self):
        """Decision: Use Pickle for persistence to store full Python objects directly."""
        with open(self.data_file, "wb") as f:
            pickle.dump((self.patients, self.staff), f)

    def load_data(self):
        """Loads data from file if it exists; otherwise starts with empty containers."""
        if os.path.exists(self.data_file):
            with open(self.data_file, "rb") as f:
                self.patients, self.staff = pickle.load(f)