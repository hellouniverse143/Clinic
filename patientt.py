"""
File: patientt.py
Purpose: Defines the Patient and VIPPatient class hierarchy.
Group Members: [Oshin Shrestha - s8249296], [Deeya Adhikari - s8241688]
Date: May 16, 2026
"""

from datetime import datetime

class Patient:
    def __init__(self, name, contact, visits, bed_num, illness,tier):
        self.name = name
        self.contact = contact
        self.visits = visits
        self.bed_num = bed_num
        self.illness = illness
        self.tier = tier
        # Automatically capturing date to track daily clinic records
        self.date = datetime.now().strftime("%d/%m/%Y")

    def get_priority(self):
        # Decisions: Standard priority for regular medical cases
        return "Standard"

    
    def __str__(self):
        # Decision: Use f-strings for clean string formatting in the GUI
        return f"Patient: {self.name} | Contact: {self.contact} | Bed : {self.bed_num} | Illness : {self.illness} | Total visits : {self.visits}"


class VIPPatient(Patient):
    def __init__(self, name, contact, tier, visits, bed_num, illness):
        # Inheritance: Reusing parent constructor to maintain DRY principle
        super().__init__(name, contact, visits, bed_num, illness)
        self.tier = tier 

    def get_priority(self):
        # Override: Fulfilling requirement to extend behavior for high-tier care
        return f"HIGH PRIORITY ({self.tier})"

    def get_details(self):
        return f" | Tier: {self.tier} [VIP] | bed : {self.bed_num} | Illness : {self.illness}"