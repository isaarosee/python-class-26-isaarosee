# Starting file for LAB 9
# Include your course number, student first and last name, and date in the comment header
# cs31 Isabella Garcia 12/10/26
def main():
    full_name = get_full_name()
    print()
    
    password = get_password()
    print()
    email = get_email()
    print()
    phone = get_phone()
    print()
    first_name = get_first_name(full_name)   
    print()
    print(f"Hi {first_name}, thanks for creating an account.")             
    print("We'll text you your confirmation code to this number: " + phone)
    
def get_email():
    while True:
        email = input("Enter an email address: ").strip()
        #get index of @ character
        #returns -1 if not found, returns index if found
        find_at = email.find("@")
        find_dot = email.find(".", find_at)
        #check to make sure both were found
        if find_at == -1 or find_dot == -1:
            print("Please enter a valid email address.")
        else:
           return email 

def get_phone():
    while True:
        phone = input("Enter your phone number: ").strip()
        for char in " -().":
            phone = phone.replace(char, "")
        if len(phone) != 10 or phone.isdigit() == False:
            print("Please enter a 10-digit phone number.")
        else:
            #012 345 6789
            phone = phone[0:3] + "." + phone[3:6] + "." + phone[6:]
            return phone    
        


def get_full_name():
    while True:
        name = input("Enter full name:       ").strip()
        if " " in name:
            return name
        else:
            print("You must enter your full name.")
    
def get_first_name(full_name):
    index1 = full_name.find(" ")
    first_name = full_name[:index1]
    return first_name
    
def get_password():
    while True:
        digit = False
        cap_letter = False
        password = input("Enter password:        ").strip()
        for char in password:
            if char.isdigit():
                digit = True
            elif char.isupper():
                cap_letter = True
        if digit == False or cap_letter == False or len(password) < 8:
            print(f"Password must be 8 characters or more \n"
                  f"with at least one digit and one uppercase letter.")
        else:
            return password
        
if __name__ == "__main__":
    main()
