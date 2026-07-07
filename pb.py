phonebook  = {}

#################################33
def checkNum(num):
    digits = 0
    while num:
        digits+=1
        num//=10
    
    return digits == 10
####################################    
def addContact(num,name):
    if(checkNum(num) == False or name.strip() == ""):
        print("Enter a valid name and number")
        return
    if num in phonebook:
        print("Contact already exists, use the update option")
    else: 
        phonebook[num] = name
        print("Contact added successfully")    
##################################         
def searchBynum(num):
    if checkNum(num) == False: 
        print("Enter a valid number")
        return
    if num in phonebook:
      print(num, phonebook[num])
    else:
      print("Contact not found")
##############################################    
def updateContact(num,name):
    if(checkNum(num) == False or name.strip() ==""):
        print("Enter a valid name and number")
        return
    phonebook[num] = name
    print("Contact has been updated successfully")
########################################3
def deleteContact(num):
    phonebook.pop(num,None)
    print("Contact Deleted")
    return
def viewAllContact():
    for num,name in phonebook.items():
        print(num," ",name)

################################################


while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View All Contacts")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        num = int(input("Enter phone number: "))
        name = input("Enter name: ")
        addContact(num, name)

    elif choice == 2:
        num = int(input("Enter phone number: "))
        searchBynum(num)

    elif choice == 3:
        num = int(input("Enter phone number: "))
        name = input("Enter new name: ")
        updateContact(num, name)

    elif choice == 4:
        num = int(input("Enter phone number: "))
        deleteContact(num)

    elif choice == 5:
        viewAllContact()

    elif choice == 6:
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
            

    
    