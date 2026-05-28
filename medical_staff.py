"""
File: medical_staff.py
Purpose: Defines the MedicalStaff base class and its subclasses (Nurse, Doctor).
         This file handles the logic for staff duty status, patient attendance 
         tracking, and shift budget management.
Group Members: [Oshin Shrestha - s8249296], [Deeya Adhikari - s8241688]
Date: May 16, 2026
"""

# ==========================================
# BASE CLASS: MedicalStaff
# ==========================================
class MedicalStaff:
    
    #Base class representing any healthcare professional in the clinic.
    #Stores shared attributes like ID, name, and working hours.

    def __init__(self, staff_id, name, hours_worked):
        self.staff_id = staff_id
        self.name = name
        self.hours_worked = hours_worked
        self.on_duty = True

    def toggle_duty(self):
        """
        Meaningful action: Updates the availability of the staff member.
        Used to filter 'Active' staff in the Daily Report.
        """
        self.on_duty = not self.on_duty
        return f"{self.name} is now {'On Duty' if self.on_duty else 'Off Duty'}"
    
    def __str__(self):
        """Returns a standardized string format for terminal display and search."""
        return f"[{self.staff_id}] {self.name} - Hours Today: {self.hours_worked}"

# ==========================================
# SUBCLASS: Nurse
# ==========================================
class Nurse(MedicalStaff):
    """
    Extends MedicalStaff to include performance metrics for nurses.
    Used to determine the 'Top Nurse' in the Daily Report Dashboard.
    """
    def __init__(self, staff_id, name, hours_worked):
        # Decision: Use super() to initialize common staff attributes
        super().__init__(staff_id, name, hours_worked)
        self.patients_attended = 0 # Counter for Daily Report requirements

    def record_attendance(self):
        """
        Meaningful Action: Increments the patient count for the specific nurse.
        This provides live data for the 'Total Patients Attended' metric.
        """
        self.patients_attended += 1

    def __str__(self):
        """Extends base string to include performance data."""
        return super().__str__() + f" | Patients Attended: {self.patients_attended}"

# ==========================================
# SUBCLASS: Doctor
# ==========================================
class Doctor(MedicalStaff):
    """
    Extends MedicalStaff to include financial management for doctors.
    Used to track shift expenses against a fixed operational budget.
    """
    def __init__(self, staff_id, name, hours_worked, budget):
        super().__init__(staff_id, name, hours_worked)
        # Decision: Cast budget to float to ensure numeric comparison works with JSON/User input
        self.budget = float(budget)
        self.expenses = 0.0

    def add_expense(self, amount):
        """
        Meaningful Action: Updates the current spending for the doctor's shift.
        """
        self.expenses += float(amount)

    def is_within_budget(self):
        """
        Returns Boolean check: Used by the Daily Report to trigger the 
        'OVER BUDGET' status message.
        """
        return self.expenses <= self.budget

    def __str__(self):
        """Extends base string to include budget status for the staff list view."""
        status = "Within Budget" if self.is_within_budget() else "OVER BUDGET"
        return super().__str__() + f" | Budget: ${self.budget} | Status: {status}"