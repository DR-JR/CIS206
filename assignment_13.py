# -*- coding: utf-8 -*-
"""
Created on Sat Nov 21 22:08:32 2026

@author: indig
"""

"""
CIS 206 - Fall 2026
Assignment 13 - Ryne McCormick

Added a new class called inpatient that is a subclass of the patient class created last week. This takes all the info from the parent class and adds new relevant
information like room number and phone number and days stayed. I like working with classes though the amount of setters and getters allows lots of room for tiny
errors that can throw the whole thing off. This demonstrates multiple ways to add data to a class and display that info.
"""

class Patient:
    
    def __init__(self, first_name="", middle_name="", last_name="", address="", city="", state="", zipcode="", phone="", em_contact_name="", em_contact_phone=""):
        
        self.first_name = first_name
        self.middle_name = middle_name
        self.last_name = last_name
        self.address = address
        self.city = city
        self.state = state
        self.zipcode = zipcode
        self.phone = phone
        self.em_contact_name = em_contact_name
        self.em_contact_phone = em_contact_phone
        
    def set_first_name(self, first_name):
        self.first_name = first_name
    def set_middle_name(self, middle_name):
        self.middle_name = middle_name
    def set_last_name(self, last_name):
        self.last_name = last_name
    def set_address(self, address):
        self.address = address
    def set_city(self, city):
        self.city = city
    def set_state(self, state):
        self.state = state
    def set_zipcode(self, zipcode):
        self.zipcode = zipcode
    def set_phone(self, phone):
        self.phone = phone
    def set_em_contact_name(self, em_contact_name):
        self.em_contact_name = em_contact_name
    def set_em_contact_phone(self, em_contact_phone):
        self.em_contact_phone = em_contact_phone
    
    def get_first_name(self):
        return self.first_name
    def get_middle_name(self):
        return self.middle_name
    def get_last_name(self):
        return self.last_name
    def get_address(self):
        return self.address
    def get_city(self):
        return self.city
    def get_state(self):
        return self.state
    def get_zipcode(self):
        return self.zipcode
    def get_phone(self):
        return self.phone
    def get_em_contact_name(self):
        return self.em_contact_name
    def get_em_contact_phone(self):
        return self.em_contact_phone
    
    def __str__(self):
        return (f"First Name: {self.first_name}\n"
                f"Middle Name: {self.middle_name}\n"
                f"Last Name: {self.last_name}\n"
                f"Address: {self.address}\n"
                f"City: {self.city}\n"
                f"State: {self.state}\n"
                f"Zipcode: {self.zipcode}\n"
                f"Phone: {self.phone}\n"
                f"Emergency Contact: {self.em_contact_name}\n"
                f"Emergency Contact Phone: {self.em_contact_phone}")

class Inpatient(Patient):   # the new subclass
    def __init__(self, first_name="", middle_name="", last_name="", address="", city="", state="", zipcode="", phone="", em_contact_name="", em_contact_phone="", room="", room_phone=""):
        
        super().__init__(first_name, middle_name, last_name, address, city, state, zipcode, phone, em_contact_name, em_contact_phone)   # inherits the values from the parent
        self.room = room    # adds new methods
        self.room_phone = room_phone
        self.days_admitted = 0
        
    def set_room(self, room):   # the new setters
        self.room = room
    def set_room_phone(self, room_phone):
        self.room_phone = room_phone
    
    def get_room(self):     # the new getters
        return self.room
    def get_room_phone(self):
        return self.room_phone
    def get_days_admitted(self):
        return self.days_admitted
    
    def add_day(self):  # doesn't need a setter since it's set at the top
        self.days_admitted +=1
        
    def __str__(self):
        return (f"{super().__str__()}\n"
                f"Room: {self.room}\n"
                f"Room Phone #: {self.room_phone}")
    
pat1 = Inpatient("George", "Tiberius", "Lazlo", "123 Fake Street", "Springfield", "MO", "24324", "1234567890", "Billy Jean", "8675309")     # creates the class with the parameters from the parent

pat1.set_room("42") # sets the room
pat1.set_room_phone("2345678901") # sets the room phone
pat1.set_phone("5552222222") # sets the patient phone through the new class
pat1.add_day()  # adds days to the total stay time
pat1.add_day()
pat1.add_day()
print(pat1)     # prints the patient
print("Days admitted:", pat1.get_days_admitted())   # returns the days admitted