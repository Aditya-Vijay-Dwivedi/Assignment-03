import random
import datetime
from IPython.paths import locate_profile
from tensorflow.python.keras.backend import reset_uids

logged_user = ''
logged = False
with open("user.txt", "w") as file:
    file.write("")

def fetch(id):
    with open("users.txt", "r") as users:
        for line in users:
            if id== line.strip().split("|")[0]:
                password= line.strip().split("|")[2]
                return password
            else:
                print("User Id Do not exist. Please Check and reenter ID.")
                return None




def register():
    id0= input("Enter new User ID: ")
    with open("users.txt", "r") as users:
        for line in users:
            id= line.strip().split("|")[0]
            if id0==id:
                print("User Id already exist Try Logining In. Or enter new id for Regisration.")
                break
        else:
            name = input("Enter your Name: ")
            DOB = input("Enter your date of birth: ")
            city = input("Enter your city: ")
            state = input("Enter your state: ")
            password = input("Enter your password: ")
            conf = input("Confirm your password: ")
            ask = True
            users.close()
            while ask:
                if password == conf:

                    ask = False
                else:
                    print("Password did not match please enter again.")
                    conf = input("Confirm your password: ")
            else:
                with open("users.txt", "a") as users:
                    users.write(f"{id0}|{name}|{password}|{DOB}|{city}|{state}\n")
                    print("You have been registered successfully.")




def login():
    user= input("Enter User id: ")
    if user=="admin":
        pawd= input("Please Enter Admin Password: ")
        if pawd=="admin@123":
            logged = "admin"
            admin()
    else:
        passwd= fetch(user)
        if passwd== None:
            logged = False
        else:
            pwd= input("Enter Your Password: ")
            if passwd==pwd:
                print("Logged In Successfully. ")
                logged = True
                with open("users.txt", "r") as users:
                    for line in users:
                        id = line.strip().split("|")[0]
                        if user== id:
                            id0= id
                            name= line.strip().split("|")[1]
                with open("user.txt", "w") as user:
                    user.write(f"{id0}|{name}")

            else:
                print("Wrong password Try Again")




    return logged

def Quiz():
    global logged
    quiz= True
    while quiz:
        if logged==True:
                response = input('''
Choose option:
1. Attempt Quiz
2. Score
3. Profile
4. Logout
5. Exit

    select option 1/2/3/4/5: ''')

                if response == '1':
                    attempt()
                elif response == '2':
                    score()
                elif response == '3':
                    profile()
                elif response == '4':
                    logout()
                elif response=="5":
                    exit()
                else:
                    print("Enter a valid choice.")
        else:
            logged= login()

def tst(file):
    sc= 0
    que= []
    with open(file, "r") as quiz:
        lines= quiz.readlines()
        for id in range(5):
            id1 = random.randint(0, 9)
            if id1 in que:
                id1 = random.randint(0, 9)
                id-=1
            else:
                line = lines[id1]
                question = line.split("|")[1]
                op1 = line.split("|")[2]
                op2 = line.split("|")[3]
                op3 = line.split("|")[4]
                answer = line.split("|")[5]
                ans = input(f"""
                Q{id + 1}: {question}
                1. {op1}
                2. {op2}
                3. {op3}
                            """)
                que.append(id1)
                if ans == answer:
                    sc += 1

        return sc
def attempt():
    play= True
    while play:
        cat= int(input("""
Choose The Category Of Quiz: 
1. DSA
2. DBMS
3. Python
Enter Choice: 1/2/3...  
        """))

        if cat==1:
            file= "DSA.txt"
            type= "DSA"
            result= tst(file)
        elif cat==2:
            file= "DBMS.txt"
            type= "DBMS"
            result= tst(file)
        elif cat == 3:
            file = "PYTHON.txt"
            type= "Python"
            result = tst(file)
        else:
            print("Enter a valid choice.")
            break

        print(f"Your {type} quiz result was: {result}/5")
        date= datetime.datetime.now()
        with open("user.txt", "r") as user:
            for line in user:
                id= line.strip().split("|")[0]
                name = line.strip().split("|")[1]

        with open("result.txt", "a") as file:
            file.write(f"{id}|{name}|{type}|{result}|{date}\n")




def score():
    with open("user.txt", "r") as user:
        for line in user:
            id = line.strip().split("|")[0]
            name = line.strip().split("|")[1]
    liness=[]
    with open("result.txt") as result:
        lines = result.readlines()
        for line in lines:
            if line.strip().split("|")[0]==id:
                print(line)
                liness.append(line)

    return liness

def admin():
    global logged
    admin= True
    while admin:
            response = input('''
Choose option:
1. Check Profiles
2. Update Question
3. Logout
4. Exit

    select option 1/2/3/4/5: ''')

            if response == '1':
                check_profile()
            elif response == '2':
                quiz_update()
            elif response == '3':
                logout()
            elif response == "4":
                exit()
            else:
                print("Enter a valid choice.")

def check_profile():
    with open("users.txt", "r") as users:
        lines= users.readlines()
        for line in lines:
            print(line)

def quiz_update():
    response = input('''
Which Quiz Do You want to edit:
1. DSA
2. DBMS
3. Python
4. Exit

select option 1/2/3/4: ''')
    if response == '1':
        file= "DSA.txt"
    elif response == '2':
        file= "DBMS.txt"
    elif response == '3':
        file= "PYTHON.txt"
    elif response == "4":
        exit()
    question= input("Enter new question: \n")
    op1= input("Enter option 1: ")
    op2 = input("Enter option 2: ")
    op3 = input("Enter option 3: ")
    result= input("Enter the correct answer option: ")
    with open(file, "r") as quiz:
        lines= quiz.readlines()
        id= len(lines)+1
    with open(file, "a") as quiz:
        file.write(f"{id}|{question}|{op1}|{op2}|{op3}|{result}\n")


def profile():
    global logged
    if logged== True:
        with open("user.txt", "r") as user:
            for line in user:
                id0 = line.strip().split("|")[0]
                name = line.strip().split("|")[1]
        with open("users.txt", "r") as users:
            for line in users:
                id = line.strip().split("|")[0]
                if id0 == id:
                    id= id
                    name= line.strip().split("|")[1]
                    dob= line.strip().split("|")[3]
                    city= line.strip().split("|")[4]
                    state= line.strip().split("|")[5]
                print(f"""
                id:{id}
                name: {name}
                DOB: {dob}
                city: {city}
                state: {state}          
                """)
                print(f"Score: ")
                for n in score():
                    print(n)
    else:
        login()
    return logged


def update():
    id0= input("Enter the you user id: ")
    with open("users.txt", "r") as users:
        for line in users:
            id = line.strip().split("|")[0]
            if id0 == id:
                print("User Id already exist Try Logining In. Or enter new id for Regisration.")
                break
        else:
            name = input("Enter your Name: ")
            DOB = input("Enter your date of birth: ")
            city = input("Enter your city: ")
            state = input("Enter your state: ")
            password = input("Enter your password: ")
            conf = input("Confirm your password: ")
            ask = True
            users.close()
            while ask:
                if password == conf:

                    ask = False
                else:
                    print("Password did not match please enter again.")
                    conf = input("Confirm your password: ")
            else:
                with open("users.txt", "a") as users:
                    users.write(f"{id0}|{name}|{password}|{DOB}|{city}|{state}\n")
                    print("You have been registered successfully.")

def update_profile():
    global  logged
    if logged== False:
        logged= login()
        update()
    elif logged== True:
        update()
        logged= True
    else:
        print(logged)
    return logged


def logout():
    logged= False
    print("You are Succesfully logged out. ")
    return logged
def terminate():
    exit()

def main():
    global logged
    print("Welcome in LNCT")
    response = input('''
Choose option:
1. Registration
2. Login
3. Quiz
4. Profile
5. Exit

    select option 1/2/3/4: ''')

    if response == '1':
        register()
    elif response == '2':
        logged = login()
    elif response == '3':
        Quiz()
    elif response == '4':
        logged= profile()

    elif response == '5':
        exit()
    else:
        print("Invalid Choice, Please select correct option")
        main()
    return logged
start= True
while start:
    logged= main()
    print(logged)