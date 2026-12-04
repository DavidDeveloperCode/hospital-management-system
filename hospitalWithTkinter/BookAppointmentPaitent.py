
from tkinter import *
import pandas as pd 
import os
from tkinter import messagebox

OtomaticSystem = Tk()
OtomaticSystem.geometry("600x600")
OtomaticSystem.title("Appointment System")

# Functions 
def add_patient():
    data = {"first_name": entry1.get(),"surname": entry2.get(),"age": entry3.get(),"mobile": entry4.get(),
        "postcode": entry5.get(),"symptoms": entry6.get()}

    filename = "patients.csv"
    if os.path.exists(filename):
        try:
            df = pd.read_csv(filename)
        except pd.errors.EmptyDataError:
            df = pd.DataFrame(columns=["first_name","surname","age","mobile","postcode","symptoms"])
    else:
        df = pd.DataFrame(columns=["first_name","surname","age","mobile","postcode","symptoms"])
    df = pd.concat([df, pd.DataFrame([data])], ignore_index=True)
    df.to_csv(filename, index=False)
    entry1.delete(0, END)
    entry2.delete(0, END)
    entry3.delete(0, END)
    entry4.delete(0, END)
    entry5.delete(0, END)
    entry6.delete(0, END)
    
    messagebox.showinfo("Success", "Your request has been submitted. We will contact you soon.")

def show_patient_form():
    home_frame.pack_forget()
    patient_form_frame.pack(fill="both", expand=True)


# ---------- Home Frame ----------
home_frame = Frame(OtomaticSystem)
home_frame.pack(fill="both", expand=True)

Label(
    home_frame,
    text="Welcome",
    font=("Arial", 20, "bold")
).pack(pady=20)

Button(
    home_frame,
    text="Book Appointment",
    font=("Arial", 14),
    command=show_patient_form
).pack(pady=10)

# ---------- Patient Form Frame ----------
patient_form_frame = Frame(OtomaticSystem)

Label(
    patient_form_frame,
    text="Patient Information",
    font=("Arial", 18, "bold")
).pack(pady=10)

Label(patient_form_frame, text="First Name",font=("Arial",12,"bold")).pack()
entry1 = Entry(patient_form_frame, font=("Arial", 12))
entry1.pack()

Label(patient_form_frame, text="Surname",font=("Arial",12,"bold")).pack()
entry2 = Entry(patient_form_frame, font=("Arial", 12))
entry2.pack()

Label(patient_form_frame, text="Age",font=("Arial",12,"bold")).pack()
entry3 = Entry(patient_form_frame, font=("Arial", 12))
entry3.pack()

Label(patient_form_frame, text="Mobile",font=("Arial",12,"bold")).pack()
entry4 = Entry(patient_form_frame, font=("Arial", 12))
entry4.pack()

Label(patient_form_frame, text="Postcode:",font=("Arial",12,"bold")).pack()
entry5 = Entry(patient_form_frame,font=("Arial", 12))
entry5.pack()

Label(patient_form_frame, text="Symptoms:",font=("Arial",12,"bold")).pack()
entry6 = Entry(patient_form_frame,font=("Arial", 12))
entry6.pack()

Button(patient_form_frame, text="Submit", command=add_patient,font=("Arial",14,"bold")).pack(pady=10)



OtomaticSystem.mainloop()
