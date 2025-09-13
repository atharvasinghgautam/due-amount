#ma'am I am running this but in the end it is giving output  None for some reason otherwise the program is alright
bill=int(input("Enter your bill amount: ")) 
amount_payed=int(input("Enter your payed amount: "))
def due_amount(due_amount):
    print("Your due amount is: ",bill-amount_payed)
print(due_amount(due_amount))