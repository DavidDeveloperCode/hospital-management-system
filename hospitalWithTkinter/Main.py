import tkinter as tk
from tkinter import ttk, messagebox
from Admin import Admin
from Doctor import Doctor
from Patient import Patient
import pandas as pd 
import os

# ---------------- DATA ----------------
admin = Admin("admin", "123", "B1 1AB")

# ---
doctors_file = "doctors.csv"
if not os.path.exists(doctors_file):
    pd.DataFrame(columns=["first_name", "surname", "speciality"]).to_csv(doctors_file, index=False)

doctors = []
df_doctors = pd.read_csv(doctors_file)
for _, row in df_doctors.iterrows():
    d = Doctor(row["first_name"], row["surname"], row["speciality"])
    doctors.append(d)


# ---------------- PATIENTS ----------------
patients_file = "patients.csv"
if not os.path.exists(patients_file):
    pd.DataFrame(columns=["first_name", "surname", "age", "mobile", "postcode", "symptoms"]).to_csv(patients_file, index=False)

patients = []
df_patients = pd.read_csv(patients_file)
for _, row in df_patients.iterrows():
    p = Patient(row["first_name"], row["surname"], row["age"], row["mobile"], row["postcode"], row["symptoms"])
    patients.append(p)

discharged_patients = []
#Assigned_list=[]
# =====================================================
# APP
# =====================================================
class myApplication(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hospital Management System")
        self.geometry("1400x1000")

        container = tk.Frame(self)
        container.place(relwidth=1, relheight=1)

        self.frames = {}
        for Page in (LoginPage, MenuPage, DoctorPage, PatientPage,AssignPage,ViewAssignPage,DoctorPatientsPage,ReassignPatientPage,MoreOptionsPage,AdminPage):
            page = Page(container, self)
            self.frames[Page] = page
            page.place(relwidth=1, relheight=1)

        self.show(LoginPage)

    def show(self, page):
        self.frames[page].tkraise()

# =====================================================
# LOGIN PAGE
# =====================================================
class LoginPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        tk.Label(self, text="Admin Login", font=("Arial", 18)).pack(pady=20)

        tk.Label(self, text="Username").pack()
        self.username = tk.Entry(self)
        self.username.pack()

        tk.Label(self, text="Password").pack()
        self.password = tk.Entry(self, show="*")
        self.password.pack()

        tk.Button(self, text="Login", width=20,command=lambda: self.login(app)).pack(pady=15)

    def login(self, app):
        if admin.check_login(self.username.get(), self.password.get()):
            app.show(MenuPage)
        else:
            messagebox.showerror("Error", "Wrong username or password")

# =====================================================
# MENU PAGE
# =====================================================
class MenuPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        tk.Label(self, text="Main Menu", font=("Arial", 18)).pack(pady=20)

        tk.Button(self, text="Doctor Management", width=30,command=lambda: app.show(DoctorPage)).pack(pady=5)
        tk.Button(self, text="Patients Management", width=30,command=lambda: app.show(PatientPage)).pack(pady=5)
        tk.Button(self, text="Assign doctor to a patient", width=30,command=lambda: app.show(AssignPage)).pack(pady=5)
        tk.Button(self,text="View Assigned List",width=30,command=lambda: app.show(ViewAssignPage)).pack(pady=5)
        tk.Button(self,text="View Patients of a Doctor",width=30,command=lambda: app.show(DoctorPatientsPage)).pack(pady=5)
        tk.Button(self,text="Reassign Patient to Another Doctor",width=30,command=lambda: app.show(ReassignPatientPage)).pack(pady=5)
        tk.Button(self,text="More Options",width=30,command=lambda: app.show(MoreOptionsPage)).pack(pady=5)
        tk.Button(self, text="Admin Info", width=30, command=lambda: app.show(AdminPage)).pack(pady=5)






        

        tk.Button(self, text="Quit", width=30,command=app.quit).pack(pady=20)

# =====================================================
# DOCTOR PAGE
# =====================================================
class DoctorPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        tk.Label(self, text="Doctor Mmmanagement", font=("Arial", 18)).pack(pady=10)

        # -------- Table --------
        cols = ("ID", "Name", "Speciality")
        self.table = ttk.Treeview(self, columns=cols, show="headings")
        for c in cols:
            self.table.heading(c, text=c)
        self.table.pack(pady=10)

        self.refresh()

        # -------- Buttons --------
        btns = tk.Frame(self)
        btns.pack(pady=10)

        tk.Button(btns, text="Add Doctor",command=self.show_add_form).grid(row=0, column=0, padx=5)
        tk.Button(btns, text="Update Doctor",command=self.show_update_form).grid(row=0, column=1, padx=5)

        tk.Button(btns, text="Delete Selected",command=self.delete_doctor).grid(row=0, column=2, padx=5)

        tk.Button(self, text="Back",command=lambda: app.show(MenuPage)).pack(pady=10)

        # -------- Add Form --------
        self.add_form = tk.Frame(self)
        self.add_form.pack_forget()

        tk.Label(self.add_form, text="Name").grid(row=0, column=0)
        self.name = tk.Entry(self.add_form)
        self.name.grid(row=0, column=1)

        tk.Label(self.add_form, text="Surname").grid(row=1, column=0)
        self.surname = tk.Entry(self.add_form)
        self.surname.grid(row=1, column=1)

        tk.Label(self.add_form, text="Speciality").grid(row=2, column=0)
        self.spec = tk.Entry(self.add_form)
        self.spec.grid(row=2, column=1)

        tk.Button(self.add_form, text="Save",
                  command=self.add_doctor).grid(row=3, column=0, columnspan=2, pady=10)
         # -------- update Form -------
        self.update_form = tk.Frame(self)
        self.update_form.pack_forget()

        tk.Label(self.update_form, text="Doctor ID").grid(row=0, column=0, padx=5, pady=5)
        self.ID_doctor = tk.Entry(self.update_form)
        self.ID_doctor.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.update_form, text="Field to update (first_name, last_name, speciality)").grid(row=1, column=0, padx=5, pady=5)
        self.field = tk.Entry(self.update_form)
        self.field.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(self.update_form, text="New value").grid(row=2, column=0, padx=5, pady=5)
        self.new_value = tk.Entry(self.update_form)
        self.new_value.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(self.update_form, text="OK", command=self.update_doctor).grid(row=3, column=0, columnspan=2, pady=10)

         # ---------------

    def refresh(self):
        for r in self.table.get_children():
            self.table.delete(r)
        for i, d in enumerate(doctors):
            self.table.insert("", "end", values=(i+1, d.full_name(), d.get_speciality()))

    def show_add_form(self):
        self.add_form.pack(pady=10)
    def show_update_form(self):
        self.update_form.pack(pady=10)

    def add_doctor(self):
        if admin.add_doctor(doctors, self.name.get(), self.surname.get(), self.spec.get()):
            self.refresh()
            self.add_form.pack_forget()
        else:
            messagebox.showerror("Error", "Doctor already exists")


    def update_doctor(self):
        if not self.ID_doctor.get() or not self.field.get() or not self.new_value.get():
            messagebox.showwarning("Warning", "Please fill all fields")
            return
        try:
            index = int(self.ID_doctor.get())  - 1
        except ValueError:
            messagebox.showerror("Error", "Doctor ID must be number")
            return
        if index < 0 or index >= len(doctors):
            messagebox.showerror("Error", "Doctor ID is out of range")
            return
        success = admin.update_doctor(doctors,index,self.field.get().lower(),self.new_value.get())
        if success:
            self.refresh()
            self.update_form.pack_forget()
            messagebox.showinfo("Success", "doctor updated successfully")
        else:
            messagebox.showerror("Error", "Update failed")





    def delete_doctor(self):
        sel = self.table.focus()
        if not sel:
            return
        index = self.table.index(sel)
        admin.delete_doctor(doctors, index)
        self.refresh()

# =====================================================
# PATIENT PAGE
# =====================================================
class PatientPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)


        tk.Label(self, text="Patients", font=("Arial", 18)).pack(pady=10)

        cols = ("ID", "Name", "Age", "Mobile", "Postcode", "Symptoms")
        self.table = ttk.Treeview(self, columns=cols, show="headings")
        for c in cols:
            self.table.heading(c, text=c)
        self.table.pack(pady=10)
        self.refresh()

        # -------- Buttons --------
        butt = tk.Frame(self,bg="red")
        butt.pack(pady=10)
    

        tk.Button(butt, text="Discharge patients", width=30,command=self.dischargePatient ).pack(pady=5)
        tk.Button(butt, text="View discharge patients", width=30,command=self.viewDischarge).pack(pady=5)
        tk.Button(butt, text="Register Patient", width=30, command=self.register_patient).pack(pady=5)

        
        # -------- Add Form ------------------------------------------------
        self.discharge_form = tk.Frame(self,bg="blue")
        self.discharge_form.pack_forget()

        tk.Label(self.discharge_form, text="Please Enter the ID of Patient you want to be discharge then press OK ", font=("Arial", 14)).grid(row=0, column=0)
        self.ID = tk.Entry(self.discharge_form)
        self.ID.grid(row=0, column=1)
        button_ok=tk.Button(self.discharge_form, text="OK" , font=("Arial", 10) , command=self.buttonOk)
        button_ok.grid(row=0,column=2, padx=5)
        tk.Button(self, text="Back",command=lambda: app.show(MenuPage)).pack(pady=10)
        self.view_discharge=tk.Frame(self)
        self.view_discharge.pack_forget()
        #--------------------------------------------------------------------
        self.view_discharge_form = tk.Frame(self)
        self.view_discharge_form.pack_forget()
        cols = ("ID", "Name", "Age", "Mobile", "Postcode", "Symptoms")

        self.discharge_table = ttk.Treeview(self.view_discharge,columns=cols,show="headings")
        for c in cols:
            self.discharge_table.heading(c, text=c)
        self.discharge_table.pack(pady=10)
        tk.Button(self.view_discharge,text="Close Discharge Form",command=self.hide_discharge_view).pack(pady=10)



    def refresh(self):
        for r in self.table.get_children():
            self.table.delete(r)
        for i, p in enumerate(patients):
            self.table.insert("", "end", values=(i+1,p.full_name(),p.get_age(),p.get_mobile(),p.get_postcode(),p.get_symptoms()))

    def refresh_discharge_table(self):
        for r in self.discharge_table.get_children():
            self.discharge_table.delete(r)
        for i,p in enumerate(discharged_patients):
            self.discharge_table.insert("", "end", values=(i+1,p.full_name(),p.get_age(),p.get_mobile(),p.get_postcode(),p.get_symptoms()))

    def hide_discharge_view(self):
        self.view_discharge.pack_forget()


    def dischargePatient(self):
        self.discharge_form.pack(pady=10)

    def buttonOk(self):
        if not self.ID.get():
            messagebox.showwarning("Warning", "Please enter a patient ID")
            return
        try:
            index = int(self.ID.get()) - 1
        except ValueError:
            messagebox.showerror("Error", "Wrong ID")
            return
        if index < 0 or index >= len(patients):
            messagebox.showerror("Error", "ID out of range")
            return
        admin.discharge_patient(patients, discharged_patients, index)
        self.refresh()
        self.discharge_form.pack_forget()

    def viewDischarge(self):
        self.discharge_form.pack_forget()   
        self.view_discharge.pack(pady=10)   
        self.refresh_discharge_table()

    



    def register_patient(self):
        self.register_form = tk.Frame(self)
        self.register_form.pack(pady=10)

        tk.Label(self.register_form, text="Enter Patient ID").grid(row=0, column=0, padx=5, pady=5)
        self.patient_id_entry = tk.Entry(self.register_form)
        self.patient_id_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.register_form, text="Select a Doctor").grid(row=1, column=0, padx=5, pady=5)
        doctor_cols = ("Doctor ID", "Name", "Speciality")
        self.doctor_table_register = ttk.Treeview(self.register_form, columns=doctor_cols, show="headings", height=5)
        for c in doctor_cols:
            self.doctor_table_register.heading(c, text=c)
        self.doctor_table_register.grid(row=2, column=0, columnspan=2, pady=5)
        self.refresh_doctor_table_register()

        tk.Label(self.register_form, text="Month").grid(row=3, column=0, padx=5, pady=5)
        self.month_entry = tk.Entry(self.register_form)
        self.month_entry.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(self.register_form, text="Day").grid(row=4, column=0, padx=5, pady=5)
        self.day_entry = tk.Entry(self.register_form)
        self.day_entry.grid(row=4, column=1, padx=5, pady=5)

        tk.Label(self.register_form, text="Hour").grid(row=5, column=0, padx=5, pady=5)
        self.hour_entry = tk.Entry(self.register_form)
        self.hour_entry.grid(row=5, column=1, padx=5, pady=5)

        tk.Button(self.register_form, text="Save", command=self.save_registered_patient).grid(row=6, column=0, columnspan=2, pady=10)

    def refresh_doctor_table_register(self):
        for r in self.doctor_table_register.get_children():
            self.doctor_table_register.delete(r)
        for i, d in enumerate(doctors):
            self.doctor_table_register.insert("", "end", values=(i+1, d.full_name(), d.get_speciality()))


    def save_registered_patient(self):
        try:
            patient_id = int(self.patient_id_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Patient ID must be a number")
            return
        if patient_id < 1 or patient_id > len(patients):
            messagebox.showerror("Error", "Patient ID out of range")
            return
        sel = self.doctor_table_register.focus()
        if not sel:
            messagebox.showerror("Error", "Please select a doctor")
            return
        doctor_index = self.doctor_table_register.index(sel)
        doctor_id = doctor_index + 1
        month = self.month_entry.get()
        day = self.day_entry.get()
        hour = self.hour_entry.get()
        if not month.isdigit() or not day.isdigit() or not hour.isdigit():
            messagebox.showerror("Error", "Month, Day, and Hour must be numbers")
            return
        month = int(month)
        day = int(day)
        hour = int(hour)
        symptoms = patients[patient_id-1].get_symptoms()

        filename = "registered_patients.csv"
        if os.path.exists(filename):
            try:
                df = pd.read_csv(filename)
            except pd.errors.EmptyDataError:
                
                df = pd.DataFrame(columns=["patient_id","doctor_id","month","day","hour","symptoms"])
        else:
            df = pd.DataFrame(columns=["patient_id","doctor_id","month","day","hour","symptoms"])

            new_row = {"patient_id": patient_id,"doctor_id": doctor_id,"month": month,"day": day,"hour": hour,"symptoms": symptoms}
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            df.to_csv(filename, index=False)

        messagebox.showinfo("Success", "Patient registered successfully")
        self.register_form.pack_forget()



        
# AssignPage
# =====================
class AssignPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        assignFrame = tk.Frame(self)
        assignFrame.pack(pady=10)
        tk.Label(assignFrame, text="Assign Page", font=("Arial", 22)).pack(pady=10)

        tk.Label(self, text="List of Doctors", font=("Arial", 18)).pack(pady=10)
        doctor_cols = ("ID", "Name", "Speciality")
        self.doctor_table = ttk.Treeview(self, columns=doctor_cols, show="headings")
        for c in doctor_cols:
            self.doctor_table.heading(c, text=c)
        self.doctor_table.pack(pady=10)
        self.refresh_doctors()

        tk.Label(self, text="List of Patients", font=("Arial", 18)).pack(pady=10)
        patient_cols = ("ID", "Name", "Age", "Mobile", "Postcode", "Symptoms")
        self.patient_table = ttk.Treeview(self, columns=patient_cols, show="headings")
        for c in patient_cols:
            self.patient_table.heading(c, text=c)
        self.patient_table.pack(pady=10)
        self.refresh_patients()

        tk.Label(self, text="Enter ID of Doctor from the doctor list", font=("Arial", 10)).pack(pady=10)
        self.entry1 = tk.Entry(self)
        self.entry1.pack(pady=10)

        tk.Label(self, text="Enter ID of Patient from the patient list", font=("Arial", 10)).pack(pady=10)
        self.entry2 = tk.Entry(self)
        self.entry2.pack(pady=10)

        tk.Button(self, text="Assign", command=self.StarnAssign).pack(pady=10)

        tk.Button(self, text="Back", command=lambda: self.app.show(MenuPage)).pack(pady=10)

    def refresh_doctors(self):
        for r in self.doctor_table.get_children():
            self.doctor_table.delete(r)
        for i, d in enumerate(doctors):
            self.doctor_table.insert("", "end", values=(i+1, d.full_name(), d.get_speciality()))

    def refresh_patients(self):
        for r in self.patient_table.get_children():
            self.patient_table.delete(r)
        for i, p in enumerate(patients):
            self.patient_table.insert("", "end", values=(i+1, p.full_name(), p.get_age(), p.get_mobile(), p.get_postcode(), p.get_symptoms()))

    def StarnAssign(self):
        if not self.entry2.get() or not self.entry1.get():
            messagebox.showwarning("Warning", "Please fill all fields")
            return
        try:
            index1 = int(self.entry1.get())
        except ValueError:
            messagebox.showerror("Error", "ID must be number")
            return
        try:
            index2 = int(self.entry2.get())
        except ValueError:
            messagebox.showerror("Error", "ID must be number")
            return
        if index1 < 0 or index1 >= len(doctors):
            messagebox.showerror("Error", "Doctor ID is out of range")
            return
        if index2 < 0 or index2 >= len(patients):
            messagebox.showerror("Error", "patient ID is out of range")
            return
        success = admin.assign_doctor_to_patient(patients,doctors,int(self.entry2.get())-1,int(self.entry1.get())-1)
        if success:
            messagebox.showinfo("Success", "Assigned successfully")
        else:
            messagebox.showerror("Error", "Update failed")
#------------------------
#assign page
#-----------------------
        
class ViewAssignPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        tk.Label(self, text="Assigned Patients to Doctors", font=("Arial", 18)).pack(pady=10)
        cols = ("Patient ID", "Patient Name", "Doctor ID", "Doctor Name")
        self.table = ttk.Treeview(self, columns=cols, show="headings")
        for c in cols:
            self.table.heading(c, text=c)
        self.table.pack(pady=10)
        tk.Button(self, text="Refresh", command=self.refresh).pack(pady=5)
        tk.Button(self, text="Back", command=lambda: app.show(MenuPage)).pack(pady=10)
        self.refresh()

    def refresh(self):
        for r in self.table.get_children():
            self.table.delete(r)
        try:
            df = pd.read_csv("assignments.csv")
        except FileNotFoundError:
            return
        for _, row in df.iterrows():
            patient_id = int(row["patient_id"]) - 1
            doctor_id = int(row["doctor_id"]) - 1
            if patient_id < len(patients) and doctor_id < len(doctors):
                patient_name = patients[patient_id].full_name()
                doctor_name = doctors[doctor_id].full_name()
                self.table.insert("","end",values=(row["patient_id"],patient_name,row["doctor_id"],doctor_name))
#****************DoctorPatientsPage
class DoctorPatientsPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        tk.Label(self, text="View Patients Assigned to a Doctor", font=("Arial", 18)).pack(pady=10)
        tk.Label(self, text="Enter Doctor ID").pack(pady=5)
        self.entry = tk.Entry(self)
        self.entry.pack(pady=5)
        tk.Button(self, text="Show Patients", command=self.show_patients).pack(pady=10)
        cols = ("Patient ID", "Name", "Age", "Mobile", "Postcode", "Symptoms")
        self.table = ttk.Treeview(self, columns=cols, show="headings")
        for c in cols:
            self.table.heading(c, text=c)
        self.table.pack(pady=10)
        tk.Button(self, text="Back", command=lambda: app.show(MenuPage)).pack(pady=10)

    def show_patients(self):
        for r in self.table.get_children():
            self.table.delete(r)
        try:
            doctor_index = int(self.entry.get()) - 1
        except ValueError:
            messagebox.showerror("Error", "Doctor ID mut be a number")
            return
        if doctor_index < 0 or doctor_index >= len(doctors):
            messagebox.showerror("Error", "Doctor ID is out of range")
            return
        try:
            df = pd.read_csv("assignments.csv")
        except FileNotFoundError:
            messagebox.showinfo("Info","No patients have been assigned to this doctor")
            return
        assigned_patients = df[df["doctor_id"] == doctor_index + 1]

        if assigned_patients.empty:
            messagebox.showinfo("Info", "No patients have been assigned to this doctor")
            return
        for _, row in assigned_patients.iterrows():
            patient_index = int(row["patient_id"]) - 1
            if patient_index < len(patients):
                p = patients[patient_index]
                self.table.insert("","end",
                    values=(row["patient_id"], p.full_name(), p.get_age(), p.get_mobile(), p.get_postcode(), p.get_symptoms()))
                
#***************-ReassignPatientPage
                
class ReassignPatientPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        tk.Label(self, text="Reassign Patient to Another Doctor", font=("Arial", 18)).pack(pady=10)
        tk.Label(self, text="Current Assignments", font=("Arial", 14)).pack(pady=5)
        assign_cols = ("Patient ID", "Patient Name", "Doctor ID", "Doctor Name")
        self.assign_table = ttk.Treeview(self, columns=assign_cols, show="headings")
        for c in assign_cols:
            self.assign_table.heading(c, text=c)
        self.assign_table.pack(pady=10)
        tk.Label(self, text="List of Doctors", font=("Arial", 14)).pack(pady=5)
        doctor_cols = ("Doctor ID", "Doctor Name", "Speciality")
        self.doctor_table = ttk.Treeview(self, columns=doctor_cols, show="headings")
        for c in doctor_cols:
            self.doctor_table.heading(c, text=c)
        self.doctor_table.pack(pady=10)
        tk.Label(self, text="Enter Patient ID").pack(pady=5)
        self.patient_entry = tk.Entry(self)
        self.patient_entry.pack(pady=5)
        tk.Label(self, text="Enter New Doctor ID").pack(pady=5)
        self.doctor_entry = tk.Entry(self)
        self.doctor_entry.pack(pady=5)
        tk.Button(self, text="Reassign", command=self.reassign_patient).pack(pady=10)
        tk.Button(self, text="Refresh", command=self.refresh).pack(pady=5)
        tk.Button(self, text="Back", command=lambda: app.show(MenuPage)).pack(pady=10)
        self.refresh()


    def refresh(self):
        for r in self.assign_table.get_children():
            self.assign_table.delete(r)
        for r in self.doctor_table.get_children():
            self.doctor_table.delete(r)
        try:
            df = pd.read_csv("assignments.csv")
        except FileNotFoundError:
            df = pd.DataFrame(columns=["patient_id", "doctor_id"])
        for _, row in df.iterrows():
            patient_index = int(row["patient_id"]) - 1
            doctor_index = int(row["doctor_id"]) - 1
            if patient_index < len(patients) and doctor_index < len(doctors):
                p = patients[patient_index]
                d = doctors[doctor_index]
                self.assign_table.insert("","end",values=(row["patient_id"], p.full_name(), row["doctor_id"], d.full_name()))
        for i, d in enumerate(doctors):
            self.doctor_table.insert("","end",values=(i+1, d.full_name(), d.get_speciality()))


    def reassign_patient(self):
        try:
            patient_id = int(self.patient_entry.get())
            new_doctor_id = int(self.doctor_entry.get())
        except ValueError:
            messagebox.showerror("Error", "IDs mut be numbers")
            return
        patient_index = patient_id - 1
        new_doctor_index = new_doctor_id - 1
        if patient_index < 0 or patient_index >= len(patients):
            messagebox.showerror("Error", "Patient ID out of range")
            return
        if new_doctor_index < 0 or new_doctor_index >= len(doctors):
            messagebox.showerror("Error", "Doctor ID out of range")
            return
        try:
            df = pd.read_csv("assignments.csv")
        except FileNotFoundError:
            messagebox.showinfo("Info", "No assignments exist yet")
            return
        mask = df["patient_id"] == patient_id
        if mask.sum() == 0:
            messagebox.showinfo("Info", "This patient is not assigned to any doctor")
            return
        df.loc[mask, "doctor_id"] = new_doctor_id
        df.to_csv("assignments.csv", index=False)
        messagebox.showinfo("Success", "Patient reassigned successfully")
        self.refresh()
#-----------------
#MoreOptionsPage
#-------------------------

class MoreOptionsPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        
        
        self.doctor_list_table = ttk.Treeview(self, columns=("Doctor Name", "Speciality"), show="headings", height=8)
        self.doctor_list_table.heading("Doctor Name", text="Doctor Name")
        self.doctor_list_table.heading("Speciality", text="Speciality")

        self.total_doctors_label = tk.Label(self, text="")
#----------------------------------------------------------------------
        self.appointments_frame = tk.Frame(self)
        self.appointments_table = ttk.Treeview(
            self.appointments_frame,
            columns=("Doctor ID", "Name", "Speciality", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"),show="headings",height=10)
        cols = ["Doctor ID", "Name", "Speciality","Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
        for c in cols:
            self.appointments_table.heading(c, text=c)
            self.appointments_table.column(c, width=100, anchor="center") 
        vsb = ttk.Scrollbar(self.appointments_frame, orient="vertical", command=self.appointments_table.yview)
        self.appointments_table.configure(yscrollcommand=vsb.set)
        hsb = ttk.Scrollbar(self.appointments_frame, orient="horizontal", command=self.appointments_table.xview)
        self.appointments_table.configure(xscrollcommand=hsb.set)
        self.appointments_table.pack(side="top", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        hsb.pack(side="bottom", fill="x")

 #-----------------------------------------------------------------------------------       
        tk.Label(self, text="More Options", font=("Arial", 18)).pack(pady=20)
        tk.Button(self, text="Total Doctors", width=35, command=self.show_total_doctors).pack(pady=5)
        tk.Button(self, text="Total Patients per Doctor", width=35, command=self.show_patients_per_doctor).pack(pady=5)
        tk.Button(self, text="Total Appointments per Doctor per Month", width=35, command=self.show_appointments_per_month).pack(pady=5)
        tk.Button(self, text="Back", width=25, command=lambda: app.show(MenuPage)).pack(pady=20)
#------------------------
        self.patients_per_doctor_table = ttk.Treeview(self, columns=("Doctor Name", "Speciality", "Total Patients"), show="headings", height=8)
        self.patients_per_doctor_table.heading("Doctor Name", text="Doctor Name")
        self.patients_per_doctor_table.heading("Speciality", text="Speciality")
        self.patients_per_doctor_table.heading("Total Patients", text="Total Patients")
        self.total_patients_label = tk.Label(self, text="")


    def show_total_doctors(self):
        for r in self.doctor_list_table.get_children():
            self.doctor_list_table.delete(r)
        for d in doctors:
            self.doctor_list_table.insert("", "end", values=(d.full_name(), d.get_speciality()))
        total = len(doctors)
        self.total_doctors_label.config(text=f"Total number of doctors: {total}")
        self.doctor_list_table.pack(pady=10)
        self.total_doctors_label.pack(pady=5)


    def show_patients_per_doctor(self):
        try:
            df = pd.read_csv("assignments.csv")
        except FileNotFoundError:
            messagebox.showinfo("Info", "No assignments exist yet")
            return
        result = ""
        for i, d in enumerate(doctors):
            count = (df["doctor_id"] == (i+1)).sum()
            result += f"{d.full_name()}: {count} patients\n"

        messagebox.showinfo("Patients per Doctor", result)
    def show_appointments_per_month(self):
        try:
            df = pd.read_csv("assignments.csv")
        except FileNotFoundError:
            messagebox.showinfo("Info", "No assignments exist yet")
            return
        result = ""
        for i, d in enumerate(doctors):
            count = (df["doctor_id"] == (i+1)).sum()
            result += f"{d.full_name()}: {count} appointments this month\n"
        messagebox.showinfo("Appointments per Doctor", result)
        #------------------------------------------------------------------
    def show_patients_per_doctor(self):
        for r in self.patients_per_doctor_table.get_children():
            self.patients_per_doctor_table.delete(r)
        try:
            df = pd.read_csv("assignments.csv")
        except FileNotFoundError:
            df = pd.DataFrame(columns=["patient_id", "doctor_id"])
        total_patients = 0
        for i, d in enumerate(doctors):
            count = (df["doctor_id"] == (i+1)).sum()
            total_patients += count
            self.patients_per_doctor_table.insert("","end",values=(d.full_name(), d.get_speciality(), count))
        self.patients_per_doctor_table.pack(pady=10)
        self.total_patients_label.config(text=f"Total patients assigned: {total_patients}")
        self.total_patients_label.pack(pady=5)
#-------------------------------------------------------
        

    def show_appointments_per_month(self):
        for r in self.appointments_table.get_children():
            self.appointments_table.delete(r)
            self.appointments_frame.pack(pady=10, fill="both", expand=True)
        filename = "registered_patients.csv"
        if os.path.exists(filename):
            try:
                df = pd.read_csv(filename)
            except pd.errors.EmptyDataError:
                df = pd.DataFrame(columns=["patient_id","doctor_id","month","day","hour","symptoms"])
        else:
            df = pd.DataFrame(columns=["patient_id","doctor_id","month","day","hour","symptoms"])
        for i, d in enumerate(doctors):
            doctor_id = i+1
            months_count = [0]*12
            doctor_df = df[df["doctor_id"] == doctor_id]
            for idx, row in doctor_df.iterrows():
                m = int(row["month"])
                if 1 <= m <= 12:
                    months_count[m-1] += 1
            values = [doctor_id, d.full_name(), d.get_speciality()] + months_count
            self.appointments_table.insert("", "end", values=values)
        self.appointments_table.pack(pady=10)

#---------------------------------------------------------
class AdminPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tk.Label(self, text="Admin Management", font=("Arial", 18)).pack(pady=20)
        tk.Button(self, text="Update Username", width=30, command=self.show_update_username).pack(pady=5)
        tk.Button(self, text="Update Password", width=30, command=self.show_update_password).pack(pady=5)
        tk.Button(self, text="Update Address", width=30, command=self.show_update_address).pack(pady=5)
        self.form_frame = tk.Frame(self)
        self.form_frame.pack(pady=10)
        tk.Label(self.form_frame, text="New Username").grid(row=0, column=0, padx=5, pady=5)
        self.username_entry = tk.Entry(self.form_frame)
        self.username_entry.grid(row=0, column=1, padx=5, pady=5)
        self.username_save_btn = tk.Button(self.form_frame, text="Save", command=self.update_username)
        self.username_save_btn.grid(row=0, column=2, padx=5, pady=5)
        tk.Label(self.form_frame, text="New Password").grid(row=1, column=0, padx=5, pady=5)
        self.password_entry = tk.Entry(self.form_frame, show="*")
        self.password_entry.grid(row=1, column=1, padx=5, pady=5)
        self.password_save_btn = tk.Button(self.form_frame, text="Save", command=self.update_password)
        self.password_save_btn.grid(row=1, column=2, padx=5, pady=5)
        tk.Label(self.form_frame, text="New Address").grid(row=2, column=0, padx=5, pady=5)
        self.address_entry = tk.Entry(self.form_frame)
        self.address_entry.grid(row=2, column=1, padx=5, pady=5)
        self.address_save_btn = tk.Button(self.form_frame, text="Save", command=self.update_address)
        self.address_save_btn.grid(row=2, column=2, padx=5, pady=5)
        self.username_entry.grid_remove()
        self.username_save_btn.grid_remove()
        self.password_entry.grid_remove()
        self.password_save_btn.grid_remove()
        self.address_entry.grid_remove()
        self.address_save_btn.grid_remove()

        
        tk.Button(self, text="Back", command=lambda: app.show(MenuPage)).pack(pady=10)


    def show_update_username(self):
        self.hide_all_forms()
        self.username_entry.grid()
        self.username_save_btn.grid()

    def show_update_password(self):
        self.hide_all_forms()
        self.password_entry.grid()
        self.password_save_btn.grid()

    def show_update_address(self):
        self.hide_all_forms()
        self.address_entry.grid()
        self.address_save_btn.grid()

    def hide_all_forms(self):
        self.username_entry.grid_remove()
        self.username_save_btn.grid_remove()
        self.password_entry.grid_remove()
        self.password_save_btn.grid_remove()
        self.address_entry.grid_remove()
        self.address_save_btn.grid_remove()

#save
    def update_username(self):
        new_username = self.username_entry.get().strip()
        if not new_username:
            messagebox.showwarning("Warning", "Username cannot be empty")
            return
        if admin.update_username(new_username):
            messagebox.showinfo("Success", "Username updated successfully")
        else:
            messagebox.showinfo("Info", "Username is the same as before")

    def update_password(self):
        new_password = self.password_entry.get().strip()
        if not new_password:
            messagebox.showwarning("Warning", "Password cannot be empty")
            return
        admin.update_password(new_password)
        messagebox.showinfo("Success", "Password updated successfully")

    def update_address(self):
        new_address = self.address_entry.get().strip()
        if not new_address:
            messagebox.showwarning("Warning", "Address cannot be empty")
            return
        if admin.update_address(new_address):
            messagebox.showinfo("Success", "Address updated successfully")
        else:
            messagebox.showinfo("Info", "Address is the same as before")

if __name__ == "__main__":
    myApplication().mainloop()
