# Boolean and NOT operator
with_pet = True
print(not with_pet)


# Check age
age = int(input("Enter your age: "))

if age > 18:
    print("Go to the party")
else:
    print("Go home")


# Grade calculator
degree = float(input("Enter your degree: "))

if degree >= 90:
    print("A")
elif degree >= 80:
    print("B")
elif degree >= 70:
    print("C")
elif degree >= 60:
    print("D")
else:
    print("F")


# Check weekend and weather
is_weekend = input("Is it the weekend? (yes/no): ").lower()
is_good_weather = input("Is the weather good? (yes/no): ").lower()

if is_weekend == "yes" and is_good_weather == "yes":
    print("Go to a picnic")
elif is_weekend == "yes" and is_good_weather == "no":
    print("Stay home and relax")
elif is_weekend == "no" and is_good_weather == "yes":
    print("Go for a walk after work")
elif is_weekend == "no" and is_good_weather == "no":
    print("Work from home")
else:
    print("I cannot answer you")


# Check voting eligibility
user = input("Enter your age and country (18,KSA): ")

str_age, country = user.split(",")
int_age = int(str_age)

if int_age == 18 and country == "KSA":
    print("You can vote in KSA")
elif int_age == 18 and country != "KSA":
    print("You can vote, but not in KSA")
else:
    print("You cannot vote")
