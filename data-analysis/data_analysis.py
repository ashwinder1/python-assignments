# Part 3: Data Analysis (Dictionaries)
# Tasks

# Count users per country

# Calculate:

    # Average age

    # Youngest and oldest user

# Create a dictionary like:
# {
#   "CANADA": 2,
#   "USA": 1,
#   "UK": 1
# }

raw_users = [
    "Ash|ash@email.com|Canada|25",
    "John | john@email.com | USA | 30",
    "mary|MARY@email.com|canada|22",
    " | invalid@email.com | USA | ",
    "Sophia|sophia@email.com|UK|28",
    "Ash|ash@email.com|Canada|25"
]

cleaned_users = []
seen_emails = set()

for record in raw_users:
    field = record.split("|")
    
    if len(field) != 4:
        continue
    
    name, email, country, age = [f.strip() for f in field if field != ""]
    
    email = email.lower()
    
    if not (name and email and country and age.isdigit()):
        continue
    
    if email in seen_emails:
        continue
    
    seen_emails.add(email)
    
    user = {
        "name": name.title(),
        "email": email,
        "country": country.upper(),
        "age": int(age)
    }
    
    cleaned_users.append(user)
    
print(cleaned_users)


count_per_country = {}
sum_age = 0

for user in cleaned_users:
    country = user["country"]
    count_per_country[country] = count_per_country.get(country, 0) + 1

# Average age    
ages = [user["age"] for user in cleaned_users]
average_age = sum(ages) / len(ages)

# Youngest and oldest
youngest = min(cleaned_users, key=lambda u: u["age"])
oldest = max(cleaned_users, key=lambda u: u["age"])


print(count_per_country)
print("Average age: ", average_age)
print("Youngest: ", youngest["name"])
print("Oldest: ", oldest["name"])
