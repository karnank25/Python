''' Anagrams means if i give one sentence means i can able to create one more word on that 
eg: decimal - medical
    the eyes - they see '''
s1=input("enter the string")
s2=input("enter the string")
s1=s1.casefold()
s2=s2.casefold()
for x in s1:  #storing the s1 value into x
    if x.isalpha(): #checking it is aplha or no 
        if s1.count(x)!=s2.count(x):   #checking the count of s1 and s2
            print("it is not a alagrams")
            break
else:
    print("it is anagram")









