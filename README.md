# Hospital Management System

A desktop Hospital Management System built in Python with Tkinter.
University project, completed January 2026.

Admins can manage doctors and patients, assign doctors to patients,
view and reassign assignments, discharge patients, and update admin details.
Patients can also book an appointment through a separate booking form.
All data is stored locally in CSV files.

## Features
- Admin login, with a main menu
- Doctor management: add, update, delete and view doctors
- Patient management: add, view and discharge patients
- Assign a doctor to a patient, view assigned list
- View the patients of a doctor
- Reassign a patient to another doctor
- Admin details: update username, password and address
- Patient appointment booking form (`BookAppointmentPaitent.py`)
- Flowcharts for the admin and doctor/patient flows in `flowcharts/`
- Test cases in the project report `Hospital.docx` — TC1 to TC7, all passed

## Project structure
```
hospital-management-system/
├── README.md
├── requirements.txt
├── .gitignore
├── Hospital.docx
├── flowcharts/
│   ├── FlowchartAdmin.drawio.pdf
│   └── flowchartdoctorpatient.drawio.pdf
└── hospitalWithTkinter/
    ├── Main.py
    ├── Admin.py
    ├── Doctor.py
    ├── Patient.py
    ├── BookAppointmentPaitent.py
    ├── doctors.csv
    ├── patients.csv
    ├── assignments.csv
    └── registered_patients.csv
```

## How to run
```bash
pip install -r requirements.txt
cd hospitalWithTkinter
python Main.py
```

On Linux, Tkinter is not always included with Python — install it first, for example:
```bash
sudo apt install python3-tk
```

Demo admin login in `Main.py`: username `admin`, password `123`.

## Tech
Python, Tkinter, pandas, CSV files
