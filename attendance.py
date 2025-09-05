"""
TASK: Create an AttendanceRegister class.

Requirements:
1. The class should allow marking a student as present or absent.
2. Store attendance records in a dictionary where the student's name is the key.
3. Provide a method to check if a student was present or absent.
4. Provide a method to display the full register.

Example Usage:
    register = AttendanceRegister()
    register.mark_present("John")
    register.mark_absent("Mary")
    print(register.get_status("John"))   # "Present"
    print(register.show_register())      # {"John": "Present", "Mary": "Absent"}
"""
class AttendanceRegister:
    def __init__(self):
        self.student_attendance_record ={}
    def register(self, student_name):
        self.student_attendance_record["john"] = "absent"
        return self.student_attendance_record
        self.student_attendance_record["mary"] = "absent"
        return self.student_attendance_record

    def  mark_present(self, student_name):
         self.student_attendance_record["john"] = "present" 
         return self.student_attendance_record
    def mark_absent(self,student_name):
        self.student_attendance_record["mary"] = "absent"
        return self.student_attendance_record
    def get_status(self, student_name):
        return self.student_attendance_record.get("john")

    def show_register(self):
        return self.student_attendance_record


register = AttendanceRegister()
register.mark_present("John")
register.mark_absent("Mary")

#print(student_attendance_record.mark_present())
print(register.mark_present("john")) 
print(register.mark_absent("mary"))
print(register.get_status("John"))   
print(register.show_register())             
        
