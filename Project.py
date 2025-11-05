import mysql.connector as c
db = c.connect(host='localhost',user = 'root',password='17112024',database = 'project')
mc = db.cursor()
print("**********************************WELCOME TO HOSTEL MANAGEMENT DATABASE**********************************")
print("Chose one of the following options")
print("Press 1 if you want to login as an admin")
print("Press 2 if you want to login as a student")
x = int(input("Enter Your Choice: "))
if x == 1:
    while True:
        print("WELCOME TO THE HOSTEL DATABASE")
        print("PRESS 1 FOR SEEING STUDENT INFORMATIONS/PRESS 2 FOR SEEING ANY REGISTERED COMPLAINTS/PRESS 3 FOR SEEING PENDING FINES/PRESS 4 FOR SEEING LEAEVE APPLICATINS/PRESS 5 FOR SEEING OUTING TIMES/PRESS 6 TO TERMINATE")
        y = int(input("Enter your choice: "))
        if y == 1:
            while True:
                print("If you want to see student data press 1/If you want to edit student data press 2/If you want to exit press 3")
                z = int(input("Enter your choice: "))
                if z == 1:
                    query = "select * from student_info"
                    mc.execute(query)
                    data = mc.fetchall()
                    db.commit()
                    column_headers = [i[0] for i in mc.description]
                    print(" | ".join(column_headers))
                    for i in data:
                        print(i)
                elif z == 2:
                    print("Press 1 to add new data/Press 2 to edit existing data/Press 3 to stop entering data")
                    a = int(input("Enter your choice: "))
                    while True:
                    
                        if a == 1:
                            
                            name = input("Enter name of the student: ")
                            age = int(input("Enter age of the student: "))
                            DOB = input("Enter date of birth of student: ")
                            mobile_number = str(input("Enter mobile number: "))
                            Room_number = int(input("Enter room number: "))
                            Blood_group = input("Enter blood group: ")
                            Branch = input("Enter branch: ")
                            Proctor_name = input("Enter the proctor name: ")
                            Registration_number = input("Enter registration number: ")
                            query = "insert into student_info values('{}',{},'{}','{}',{},'{}','{}','{}','{}')".format(name,age,DOB,mobile_number,Room_number,Blood_group,Branch,Proctor_name,Registration_number)
                            mc.execute(query)
                            db.commit()
                            print("Data inserted succesfully")
                            break
                        elif a == 2:
                            reg = input("Enter the reg number you want to edit the data for: ")
                            update = input("What do you want to update Name,Age,DOB,Mobile_Number,Room_Number,Blood_group,Branch,Proctor_name: ")
                            if update == 'Age' or update == 'Room_Number':
                                new_val = int(input("Enter new value: "))
                                query = "update student_info set {} = {} where Registration_number = '{}'".format(update,new_val,reg)
                                mc.execute(query)
                                db.commit()
                                print("Data updated succesfully")
                                break
                            else:
                                new_val = input("Enter new value :")
                                query = "update student_info set {} = '{}' where Registration_number = '{}'".format(update,new_val,reg)
                                mc.execute(query)
                                db.commit()
                                print("Data updated succesfully")
                                break
                        elif a == 3:
                            break
                elif z == 3:
                    break
        elif y == 2:
            print("If you want to see all the complaints press 1/If you want to take action on the complaints press 2/To exit press 3")
            v = int(input("Enter your choice: "))
            while True:
                if v == 1:
                    query = "select * from maintenance_info"
                    mc.execute(query)
                    data = mc.fetchall()
                    column_headers = [i[0] for i in mc.description]
                    print(" | ".join(column_headers))
                    for i in data:
                        print(i)
                    break
                elif v == 2:
                    query = "select * from maintenance_info"
                    mc.execute(query)
                    data = mc.fetchall()
                    column_headers = [i[0] for i in mc.description]
                    print(" | ".join(column_headers))
                    for i in data:
                        print(i)
                    t = str(input("Enter the reg number on whose complaint you want to take action: "))
                    query = "update maintenance_info set Action_taken = 'Action Taken' where Registration_number = '{}'".format(t)
                    mc.execute(query)
                    db.commit()
                    print("Action Taken Succesfully")
                    break
                elif v == 3:
                    break
        elif y == 3:
            print("To see the database press 1/To edit the database press 2")
            r = int(input("Enter your choice: "))
            while True:
                
                if r == 1:
                    query = "select * from student_fine"
                    mc.execute(query)
                    data = mc.fetchall()
                    column_headers = [i[0] for i in mc.description]
                    print(" | ".join(column_headers))
                    for i in data:
                        print(i)
                    break
                elif r == 2:
                    query = "select * from student_fine"
                    mc.execute(query)
                    data = mc.fetchall()
                    column_headers = [i[0] for i in mc.description]
                    print(" | ".join(column_headers))
                    for i in data:
                        print(i)
                    e = input("Enter the registration number you want to collect fine for: ")
                    query = "update student_fine set Fine_Pending = 'No' where Registration_Number = '{}'".format(e)
                    mc.execute(query)
                    db.commit()
                    print("Fine collected succesfully")
                    break
        elif y == 4:
            print("Enter 1 to see all the pending leaeve applications/Press 2 to approve or decline the leaves")
            q = int(input("Enter your choice: "))
            while True:
                
                if q == 1:
                    query = "select * from student_leave"
                    mc.execute(query)
                    data = mc.fetchall()
                    column_headers = [i[0] for i in mc.description]
                    print(" | ".join(column_headers))
                    for i in data:
                        print(i)
                    break
                elif q == 2:
                    query = "select * from student_leave"
                    mc.execute(query)
                    data = mc.fetchall()
                    column_headers = [i[0] for i in mc.description]
                    print(" | ".join(column_headers))
                    for i in data:
                        print(i)
                    print("Do you want to approve or decline the leave. Press 1 to approve/2 to decline")
                    c = int(input("Enter your choice: "))
                    if c == 1:
                        y = input("Enter the namne you want to approve the leave for: ")
                        query = "update student_leave set Status = 'Accepted ' where Name = '{}'".format(y)
                        mc.execute(query)
                        db.commit()
                        print("Leave approved")
                        break
                    elif c == 2:
                        y = input("Enter the name you want to decline the leave for: ")
                        query = "update student_leave set Status = 'Declined' where Name = '{}'".format(y)
                        mc.execute(query)
                        db.commit()
                        print("Leave declned")
                        break
        elif y == 5:
            query = "select * from student_outing"
            mc.execute(query)
            data = mc.fetchall()
            column_headers = [i[0] for i in mc.description]
            print(" | ".join(column_headers))
            for i in data:
                print(i)
            print("Does the outing time increase more than 2 hours for any student")
            r = input("Yes/No: ")
            while True:
                
                if r == "Yes":
                    i = input("Enter the registration number you want to enter the fine for: ")
                    t = int(input("Enter the fine: "))
                    query = "update student_fine set Fine_amount = Fine_amount + {} where Registration_Number = '{}'".format(t,i)
                    mc.execute(query)
                    db.commit()
                    print("Fine added succesfully")
                    break
                if r == "No":
                    break
        elif y == 6:
            break
elif x == 2:
    
    while True:
        print("Enter your registration number first")
        x = input()
        query = "SELECT * FROM student_info WHERE registration_number = '{}'".format(x)
    
        mc.execute(query)
        data = mc.fetchone()  

        if data is not None:
            print("Welcome to the student hostel database")
            break 
        else:
            print("Registration number not found. Please check again.")
    while True:
        print("Press 1 for lodging outing out-time and in-time/2 for opening leave section/3 for opening complaint section/4 for checking fines/5 for exit")
        K = int(input("Enter your choice: "))
        if K == 1:
            while True:
                Name = input("Enter your Name: ")
                Room_Number = int(input("Enter your room number: "))
                Out_time = input("Enter the exit time: ")
                In_time = input("Enter the enterance time: ")
                Registration = input("Enter the Registration Number: ")
                query = "insert into student_outing values('{}',{},'{}','{}','{}')".format(Name,Room_Number,Out_time,In_time,Registration)
                mc.execute(query)
                db.commit()
                print("Time lodged succesfully")
                break
        elif K == 2:
            w = int(input("Enter 1 to apply for leave/Enter 2 to check leave status: "))
            if w == 1:
                
                while True:
                    Name = input("Enter your Name: ")
                    Room_Number = int(input("Enter your room number: "))
                    Leave_start = input("Enter your leave start in format date-month-time: ")
                    Leave_end = input("Enter your leave end in same format: ")
                    query = "insert into student_leave values('{}',{},'{}','{}')".format(Name,Room_Number,Leave_start,Leave_end)
                    mc.execute(query)
                    db.commit()
                    print("Leave Applied Succesfully")
                    break
            elif w == 2:
                while True:
                    Name = input("Enter your Name: ")
                    query = "select * from student_leave where Name = '{}'".format(Name)
                    mc.execute(query)
                    data = mc.fetchone()
                    column_headers = [i[0] for i in mc.description]
                    print(" | ".join(column_headers))
                    for i in data:
                        print(i)
                    break
        elif K == 3:
            print("Press 1 for filing a new complaint/Press 2 for checking status of existing complaint")
            f = int(input("Enter your choice: "))
            if f == 1:
                Name = input("Enter your name: ")
                Room_Number = int(input("Enter your room number: "))
                Complaint = input("Enter your issue: ")
                Registration_number = input("Enter registration number")
                query = "insert into maintenance_info values('{}',{},'{}',NULL,'{}')".format(Name,Room_Number,Registration_number)
                mc.execute(query)
                db.commit()
                print("Complaint files succesfully")
            elif f == 2:
                while True:
                    
                    y = input("Enter your registration number: ")
                    query = "select * from maintenance_info where registration_number = '{}'".format(y)
                    mc.execute(query)
                    data = mc.fetchone()
                    if data is not None:
                        column_headers = [i[0] for i in mc.description]
                        print(" | ".join(column_headers))
                        for i in data:
                            print(i)
                        break
                    else:
                        print("No complaint found")
                        break
        elif K == 4:
            while True:
                print("Enter your registration number: ")
                g = input()
                query = "select * from student_fine where Registration_Number = '{}'".format(g)
                mc.execute(query)
                data = mc.fetchall()
                column_headers = [i[0] for i in mc.description]
                print(" | ".join(column_headers))
                for i in data:
                    print(data)
                break
        elif K == 5:
            break
    
    
    
                                    
        
