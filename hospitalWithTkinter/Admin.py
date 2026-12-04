from Doctor import Doctor
from Patient import Patient
import pandas as pd
import os


class Admin:
    """Logic-only Admin class (GUI ready)"""

    def __init__(self, username, password, address=''):
        self.__username = username
        self.__password = password
        self.__address = address

    # ---------------- LOGIN ----------------
    def check_login(self, username, password):
        return username == self.__username and password == self.__password

    # ---------------- GETTERS ----------------
    def get_username(self):
        return self.__username

    def get_address(self):
        return self.__address

    # ---------------- UPDATE DETAILS ----------------
    def update_username(self, new_username):
        if new_username == self.__username:
            return False
        self.__username = new_username
        return True

    def update_password(self, new_password):
        self.__password = new_password

    def update_address(self, new_address):
        if new_address == self.__address:
            return False
        self.__address = new_address
        return True

    # ---------------- DOCTOR MANAGEMENT ----------------
    def add_doctor(self, doctors, first_name, surname, speciality):
        for d in doctors:
            if d.get_first_name() == first_name and d.get_surname() == surname:
                return False
        doctors.append(Doctor(first_name, surname, speciality))
        self.save_doctors_to_file(doctors)
        return True

    def get_doctors(self, doctors):
        return doctors

    def update_doctor(self, doctors, index, field, new_value):
        if index not in range(len(doctors)):
            return False

        if field == "first_name":
            doctors[index].set_first_name(new_value)
        elif field == "surname":
            doctors[index].set_surname(new_value)
        elif field == "speciality":
            doctors[index].set_speciality(new_value)
        else:
            return False
        self.save_doctors_to_file(doctors)

        return True

    def delete_doctor(self, doctors, index):
        if index not in range(len(doctors)):
            return False
        doctors.pop(index)
        self.save_doctors_to_file(doctors)
        return True
    #-------------------****************--------------------
    # ---------------- SAVE DOCTORS ----------------
    def save_doctors_to_file(self, doctors, filename="doctors.csv"):
        data = []

        for d in doctors:
            data.append({
                "first_name": d.get_first_name(),
                "surname": d.get_surname(),
                "speciality": d.get_speciality()
            })

        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)


    # ---------------- PATIENTS ----------------
    def get_patients_from_file(self, filename="patient.csv"):
        try:
            df = pd.read_csv(filename)
            return df
        except FileNotFoundError:
            return None
    def save_assignment(self, patient_id, doctor_id, filename="assignments.csv"):
        if os.path.exists(filename):
            df = pd.read_csv(filename)
        else:
            df = pd.DataFrame(columns=["patient_id", "doctor_id"])
        exists = ((df["patient_id"] == patient_id) &(df["doctor_id"] == doctor_id)).any()

        if exists:
            return False
        new_row = {"patient_id": patient_id,"doctor_id": doctor_id}
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(filename, index=False)

        return True

    def assign_doctor_to_patient(self, patients, doctors, patient_index, doctor_index):
        if patient_index not in range(len(patients)):
            return False
        if doctor_index not in range(len(doctors)):
            return False

        patients[patient_index].link(doctors[doctor_index].full_name())
        doctors[doctor_index].add_patient(patients[patient_index])
        self.save_assignment(patient_index+1,doctor_index)
        return True
        
    def save_patients_to_file(self, patients, filename="patients.csv"):
        data = []

        for p in patients:
            data.append({"first_name": p.get_first_name(),"surname": p.get_surname(),"age": p.get_age(),"mobile": p.get_mobile(),
                        "postcode": p.get_postcode(),"symptoms": p.get_symptoms()
            })

        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)

    def discharge_patient(self, patients, discharged_patients, patient_index):
        
        patient = patients.pop(patient_index)
        discharged_patients.append(patient)
        self.save_patients_to_file(patients)
        return patient

    def get_discharged_patients(self, discharged_patients):
        return discharged_patients
    # ---------------- SAVE PATIENTS ----------------
    
    #assignment
    # ---------------- SAVE ASSIGNMENT ----------------



