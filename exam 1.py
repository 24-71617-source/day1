class Student :
    def __init__(self,name,id_number,grade):
        self.name = name
        self.id_number = id_number
        self.grade = grade
        
    def update_grade (self , new_grade):
        print (f'New Grade : {new_grade}')
        if -1 < new_grade < 101:
            print ('grade updated!')
        else:
            print('grade update unsuccessfully!')
        
    def display_profile(self):
        print(f'\nName : {self.name}')
        print(f'ID : {self.id_number}')
        print(f'Grade : {self.grade}\n')
        
        
        
student1 = Student ('jessa',2477717,79)
student1.display_profile()
student1.update_grade(90)



student2 = Student ('angelica',2473567,85)
student2.display_profile()
student1.update_grade(101)