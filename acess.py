class Student:
    def __init__(self, name, age):
        self.name = name # Public attribute
        self.age = age # Public attribute
    def show_info(self): # Public method
        print(f"Student Name: {self.name}, Age: {self.age}")
        
# ---- Usage ----
s = Student("Alice", 20)
# Accessing public attributes directly
print(s.name) # ¥ Accessible
print(s.age) # ¥ Accessible
# Accessing public method
s.show_info() # ¥ Accessible