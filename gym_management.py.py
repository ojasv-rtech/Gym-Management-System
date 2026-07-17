import csv

manager_username = "manager"
manager_password = "1234"
user_username = "user"
user_password = "4567"


def manager_login():
    entered_username = input("Enter manager username: ")
    entered_password = input("Enter manager password: ")
    return entered_username == manager_username and entered_password == manager_password


def user_login():
    entered_username = input("Enter user username: ")
    entered_password = input("Enter user password: ")
    return entered_username == user_username and entered_password == user_password



def about():
    print("This project is about GYM MANAGMENT SYSTEM . ")


def read():
    print("Reading the Members details")
    f=open("GymManagement1.csv","r",newline='\n')
    a=csv.reader(f)
    for i in a :
        print(i)


def Add():
    print("adding a new member in the gym")
    print("========================")
    n=int(input("enter the number of members you want to add"))
    f=open("GymManagement1.csv" ,"a" ,newline='')
    a=csv.writer(f)
    ID=int(input("enter id no."))
    Name=input("enter name of the member")
    Membership=input("enter the membership type ")
    Contact=int(input("enter the contact no."))
    l=[ID,Name,Membership,Contact]
    a.writerow(l)
    f.close()


def update():
    print("Updating the record")
    print("========================")
    f = open("GymManagement1.csv", "r", newline='\r')
    a = csv.reader(f)
    rows = list(a)  
    id_ = int(input("Enter the ID of the member whose details you want to update: "))
    found = False
    for i in range(len(rows)):
        if rows[i][0] == str(id_):
            print("ID=", rows[i][0])
            print("Name=", rows[i][1])
            print("Membership=", rows[i][2])
            print("Contact=", rows[i][3])
            choice = input("Do you want to continue? (y/n): ")
            if choice == 'y':
                idno = int(input("Enter ID no.: "))
                name_ = input("Enter name: ")
                membership_ = input("Enter membership type: ")
                contact_ = int(input("Enter contact no.: "))
                rows[i] = [idno, name_, membership_, contact_]
                found = True
                print("Record updated")
                break
    f.close()

    if found==True:
         f1=open("GymManagement1.csv", "w", newline='\r\n')
         writer = csv.writer(f1)
         writer.writerows(rows)
    else:
        print("Member not found")

            
def search():
    print("========================")
    f = open("GymManagement1.csv", "r")
    reader = csv.reader(f)
    z = int(input("Enter the ID no. you want to search: "))
    found = False
    for rec in reader:
        if len(rec) > 0 and rec[0] == str(z):
            print("ID No=", rec[0])
            print("Name=", rec[1])
            print("Membership=", rec[2])
            print("Contact=", rec[3])
            found = True
            break
    if found==False:
        print("User not found")
    f.close()


def delete():
    print("Deleting record")
    print("========================")
    f=open("GymManagement1.csv","r")
    f1=open("GymManagement2.csv","w" , newline='')
    r=int(input("enter the id of the member you want to delete"))
    found=False
    a=csv.reader(f)
    a1=csv.writer(f1)
    for rec in a:
        if len(rec)>0 and rec[0]==str(r):
            print("id=" , rec[0])
            print("Name=",rec[1])
            print("Membership=" , rec[2])
            print("Contact=",rec[3])
            choice=input("Do you want to delete this record?(y/n)")
            if choice=='y' or 'Y':
                found=True
                print("Record deleted")
            else:
                a1.writerow(rec)
        else:
            a1.writerow(rec)
    if found==False:
        print("User not found")
        
    f.close()
    f1.close()
    input("press any key to enter")
    
            
            
while True:
    print("=========================")
    print("        GYM MANAGEMENT   ")
    print("==========================")
    print("         MENU            ")
    print("1. Manager login")
    print("2. User login")
    print("3. Exit")
    ch=int(input("enter the choice:"))
    if ch==1:
        
        if manager_login():
            
            while True:
                    print("WELCOME MANAGER SIR ")
                    print("====================")
                    print("1.ABOUT PROJECT")
                    print("2.VIEW MEMBERS")
                    print("3.ADDING A NEW GYM MEMBER DETAIL IN A FILE")
                    print("4.UPDATE THE EXISTING RECORD OF MEMBER IN FILE")
                    print("5.SEARCHING A MEMBER IN FILE")
                    print("6.DELETE A RECORD OF A MEMBER")
                    print("7.EXIT THE PROGRAM")
                    c=int(input("enter choice:"))
                    if c==1:
                          about()
                    elif c==2:
                          read()
                    elif c==3:
                          Add()
                    elif c==4:
                         update()
                    elif c==5:
                         search()
                    elif c==6:
                        delete()
                    elif c==7:
                        
                        z=input("do you want to continue,enter y or n")
                        if z=='n':
                          break

        else:
            print("invalid username password . Recheck again ")
    elif ch==2:
        
        if user_login():
            while True:
                print("Welcome into our gym")
                print("====================")
                print("1.about project")
                print("2. VIEW MEMBERS")
                print("3. SEARCH A MEMBER")
                print("4. EXIT ")
                c=int(input("enter the choice:"))
                if c==1:
                    about()
                elif c==2:
                    read()
                elif c==3:
                    search()
                elif c==4:
                    
                    z=input("do you want to continue,enter y or n")
                    if z=='n':
                            break
                    

        else:
            print("invalid username password . Recheck again ")                

    elif ch==3:
        d=input("do you want to continue , y or n:")
        if d=='n':
            break

print("PROGRAM TERMINATED SUCCESFULLY")
print("THANK YOU FOR VISITING OUR GYM")







                        
                          
            









    
    
