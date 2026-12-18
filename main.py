# MamaCare Connect
# Maternal Health Education and Care-Support Application

def display_welcome():
    print("===================================")
    print("       WELCOME TO MAMACARE-CONNECT")
    print("===================================")
    print("Maternal Health Education and Care Support")
    print()

display_welcome()


def get_valid_age():
    while True:
        try:
            mothers_age = int(input("Please Enter your age : "))
            if 1 <= mothers_age <= 100:
                return mothers_age
            else:
             print("Age must be between 1 year to 100 years ")
        
        except ValueError:
          print("Invalid Input Please try again")
    
# Function to Validate Pregnancy Months

def get_valid_pregnancy_month():
    while True:
        try:
            month = int(input("Enter pregnancy month (1-9): "))
            if 1 <= month <= 9:
                return month
            else:
                print("Pregnancy months should be between 1 to 9")
        except ValueError:
            print("Pease enter Valid Month")

# Get Name without errors
def get_valid_name():
    while True:
        name = input("Enter Mother full name: ")
        name = name.strip()
        if name == "":
            print("Name Field can not be empty")   
        elif not name.replace(" ", "").isalpha():
            print("Name should contain only letters")
        else:
            return name

#  Get valid Phone number from user
def get_valid_phone_number():
    phone_num = input("Enter Valid telephone number : ")
    phone_num = phone_num.strip()
    
    if phone_num == "":
        print("Telephone number can not be empty")
    
    elif not phone_num.isdigit():
        print("Only digits are allowed as valid entries")
    
    elif len(phone_num)!= 10:
        print("Phone number should be only 10 digits")
    elif not phone_num.startswith("0"):
        print("Your telephone number MUST start with a zero")
    else:
        return phone_num
    
    
    
# function to register a new mother in the MamaCare Database
mothers = []

def register_mother():
    print("\n **** Mother Registration Official Portal****")
    
    name = get_valid_name()
    age =  get_valid_age()
    phone = get_valid_phone_number()
    email = input("Enter Mother's email address: ")
    pregnancy_month = get_valid_pregnancy_month()
    
    mother = {
        "name": name,
        "age": age,
        "phone": phone,
        "email": email,
        "pregnancy_month": pregnancy_month
    }
    print(f"{name} has been registered Successfully")
    return mother


# Display the registered mother's information
def view_mother_profile(mother):
    print("============================")
    print("----MOTHER PROFILE ---")
    print("============================")

    print("Name:", mother["name"])
    print("Age:", mother["age"])
    print("Phone:", mother["phone"])
    print("Email:", mother["email"])
    print("Pregnancy Month:", mother["pregnancy_month"])


def main_menu():
    global mother_record

    running = True

    while running:
        print("\nPlease select an option from the Main Menu")
        print("1. Register Mother")
        print("2. View Mother Profile")
        print("3. Exit Application")

        choice = input("Enter your choice: ")

        if choice == "1":
            mother_record = register_mother()
            mothers.append(mother_record)

        elif choice == "2":
            if len(mothers) > 0:
                print("Welcome to the Registered Mother Page.")

                for index, mother in enumerate(mothers):
                    print(index + 1, ": " +  mother["name"])

                selection = int(input("Select Mother's number: "))
                if 1 <= selection <= len(mothers):
                    view_mother_profile(mothers[selection - 1])
                else:
                    print("Invalid Record, Please try Again")
            else:
                print("No Mother Record has been Found, Please Try Again!")

        elif choice == "3":
            print("\nThank you for using MamaCare.")
            print("\n See You Soon")
            running = False

        else:
            print("\nInvalid choice. Please try again.")


main_menu()
