import pandas as pd
class Patient:
    """Patient class"""

    def __init__(self, first_name, surname, age, mobile, postcode,symptoms):
        """
        Args:
            first_name (string): First name
            surname (string): Surname
            age (int): Age
            mobile (string): the mobile number
            address (string): address
        """

        #ToDo1
        self.__first_name=first_name
        self.__surname=surname
        self.__age=age
        self.__mobile=mobile
        self.__postcode=postcode
        self.__doctor = 'None'
        self.__symptoms=symptoms
       

    
    def full_name(self) :
        """full name is first_name and surname"""
        #ToDo2
        return f" {self.__first_name} , {self.__surname}"


    def get_doctor(self) :
        #ToDo3
        return self.__doctor
    def get_age(self) :
        #ToDo3
        return self.__age
    def get_mobile(self) :
        #ToDo3
        return self.__mobile
    
    def get_postcode(self) :
        #ToDo3
        return self.__postcode
    def get_symptoms(self):
        return self.__symptoms




    def link(self, doctor):
        """Args: doctor(string): the doctor full name"""
        self.__doctor = doctor

    def print_symptoms(self):
        """prints all the symptoms"""
        #ToDo4
        print(self.__symptoms)

    def __str__(self):
        return f'{self.full_name():^30}|{self.__doctor:^30}|{self.__age:^5}|{self.__mobile:^15}|{self.__postcode:^10}'
    # def print_patients(self,patients):
    #     print(patients)
    

# x=Patient("David","Omidi",32,12345678,"B27 LH")
# y=Patient("David","Omidii",32,12345678,"B27 LH")
# z=Patient("David","Omidiii",32,12345678,"B27 LH")
# print(x.__str__(),y.__str__(),z.__str__())
