total=0
print("== Expense tracker==")
print("enter your expense one by one . Type 'quit' to stop")

while True :
    user_input =input("enter expense amount : ")

    if user_input=="quit":
        break

    try:
        expense=int(user_input)
        total+=expense
        print(f"Added ${expense}.Running total:${total}\n")

    except ValueError:
        print("Invaid Data . Please enter a valid number") 
           
print(f"\nfinal Total: ${total}")        