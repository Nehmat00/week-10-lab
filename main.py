#declared variables
UserName = "drSmith"
Password = "Cardiology123"
Email = "drSmith@hospital.nhs"
Roles = ["doctor", "nurse", "admin"]
Departments = ["cardiology", "radiology", "reception"]
p_fields = ["PatientName", "DOB", "POB", "ADDR", "COB",] #all patient fields
StaffRole = "doctor"
StaffDepartment = "cardiology"

loginAttempts= 3
#login set to false initially for validation
login = False

#mock database
PatientRecords = [
    {"id": 2, "PatientName": "zack", "DOB": "02132004", "POB": "02132004",
     "ADDR": "berry-Avenue-26", "COB": "Brazil",
     "EncryptedBy": "nurseJones", "Department": "radiology"}
]

#encrypted data already in database
for patient in PatientRecords:
    signature = 0 #signature value set to zero
    for field in p_fields:
        encrypted = ""
        #every field in patient record
        for char in patient[field]:
            encrypted += chr(ord(char)+3)
            #shift by 3
        patient[field] = encrypted
        for char in encrypted:
            signature += ord(char) #adds to signature value
    patient["Signature"] = signature #sets signature value
    patient["Encrypted"] = True


#login validation
while loginAttempts > 0 and login == False:
    StaffName = input("Enter your staff name: ")
    StaffPassword = input("Enter your staff password: ")
    if StaffName == UserName and Password == StaffPassword:
        login = True
        print("Welcome")
    else:
        #login attempts decreases
        loginAttempts -= 1
        print("Username or password is incorrect please try again")
    #limited amount of attempts
    if not login and loginAttempts == 0:
        print("Too many attempts exiting")
        exit() #exit loop
login = True #if successfully logged in
while login:
    print("--- Hospital Menu ---")
    print("1: Enter patient details")
    print("2: Encrypt patient data")
    print("3: Decrypt patient data")
    print("4: Convert patient data (binary / decimal / octal / hexadecimal)")
    print("5: Show current staff identity and permissions")
    print("6: Exit system")
    choice = input("Choose an option: ")

    if choice == "1":
        # Enter patient details which are added to the database checks role first
        if StaffRole == "doctor" or StaffRole == "nurse":
            PatientName = input("Enter the patients name:")
            DOB = input("Enter patients date of birth  eg. in DMY format eg 21032008:")
            POB = input("Enter the patients place of birth:")
            COB = input("Enter the patients country of birth:")
            PatientAddr = input("Enter the patients address: ")

            # Creates new patient with inputs
            new_patient = {
                "id": len(PatientRecords) + 1, #adds 1 to length of list for unique id
                "PatientName": PatientName,
                "DOB": DOB,
                "POB": POB,
                "COB": COB,
                "ADDR": PatientAddr,
                "Encrypted": False #initially not encrypted
            }
            PatientRecords.append(new_patient)
            print("Patient added (not yet encrypted)")
        else:
            print("You do not have permission to enter patient data") #permission check


    elif choice == "2":
        if StaffRole == "doctor" or StaffRole == "nurse":
            count = 0
            for patient in PatientRecords:
                if patient["Encrypted"] == False: #checks if encrypted
                    signature = 0 #not encrypted so signature is zero
                    for field in p_fields:
                        encrypted = ""
                        for char in patient[field]:
                            encrypted += chr(ord(char) + 3)
                            # shift by 3
                        patient[field] = encrypted
                        for char in encrypted:
                            signature += ord(char)
                    patient["Signature"] = signature #prints signature value
                    patient["Encrypted"] = True #sets encrypted to true
                    patient["EncryptedBy"] = StaffName
                    patient["Department"] = StaffDepartment
                    count += 1
                    #count is the amount of records encrypted by a certain staff
            print(count, "records encrypted by", StaffName)
        else:
            print("You do not have permission to encrypt")

    elif choice == "3":
        for patient in PatientRecords:
            print("ID:", patient["id"])
            if patient["Encrypted"] == False:
                print("Record not encrypted")
            elif patient["EncryptedBy"] != StaffName:
                print("access denied")
            elif StaffRole == "doctor" or StaffRole == "nurse" or (StaffDepartment == "cardiology"):
                    SignatureCheck = 0
                    for field in p_fields:
                        for char in patient[field]:
                            SignatureCheck += ord(char)

                    if SignatureCheck == patient["Signature"]: #checks signature match
                        # checks data is valid to allow decryption
                        print("integrity check passed")
                        for field in p_fields:
                            decrypted = ""
                            for char in patient[field]:
                                decrypted += chr(ord(char) - 3)
                                # shift back by 3
                            print(field + ":", decrypted)
                        print("Decrypted by:", StaffName)
                    else:
                        #if signature value does not match
                        print("Record may have been altered")
            else:
                print("you do not have enough permission to decrypt")


    elif choice == "4":
        if StaffRole == "doctor" or StaffRole == "admin":
            version = input("Convert 1: encrypted record or 2: decrypted record? ")
            for patient in PatientRecords:
                print("ID:", patient["id"])
                if patient["Encrypted"] == False:  #checks if record is encrypted
                    print("Record not encrypted")
                    #checks correct staff encrypted record for decryption
                elif version == "2" and patient["EncryptedBy"] != StaffName:
                    print("Access denied. Encrypted by:", patient["EncryptedBy"])
                elif version == "1" or version == "2":
                    for field in p_fields:
                        text = ""
                        for char in patient[field]:
                            if version == "2":
                                #shift back 3
                                text += chr(ord(char) - 3)
                            else:
                                text += char
                            #different types of values
                        decimal_text = ""
                        binary_text = ""
                        octal_text = ""
                        hex_text = ""
                        for char in text:
                            value = ord(char)
                            decimal_text += str(value) + " "  #converts to decimal
                            binary_text += bin(value) + " "  #converts to binary
                            octal_text += oct(value) + " " #converts to octal
                            hex_text += hex(value) + " "  #converts to hex
                        print(field + ":")
                        #prints results
                        print("  Decimal: ", decimal_text)
                        print("  Binary: ", binary_text)
                        print("  Octal: ", octal_text)
                        print("  Hex: ", hex_text)
                else:
                    print("invalid choice")
        else:
            print("you do not have enough permission to convert patient data")






    elif choice == "5":
        #shows current staff details
        print("StaffName", StaffName)
        print("Email", Email)
        print("Role", StaffRole)
        print("StaffDepartment", StaffDepartment)
        if StaffRole == "doctor" or StaffRole == "nurse":
            print("You can enter encrypt or decrypt patient data") #prints permissions
        if StaffRole == "doctor" or StaffRole == "admin":
            print("You can convert patient data")
        if StaffRole == "admin": #role check
            print("audit logs") #prints logs
            for patient in PatientRecords:
                if patient["Encrypted"] == True:  #details of data encryption
                 print(patient["id"], "Encrypted by:", patient["EncryptedBy"], "PatientDepartment", patient["Department"])




    elif choice == "6":
        print("Goodbye")
        running = False

    else:
        print("Invalid option, please choose 1 to 6")






