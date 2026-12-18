# MamaCare-Connect

### A Maternal Health Education and Antenatal Visit Management System

**Project Type:** Python Software Development Project  
**Developer:** Richard Baluku  
**Technology:** Python  
**Project Status:** Version 1.0 — Initial Working Prototype

## 1. Project Overview

MamaCare Connect is a maternal health education and care-support application designed to explore how digital technology can improve access to maternal health information and support continuity of care, particularly for women in rural communities of Uganda.

The project explores how a digital application can help organise maternal records, manage antenatal appointments, provide essential maternal health education, and support continuity of care.

The initial version is a Python-based console application developed to demonstrate practical programming, data management, input validation, file handling, and software development skills.

## 2. Problem Statement

Women in rural communities may experience challenges accessing timely maternal health information, remembering antenatal appointments, and maintaining continuity of care between clinic visits.

Healthcare facilities provide essential services, including maternal health education, antenatal investigations, ultrasound examinations, maternal monitoring, and postnatal care.

MamaCare Connect explores how a digital application could complement these services by improving access to educational information, appointment organization, and maternal record management.

## 3. Project Objectives

The project aims to:

- Provide accessible maternal health education.
- Help mothers organize and track antenatal appointments.
- Maintain organized maternal registration records.
- Provide educational information for the postnatal period.
- Establish a foundation for future multilingual support.
- Explore how digital technology can contribute to improved maternal healthcare access.

## 4. Intended Users

**Mothers**

- Access maternal health educational information.
- Have their basic maternal records organized.
- View their antenatal appointment information.

**Healthcare Workers**

The long-term system is intended to support authorized healthcare workers in registering mothers, documenting visits, recording verified maternal health information, and organizing follow-up activities.

These healthcare-worker functions are part of the future development vision and are not yet implemented in Version 1.0.

## 5. Implemented Features — Version 1.0

The current working prototype includes:

- **Mother Registration:** Register multiple mothers and capture basic maternal information.
- **Input Validation:** Validate names, ages, phone numbers, and pregnancy months.
- **Maternal Profiles:** Display individual maternal records.
- **Mother Search:** Find registered mothers using their phone numbers.
- **Antenatal Appointment Scheduling:** Schedule appointments for registered mothers.
- **Appointment History:** View previous and upcoming appointments, including the number of days remaining.
- **Maternal Health Education Library:** Access educational information covering:
  - Nutrition during pregnancy.
  - Healthy sleeping and resting.
  - Importance of antenatal care.
  - Preparing for childbirth.
  - Breastfeeding education.
  - Postnatal care.
- **Persistent Data Storage:** Save and retrieve maternal records and appointment information using JSON, allowing data to remain available between application sessions.

## 6. Technology and Learning Objectives

The initial prototype was developed using Python.

The project demonstrates practical application of:

- Variables and data types.
- User input and output.
- Conditional statements.
- Loops and iteration.
- Functions and reusable code.
- Lists and dictionaries.
- Input validation and exception handling.
- File handling.
- JSON data serialization and deserialization.
- Date handling using Python's datetime module.
- Basic data persistence.

## 7. Project Structure

MamaCare-Connect/
│
├── main.py
├── mothers.json
├── README.md
└── .gitignore


**File descriptions:**

- `main.py` — Contains the Python application and its functionality.
- `mothers.json` — Stores maternal records and appointment information. It is created and updated by the application when data is saved.
- `README.md` — Provides project documentation.
- `.gitignore` — Specifies files Git should exclude from version control.

## 8. How to Run the Application

### Prerequisites

- Python 3 installed.
- Git installed.
- A code editor such as Visual Studio Code.

### Installation

Clone the repository:
git clone https://github.com/Tooro-byte/MamaCare-Connect.git

Navigate into the project directory:
cd MamaCare-Connect

Run the application:

python main.py
Depending on your system, you may need to use:

python3 main.py


## 9. Future Development

Potential future improvements include:

- A smartphone-friendly user interface.
- Local-language educational content.
- Audio-based maternal health education.
- Secure user authentication and role-based access.
- Separate interfaces for mothers and authorized healthcare workers.
- Healthcare-worker visit documentation.
- Database integration.
- Appointment notifications and reminders.
- Expanded maternal and postnatal education.
- Maternal health data analysis using Python.
- Responsible AI/ML research using ethically sourced and appropriately protected data.

## 10. Safety, Privacy and Limitations

MamaCare Connect Version 1.0 is an educational and administrative support prototype. It is not a diagnostic system and does not replace healthcare professionals, laboratory investigations, ultrasound examinations, or clinical decisions.

The current prototype uses JSON files for local data storage. This approach is appropriate for demonstrating basic data persistence but does not provide the security required for confidential patient records.

Only fictional demonstration data should be used when testing this version.

Any future implementation involving actual maternal health information will require appropriate permissions, informed consent, privacy and security safeguards, healthcare professional involvement, and relevant ethical and regulatory approvals.

All maternal health educational content should be reviewed by qualified healthcare professionals before real-world deployment.

## 11. Project Vision and Social Impact

The long-term vision is to explore how accessible digital technology, data science, and responsible artificial intelligence can contribute to improved maternal health education and continuity of care in under served communities.

MamaCare Connect is an exploration of how practical software development can address real community needs and potentially complement existing maternal healthcare services.

## 12. Project Development Approach.

Development takes place in stages, beginning with a basic Python application and gradually introducing more advanced software development concepts.

The project is documented and maintained through GitHub to demonstrate practical programming skills, consistent development progress, problem-solving ability, and professional software development practices.

---

**MamaCare Connect — Exploring technology for better maternal health education and continuity of care.**
