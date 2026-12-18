# MamaCare Connect
# Maternal Health Education and Care-Support Application

from datetime import datetime, date
import json
# ==================================================================
def display_welcome():
    print("===================================")
    print("  Welcome to MamaCare-Connect  ")
    print("===================================")
    print("Maternal Health Education and Care Support")
    print()

display_welcome()

# ====================================================================
# Get Valid Age from the user and catch invalid inputs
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


# ======================================================================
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

# =========================================================================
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

# =================================================================================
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

# ===============================================================================
# Get Valid Email Address from the User and Sanitize it
def get_valid_email():
    while True:
        email_id = input("Enter valid Email address: ")
        email_id = email_id.strip()
        if email_id == "":
            print("Email Address Field Cannot be Empty")
        elif not email_id.endswith("@gmail.com"):
            print("Email Address must end with @gmail.com")
        elif not email_id.replace("@gmail.com", "").isalnum():
            print("Email Address must contain only letters and numbers before @gmail.com")
        else:
            return email_id

# ===========================================================
# function to register a new mother in the MamaCare Memory
# ===========================================================
mothers = []

def register_mother():
    print("\n **** Mother Registration Official Portal****")
    
    name = get_valid_name()
    age =  get_valid_age()
    phone = get_valid_phone_number()
    email = get_valid_email()
    pregnancy_month = get_valid_pregnancy_month()
    
    mother = {
        "name": name,
        "age": age,
        "phone": phone,
        "email": email,
        "pregnancy_month": pregnancy_month,
        "appointments": []
    }
    print(f"{name} has been registered Successfully")
    return mother

#=========================================================================================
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
    
    view_appointment_history(mother)

# ======================================================================
# Lets us Search Mother by Phone
def search_mother():
    print("\n ****SEARCH MOTHER****")
# Check if there is a registered mother yet in the mothers arrays
    if len(mothers) == 0:
        print("No Mother Record Found")
        return
        
    search = get_valid_phone_number()
    # loop through the Mothers array to get a list of registered mothers
    for mother in mothers:
        
        if mother["phone"] == search:
            print("\n ----Mother Record Found----")
            view_mother_profile(mother)
            return
        else:
            print("No mother found with that phone number.")

# ================================================
# Scheduling a Mother's Antenatal Appointment 
# ================================================
def schedule_appointment():
    print("\n Mother Antenatal Appointment schedule ")
    search_phone = get_valid_phone_number()
    for mother in mothers:
        if mother["phone"] == search_phone:
            while True:
                try:
                    appointment_text = input("Enter appointment date (YYYY-MM-DD: )")
                    appointment_date = datetime.strptime(appointment_text, "%Y-%m-%d").date()
                    if appointment_date < date.today():
                        print("Appointment date can not be in the past, Try again")
                    else:
                        mother["appointments"].append(appointment_date.isoformat())
                        save_mother_record()
                        print("Appointment date set successfully")
                        return
                except ValueError:
                    print("Invalid date. Use YYYY-MM-DD.")
                return
    print("No mother found with that phone number.")


# =================================================
# View a mother's appointment history
# =================================================
def view_appointment_history(mother):

    print("\n--- ANTENATAL APPOINTMENT HISTORY ---")

    appointments = mother.get("appointments", [])

    if len(appointments) == 0:
        print("No appointments have been recorded.")
        return

    today = date.today()

    sorted_appointments = sorted(appointments)

    for appointment in sorted_appointments:

        appointment_date = date.fromisoformat(appointment)

        if appointment_date < today:
            print(appointment, "- Previous appointment")

        elif appointment_date == today:
            print(appointment, "- Appointment is due today!")

        else:
            days_remaining = (appointment_date - today).days

            print(
                appointment,
                "- Upcoming appointment:",
                days_remaining,
                "days remaining"
            )
            
                        
# =====================================
# MATERNAL HEALTH EDUCATION LIBRARY
# =====================================

education_topics = {

    "1": "Nutrition During Pregnancy",

    "2": "Healthy Sleeping and Resting",

    "3": "Importance of Antenatal Care",

    "4": "Preparing for Childbirth",

    "5": "Breastfeeding Education",

    "6": "Postnatal Care"

}


education_content = {

    "1": """
Good nutrition supports the health of both mother and baby.

Educational tips:
- Eat a variety of nutritious foods.
- Include fruits and vegetables in your meals.
- Eat protein-rich foods such as beans, eggs and fish.
- Drink sufficient clean water.
- Follow your healthcare provider's advice about supplements.

Seek guidance from your healthcare provider about
your individual nutritional needs.
""",

    "2": """
Rest is important during pregnancy.

Educational tips:
- Get adequate sleep and rest.
- Use pillows to support your body where comfortable.
- Avoid remaining in one position for too long.
- Ask your healthcare provider about comfortable
  and recommended sleeping positions.

Seek medical advice if you experience unusual
pain or difficulty breathing.
""",

    "3": """
Antenatal care helps monitor the health of the mother
and developing baby.

During antenatal visits, healthcare workers may:
- Monitor blood pressure.
- Check the mother's general health.
- Perform recommended laboratory tests.
- Monitor the baby's growth.
- Provide health education.
- Identify concerns requiring further assessment.

Attend appointments as advised by your healthcare provider.
""",

    "4": """
Preparing for childbirth helps mothers and families
plan for delivery.

Preparation may include:
- Discussing a birth plan with healthcare workers.
- Identifying where to seek maternity services.
- Planning transport to the health facility.
- Preparing essential delivery supplies.
- Understanding warning signs that require urgent care.

Discuss your delivery plans with your healthcare provider.
""",

    "5": """
Breastfeeding provides important nutrition for babies.

Educational tips:
- Seek support with positioning and attachment.
- Ask healthcare workers about exclusive breastfeeding.
- Learn how to recognise effective feeding.
- Seek assistance if breastfeeding is painful
or you experience difficulties.

A healthcare worker can help address breastfeeding concerns.
""",

    "6": """
Postnatal care supports the health of the mother
and baby after childbirth.

Important areas include:
- Attending recommended postnatal appointments.
- Maintaining personal hygiene.
- Eating nutritious foods.
- Learning about newborn care.
- Discussing family planning options.
- Seeking medical attention for concerning symptoms.

Both mother and baby need appropriate follow-up care.
"""

}
# ==========================================
# Display maternal health education library
# ==========================================
def health_education_library():

    while True:

        print("\n===== MATERNAL HEALTH EDUCATION =====")

        for number, topic in education_topics.items():

            print(number + ". " + topic)

        print("7. Return to Main Menu")

        choice = input("Select an educational topic: ")

        if choice in education_content:

            print("\n---", education_topics[choice], "---")

            print(education_content[choice])

        elif choice == "7":

            return

        else:

            print("Invalid selection. Please try again.")       

                        
# ====================================================
# Using JSON object to save a Mother Record Permanently
# ====================================================
def save_mother_record():
    with open("mothers.json", "w", encoding="utf-8") as file:
        json.dump(mothers, file, indent=4)
    print("Mother records saved successfully!")
        

# ===========================================
# Load the Saved JSON object Mother Record
# ===========================================

def load_saved_mother():
    global mothers
    try:
        with open("mothers.json", "r", encoding="utf-8") as file:
            mothers = json.load(file)
        print("Mother Record loaded Successfully")
    except FileNotFoundError:
        mothers =[]
        print("No existing records Found. Starting a new database")


# ====================================
# Let us define Main Menu
# ====================================
def main_menu():
    global mother_record

    running = True

    while running:
        print("\nPlease select an option from the Main Menu")
        print("1. Register Mother")
        print("2. View Mother Profile")
        print("3. Search Mother")
        print("4. Schedule Antenatal Appointment")
        print("5. Maternal Health Education")
        print("6. Exit MamaCare-Connect Application")

        choice = input("Enter your choice: ")

        if choice == "1":
            mother_record = register_mother()
            mothers.append(mother_record)
            save_mother_record()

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
            search_mother()
        elif choice == "4":
            schedule_appointment()
        elif choice == "5":
            health_education_library()
        elif choice == "6":
            print("\nThank you for using MamaCare.")
            print("\n See You Soon")
            running = False

        else:
            print("\nInvalid choice. Please try again.")

load_saved_mother()
main_menu()
