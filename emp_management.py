

class Employee_details:
    def department(self):
        dep_list = []
        x = int(input("Enter the no.of departments:"))
        for i in range(x):
            d = input("Enter the department:")
            dep_list.append(d)
        return dep_list

    def job_title(self):
        job_list = []
        y = int(input("Enter the no.of jobs:"))
        for i in range(y):
            j = input("Enter the job:")
            job_list.append(j)
        return job_list

class Employee_Management:
    employee_dict = {}

    def __init__(self, name, department, job_title):
        self.name = name
        self.department = department
        self.job_title = job_title

    def add_employee(self):
        self.employee_dict[self.name] = {'name': self.name, 'department': self.department, 'job_title': self.job_title}

        print("Added successfully...")

    def view_employee(self):
        ch = int(input("1.View all employee \n2.View single employee \nSelect your choice:"))
        
        if ch == 1:
            print(self.employee_dict)
        elif ch == 2:
            view_emp = input("Enter the employee name u want to view:")
            if view_emp in self.employee_dict:
                print(self.employee_dict[view_emp])
            else:
                print("Employee does not exist")
        else:
            print("Invalid choice")
    
    def update_employee(self):
        upd_name = input("Enter the employee name you want to update:")
        
        if upd_name in self.employee_dict:
            print(self.employee_dict[upd_name])
            ch = int(input("1.Update name \n2.Update department\n3.Update job titile\n select your choice:"))
            
            if ch == 1:
                new_name = input("Enter the new name:")
                self.employee_dict[upd_name]['name'] = new_name
                sub_dict = self.employee_dict.pop(upd_name)
                self.employee_dict[new_name] = sub_dict
                print(self.employee_dict[new_name])

                print("Updated successfully..")
                print(self.employee_dict[new_name])
            
            elif ch == 2:
                new_dep = input("Enter new department name: ")
                self.employee_dict[upd_name]['department'] = new_dep

                print("Updated successfully:")
                print(self.employee_dict[upd_name])
            
            elif ch == 3:
                new_job = input("Enter new job title : ")
                self.employee_dict[upd_name]['job_title'] = new_job

                print("Updated successfully..")
                print(self.employee_dict[upd_name])
            
            else:
                print("Invalid choice")
        
        else:
            print("Employee not found")

    
    def delete_employee(self):
        del_name = input("Enter the employee name to delete: ")
        
        if del_name in self.employee_dict:
            ch = int(input("1.Delete name \n2.Delete department\n3.Delete job titile\n select your choice:"))
            
            if ch == 1:
                del self.employee_dict[del_name]
                
                print("Deleted successfully..")
                print(self.employee_dict)
            
            elif ch == 2:
                del self.employee_dict[del_name]['department']

                print("Department deleted successfully")
                print(self.employee_dict)

            elif ch == 3:
                del self.employee_dict[del_name]['job_title']

                print("Job title deleted successfully")
                print(self.employee_dict)

            else:
                print("Invalid choice.")

        else:
            print("Employee not found")


while True:
    choice = int(input("1.Add employee\n2.View employee\n3.Update employee\n4.Delete employee\n5.Exit\nSelect your choice:"))
    
    if choice == 1:
        ename = input("Enter the employee name:")
        emp = Employee_details()
        d_list = emp.department()
        j_list = emp.job_title()

        e = Employee_Management(ename, d_list, j_list)
        e.add_employee()
    
    elif choice == 2:
        e.view_employee()

    elif choice == 3:
        e.update_employee()

    elif choice == 4:
        e.delete_employee()

    elif choice == 5:
        print("Exiting program...!")
        break

    else:
        print("Invalid choice")
