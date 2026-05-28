CLINIC MANAGEMENT SYSTEM - README
==========================================================
1. PROJECT OVERVIEW
----------------------------------------------------------
The Clinic Management System is a 2 layered Python application that manages medical staffs (Doctors, Nurses) and patients (Regulars & VIPs). 
It employs Object Oriented Programming (OOP) concepts such as inheritance and polymorphism, with respect to special behaviours such as VIP priority levels and medical reporting according to roles.
----------------------------------------------------------
2. HOW TO RUN THE PROGRAM
----------------------------------------------------------
Prerequisites:
You have Python 3.x installed.
Tkinter library (which is included with most Python installations).

Execution:
2. Make sure that all the files (main.py, clinic_sys.py, medical_staff.py, patientt.py) are in the same folder.
3. Run the program.
3. Go to the project folder.
5. Use the following command:
   python main.py
----------------------------------------------------------
3. FILE DESCRIPTIONS
----------------------------------------------------------
main.py: This is the entry point of the application. It has two layers: the Terminal Menu (Layer 1) for data entry and the Tkinter-based Daily Report Dashboard (Layer 2).
clinic_sys.py: is the 'ClinicManager' container class. 
It keeps track of the list of objects, stores the logic to search and remove objects and implements the 'pickle' to store the data permanently.
- medical_staff.py is a file that defines the hierarchy of the medical staff. 
    The 'MedicalStaff' class is inherited by these classes: 'Nurse' (who tracks attendance) and 'Doctor' (who manages shift budgets).
- patientt.py: Describes the hierarchy of patients. 
    The class 'VIPPatient' extends 'Patient' and redefines the priority calculation for VIP patients.
clinic_data.pkl: Auto-generated binary file that contains your data between sessions.
----------------------------------------------------------
4. SYSTEM FEATURES
----------------------------------------------------------
- Input Validation: Implements try/except blocks to avoid crashes if invalid numeric input or empty string is entered.
Automatic Record Persistence: Data is automatically updated, deleted, and added after each operation.
- Live Reporting: Staffing counts, top performing nurses and budget statuses are recalculated from the Dashboard the next time it is updated.
----------------------------------------------------------
5. KNOWN LIMITATIONS
----------------------------------------------------------
Not designed to support simultaneous multi-user access to the database (local .pkl file).
-Uniqueness of Names: The system needs to have unique names for all staff and patients to avoid any name confusion in searching and removal.
- Sequential Search: When the number of records increases to thousands, the search speed may be reduced as currently the filter is applied to the linear list.
==========================================================