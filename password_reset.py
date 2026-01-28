new_password=input("enter the new password\n")
confirm_password=input("enter the password to confirm\n")
if new_password==confirm_password:
    print("password cahnged successfull")
else:   
    if new_password.casefold()==confirm_password.casefold():   #if Admin123   adimn123   A!=a so convet lower and check a==a so telling the you have entered correct but case not matching
        print("Please Check the case filed and try again")
    else:
        print("Doesn't Match")
