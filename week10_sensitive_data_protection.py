# ---------------------------------------
# Week 10: Sensitive Data Protection
# Module: COM4103 Software Development
# ---------------------------------------

print("=== Hospital Secure Patient System ===")

# -------- Login Section --------

correct_username = "drSmith"
correct_password = "Cardiology123"

staff_identity = "drSmith@hospital.nhs"
staff_role = "doctor"
staff_department = "cardiology"

attempts = 3
authenticated = False

while attempts > 0:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("Login successful.\n")
        authenticated = True
        break
    else:
        attempts -= 1
        print("Incorrect login. Attempts left:", attempts)

if not authenticated:
    print("Access denied. System locked.")
    exit()

# -------- Variables --------

patient_data = ""
encrypted_data = ""
data_owner = ""
signature = 0

# -------- Main Menu --------

while True:
    print("\n=== Main Menu ===")
    print("1. Enter patient details")
    print("2. Encrypt patient data")
    print("3. Decrypt patient data")
    print("4. Convert data to number formats")
    print("5. Show staff identity & permissions")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")

    # -------- Option 1: Enter Patient Data --------
    if choice == "1":
        name = input("Full name: ")
        dob = input("Date of birth (YYYY-MM-DD): ")
        place = input("Place of birth: ")
        country = input("Country of birth: ")
        address = input("Full address: ")

        patient_data = (
            "Name: " + name + ", DOB: " + dob +
            ", Place: " + place + ", Country: " + country +
            ", Address: " + address
        )

        print("Patient data stored.")

    # -------- Option 2: Encrypt Data --------
    elif choice == "2":
        if patient_data == "":
            print("No patient data to encrypt.")
        else:
            encrypted_data = ""
            signature = 0

            for char in patient_data:
                encrypted_char = chr(ord(char) + 3)
                encrypted_data += encrypted_char
                signature += ord(encrypted_char)

            data_owner = staff_identity
            print("Patient data encrypted successfully.")

    # -------- Option 3: Decrypt Data --------
    elif choice == "3":
        if encrypted_data == "":
            print("No encrypted data available.")
        elif staff_identity != data_owner:
            print("Access denied: identity mismatch.")
        elif staff_role not in ["doctor", "nurse"]:
            print("Access denied: insufficient role.")
        else:
            # Signature check
            check_signature = 0
            for char in encrypted_data:
                check_signature += ord(char)

            if check_signature != signature:
                print("Warning: data integrity check failed.")
            else:
                print("Data integrity check passed.")

            decrypted_data = ""
            for char in encrypted_data:
                decrypted_data += chr(ord(char) - 3)

            print("\nDecrypted Patient Data:")
            print(decrypted_data)

    # -------- Option 4: Number Conversions --------
    elif choice == "4":
        if encrypted_data == "":
            print("No data available for conversion.")
        elif staff_role != "admin":
            print("Only admin staff can perform conversions.")
        else:
            print("\nCharacter conversions:")
            for char in encrypted_data:
                value = ord(char)
                print(
                    char,
                    "-> Bin:", bin(value),
                    "Dec:", value,
                    "Oct:", oct(value),
                    "Hex:", hex(value)
                )

    # -------- Option 5: Staff Info --------
    elif choice == "5":
        print("\nStaff Identity:", staff_identity)
        print("Role:", staff_role)
        print("Department:", staff_department)

    # -------- Option 6: Exit --------
    elif choice == "6":
        print("Exiting system. Goodbye.")
        break

    else:
        print("Invalid option. Please choose 1-6.")
