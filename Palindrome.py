String=input("Enter the string to find the palindrome")
lower=String.casefold().replace(" ","") # Converting into lower and removing the space because some sentence will be there if no space means reverse also same will come 
reverse=lower[::-1]
if(reverse==lower):
    print("It is a palindrome")
    print(String)
else:  #we are converting into palindrome how means orginal string + reverse string = now reverse it will be palindrome
    print("it is not a palindrom we are converting")
    palindrome=lower+reverse
    print(palindrome)
    
