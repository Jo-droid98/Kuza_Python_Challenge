# Personal Profile Program (variables.py)

# 1. Variables with personal details
name = "Joy Kibui"
age = 21
city = "Kikuyu"
favourite_hobby = "Live sound engineering"
height = 1.65  # in metres

# 2. Calculate birth year using the formula from the prompt
birth_year = 2025 - age

# 3. Print a nicely formatted profile using f-strings (one line per detail)
print("--- Personal Profile ---")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favourite Hobby: {favourite_hobby}")
print(f"Height: {height} m")
print(f"Birth Year (2025 - age): {birth_year}")

# 4. Print the data type of at least three variables using type()
print("\n--- Data Types ---")
print(f"name -> {type(name)}")
print(f"age -> {type(age)}")
print(f"height -> {type(height)}")
print(f"birth_year -> {type(birth_year)}")
