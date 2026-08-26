#with_pet= True
#print(not(with_pet))

#age = int(input("Enter your age: "))
#if age > 18:
#    print("Go to the party")
#else:
#    print("Go to home") 
#degree=float(input("Enter your degree: ")) 
#if degree >= 90:
#    print("A")
#elif degree >= 80:
#    print("B") 
#elif degree >= 70:
#    print("C")
#elif degree >= 60:
#    print("D")
#else:
#    print("F")  
#is_weekend=input("Is it the week end:(yes/no): ") .lower()
#is_good_weather=input("Is it the good weather:(yes/no): ") .lower()
#if is_weekend=="yes" and is_good_weather=="yes":
#    print("Go to a picnic") 
#elif is_weekend=="yes" and is_good_weather=="no":
#    print("Stay home and relax")  
#elif is_weekend=="no" and is_good_weather=="yes":
#    print("Go a walk after work") 
#elif is_weekend=="no" and is_good_weather=="no":
#    print("Work from home")
#else:
#    print("I can not answer you") 


user = input("Enter your age and your country (18,KSA) : ")
str_age,country=user.split(",")
int_age=int(str_age)

if int_age==18 and country=="KSA":
    print("You can vote in KSA")
elif int_age==18 and country!="KSA":
    print("You can vote, but not in KSA")
else:
    print("You can not vote")
