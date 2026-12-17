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
            
        

# function to register a new mother in the MamaCare Database
mothers = []

def register_mother():
    print("\n **** Mother Registration Official Portal****")
    
    name = input("Enter Mother's full name :" )
    age =  get_valid_age()
    phone = int(input("Enter Mother's telephone number: " ))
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
