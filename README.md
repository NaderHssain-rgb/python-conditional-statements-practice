# Python Conditional Statements & User Input

This project contains simple Python examples for practicing **Boolean values, conditional statements, user input, comparison operators, logical operators, and type conversion**.

## 📌 Topics Covered

* Boolean values (`True` / `False`)
* `not` operator
* `if / else` statements
* `if / elif / else` statements
* Comparison operators
* Logical operators (`and`)
* String methods (`.lower()`)
* `input()`
* `split()`
* Type conversion (`int()` / `float()`)
* Working with user input

## 🧩 Examples

### 1. Boolean & `not`

```python
with_pet = True
print(not(with_pet))
```

This example demonstrates how the `not` operator reverses a Boolean value.

---

### 2. Age Check

```python
age = int(input("Enter your age: "))

if age > 18:
    print("Go to the party")
else:
    print("Go to home")
```

This example checks the user's age and prints a different message depending on the result.

---

### 3. Grade Calculator

```python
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
```

This example uses `if`, `elif`, and `else` to determine a student's grade based on their degree.

| Degree       | Grade |
| ------------ | ----- |
| 90 - 100     | A     |
| 80 - 89      | B     |
| 70 - 79      | C     |
| 60 - 69      | D     |
| Less than 60 | F     |

---

### 4. Weekend & Weather Decision

```python
is_weekend = input("Is it the week end:(yes/no): ").lower()
is_good_weather = input("Is it the good weather:(yes/no): ").lower()

if is_weekend == "yes" and is_good_weather == "yes":
    print("Go to a picnic")
elif is_weekend == "yes" and is_good_weather == "no":
    print("Stay home and relax")
elif is_weekend == "no" and is_good_weather == "yes":
    print("Go a walk after work")
elif is_weekend == "no" and is_good_weather == "no":
    print("Work from home")
else:
    print("I can not answer you")
```

This example demonstrates how to use the `and` logical operator with multiple conditions.

The program makes a decision based on:

* Whether it is the weekend.
* Whether the weather is good.

---

### 5. Voting Eligibility by Age & Country

```python
user = input("Enter your age and your country (18,KSA) : ")

str_age, country = user.split(",")
int_age = int(str_age)

if int_age == 18 and country == "KSA":
    print("You can vote in KSA")
elif int_age == 18 and country != "KSA":
    print("You can vote, but not in KSA")
else:
    print("You can not vote")
```

This example demonstrates how to:

* Receive multiple values from the user.
* Use `split()` to separate values.
* Convert a string into an integer using `int()`.
* Compare values using `==` and `!=`.
* Combine conditions using `and`.

### Example Input

```text
18,KSA
```

### Example Output

```text
You can vote in KSA
```

Another example:

```text
18,Egypt
```

Output:

```text
You can vote, but not in KSA
```

## 🚀 How to Run

1. Make sure Python is installed on your computer.
2. Download or clone this repository.
3. Open the project folder in your code editor.
4. Run the Python file.

For example:

```bash
python filename.py
```

## 🎯 Purpose

The purpose of this project is to practice the basics of **Python conditional statements and user input** through simple practical examples.

This project is part of my Python learning journey and focuses on building a strong understanding of decision-making in Python.

## 🛠️ Technologies

* Python 3

## 👨‍💻 Author

**Nader Mwafi**

---

⭐ If you find this project useful, feel free to check out the repository and follow my Python learning journey.

