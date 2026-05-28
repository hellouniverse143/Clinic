"""
File: main.py
Purpose: Main entry point for the Clinic Management System. 
         Implements a two-layer interface: a Terminal-based menu for data 
         management and a Tkinter-based GUI for the Daily Report Dashboard.
Group Members: [Oshin Shrestha - s8249296], [Deeya Adhikari - s8241688]
Date: May 18, 2026
"""

import tkinter as tk
from clinic_sys import ClinicManager
from patientt import Patient, VIPPatient
from medical_staff import Doctor, Nurse

# Initialize the container class that holds all system data
manager = ClinicManager()

# ==========================================
# LAYER 2: GUI DASHBOARD (Tkinter)
# ==========================================
class DailyReportDashboard:
    """
    Handles the visual representation of the clinic's daily statistics.
    Designed with a medical/healthcare color theme (Blues and Greens).
    """
    def __init__(self, root):
        self.root = root
        self.root.title("Clinic Daily Report")
        self.root.geometry("500x600")
        self.root.configure(bg="#F0F8FF") # Alice Blue theme for medical feel

        # Header Area: Styled with a dark slate background for high contrast
        header = tk.Frame(self.root, bg="#2F4F4F", pady=15)
        header.pack(fill="x")
        tk.Label(header, text="Daily Report Dashboard", font=("Helvetica", 18, "bold"), fg="white", bg="#2F4F4F").pack()
        tk.Label(header, text="CarePulse Healthcare System", font=("Helvetica", 10, "italic"), fg="#E0FFFF", bg="#2F4F4F").pack()

        # Stats Area: Uses a grid layout inside a white 'card' frame for clarity
        self.stats_frame = tk.Frame(self.root, bg="white", padx=20, pady=20, relief="ridge", borderwidth=2)
        self.stats_frame.pack(pady=20, padx=20, fill="both")
        
        self.labels = {}
        self.create_widgets()
        self.refresh_data()

    def create_widgets(self):
        """Creates labels for each metric in a structured grid."""
        metrics = ["Doctors", "Nurses", "Patients Attended", "Top Nurse", "Budget Status", "Total Patients", "VIP Patients"]
        for i, text in enumerate(metrics):
            # Column 0: Descriptive bold keys
            tk.Label(self.stats_frame, text=f"{text}:", bg="white", font=("Arial", 11, "bold")).grid(row=i, column=0, sticky="w", pady=5)
            # Column 1: Dynamic values that update via refresh_data
            lbl = tk.Label(self.stats_frame, text="--", bg="white", font=("Arial", 11), fg="#008080")
            lbl.grid(row=i, column=1, sticky="w", pady=5, padx=10)
            self.labels[text] = lbl

        # Action Buttons: Refresh updates data, Exit closes the GUI window
        tk.Button(self.root, text="🔄 Refresh Data", command=self.refresh_data, bg="#008080", fg="white", font=("Arial", 10, "bold"), width=20, height=2).pack(pady=10)
        
        tk.Button(
            self.root, 
            text="🚪 Exit Dashboard", 
            command=self.root.destroy, 
            bg="#B22222", 
            fg="white", 
            font=("Arial", 10, "bold"), 
            width=20
        ).pack(pady=10)

    def refresh_data(self):
        """
        Decision: Calls the generate_daily_report() method in ClinicManager 
        to ensure the display reflects the most recent system changes.
        """
        r = manager.generate_daily_report()
        self.labels["Doctors"].config(text=r["doc_count"])
        self.labels["Nurses"].config(text=r["nurse_count"])
        self.labels["Patients Attended"].config(text=r["total_attended"])
        self.labels["Top Nurse"].config(text=r["top_nurse"])
        
        # UI Logic: Change text color based on budget health
        status_color = "green" if r["budget_status"] == "Within Limits" else "red"
        self.labels["Budget Status"].config(text=r["budget_status"], fg=status_color)
        
        self.labels["Total Patients"].config(text=r["total_patients"])
        self.labels["VIP Patients"].config(text=r["vip_count"])


# ==========================================
# LAYER 1: TERMINAL MENU
# ==========================================
def terminal_menu():
    """
    The main control loop for the system. Handles data entry and persistence triggers.
    Includes robust validation to prevent program crashes on invalid input.
    """
    while True:
        print("\n" + "="*30 + "\n CAREPULSE CLINIC MENU \n" + "="*30)
        print("1. Add Nurse/Doctor\n2. Add Patient (Regular/VIP)\n3. View All Records\n4. Search Person\n5. Record Nurse Attendance\n6. Remove staff or patient\n7. Record Doctor Expenses \n8. Launch Dashboard\n9. Exit")
        choice = input("Select an option: ")

        try:
            if choice == "1":
                name = input("Name: ").strip()
                if not name: raise ValueError("Name cannot be empty.")
                sid = input("Staff ID: ")
                hours = float(input("Hours Worked Today: "))
                
                if input("Is Doctor? (y/n): ").lower() == 'y':
                    bud = float(input("Shift Budget: "))
                    manager.add_staff(Doctor(sid, name, hours, bud))
                else:
                    manager.add_staff(Nurse(sid, name, hours))
                print("Staff member saved.")

            elif choice == "2":
                name = input("Patient Name: ").strip()
                if not name: raise ValueError("Name cannot be empty.")
                bed = input("Bed Number: ")
                illness = input("Illness: ")
                visits = int(input("Total Visits: "))
                
                if input("VIP Patient? (y/n): ").lower() == 'y':
                    tier = input("Tier (Gold/Silver): ")
                    manager.add_patient(VIPPatient(name, "Confidential", visits, bed, illness, tier))
                else:
                    manager.add_patient(Patient(name, "Confidential", visits, bed, illness))
                print("Patient record saved.")

            elif choice == "3":
                # Decision: Iterate through collections and use the __str__ method of each object
                print("\n" + "="*40)
                print("         CURRENT CLINIC RECORDS")
                print("="*40)
                
                print("\n--- STAFF MEMBERS ---")
                if not manager.staff:
                    print("No staff records found.")
                for s in manager.staff:
                    # Calling str(s) explicitly forces Python to use your __str__ method
                    print(str(s))

                print("\n--- PATIENT RECORDS ---")
                if not manager.patients:
                    print("No patient records found.")
                for p in manager.patients:
                    # This ensures it prints "Bed 10: Name..." instead of the memory address
                    print(str(p))
                print("="*40)

            elif choice == "4":
                name = input("Search Name: ")
                matches = manager.search_person(name)
                if not matches: print("No records found.")
                for m in matches: print(f"Found: {m}")

            elif choice == "5":
                name = input("Enter Nurse Name: ")
                # Logic: Filter for Nurse type specifically before recording attendance
                found = [s for s in manager.staff if isinstance(s, Nurse) and s.name.lower() == name.lower()]
                if found:
                    found[0].record_attendance()
                    manager.save_data()
                    print(f"Attendance recorded for {found[0].name}.")
                else:
                    print("Nurse not found.")
                
            elif choice == "6":
                name = input("Enter name of Patient or Staff to remove: ").strip()
                reason = input(f"Enter reason for removing {name}: ").strip()
                
                if not reason:
                    print("[ERROR] A reason is required for removal.")
                else:
                    # Decision: Call the removal logic in the manager which logs the reason
                    success = manager.remove_person(name, reason)
                    if success:
                        print(f"Successfully removed {name} from the system.")
                    else:
                        print(f"Could not find '{name}' in the records.")
            
            elif choice == "7":
                name = input("Enter Doctor's Name: ")
                try:
                    amt = float(input("Enter expense amount: "))
                    # Decision: Logic here finds the object and updates its internal expense attribute
                    if manager.record_doctor_expense(name, amt):
                        print(f"Recorded ${amt} expense for Dr. {name}.")
                    else:
                        print("Doctor not found.")
                except ValueError:
                    print("Error: Please enter a numeric value.")

            elif choice == "8":
                # Launching GUI: Opens Tkinter while keeping Terminal menu active in the background
                root = tk.Tk()
                app = DailyReportDashboard(root)
                root.mainloop()

            elif choice == "9":
                print("Exiting system...")
                break
                
        # Error Handling: Catches type errors (like strings in float fields) and name errors
        except ValueError as e:
            print(f"\n[ERROR] Invalid input: {e}")
        except Exception as e:
            print(f"\n[CRITICAL ERROR] Something went wrong: {e}")

if __name__ == "__main__":
    terminal_menu()