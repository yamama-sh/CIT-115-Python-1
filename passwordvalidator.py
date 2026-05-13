def main():
     sNameYS= input("Enter full name:")
       
     parts = sNameYS.split()
     sInitialsYS= parts[0][0] + parts[1][0]
     

     while True:
       sPasswordYS = input("Enter new password:").strip()
       bValid= True
       if len(sPasswordYS) < 8 or len(sPasswordYS) > 12:
           print ("password must be between 8 and 12 characters")
           bValid= False
       
       if sPasswordYS.lower().startswith("pass"):
           print("password can't start with pass")
           bValid = False
       hasUpper = False
       for ch in sPasswordYS:
         if ch.isupper():
             hasUpper = True 
             if not hasUpper:
                 print ("password must contain at least 1 uppercase letter")
                 bValid = False
         
         hasLower = False
       for ch in sPasswordYS:
         if ch.islower():
             hasLower = True 
             if not hasLower:
                 print ("password must contain at least 1 lowercase letter")
                 bValid = False
         
         hasDigit = False
         for ch in sPasswordYS:
           if ch.isdigit():
             hasDigit = True
             if not hasDigit:
                print ("password must contain at least 1 number")
                bValid = False
         
         hasSpecial = False
         for ch in sPasswordYS:
           if ch in "!@&$%^":
             hasSpecial = True
             if not hasSpecial:
                 print ("password must contain at least 1 special characters!@&%^@")
                 bValid = False
           
           for ch in sPasswordYS:
               count = sPasswordYS.lower().count(ch.lower())
               if count > 1:
                   print("These characters appear more than once:")
                   print(ch, ":" , count, "times")
                   bValid = False
               break
               if bValid:
                  print("password is valid and OK to use.")
                  break
main()

#Reflection: 

I liked this assignment because it helped me understand how to check passwords and use string functions in Python.

I struggled with checking repeated characters and making sure all conditions worked together correctly.

2 things I learned in this assignment:
1. How to use string methods like isupper(), islower(), and count().
2. How to validate user input using loops and conditions.
        
