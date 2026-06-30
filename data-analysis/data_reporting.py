# Generate a summary output like:

    # Total Valid Users: 4
    # Average Age: 26.25

    # Users by Country:
    # - CANADA: 2
    # - USA: 1
    # - UK: 1

# Required

# f-strings

# for loops

# string formatting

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

# Summary output

print(f"Total Valid Users: {len(cleaned_users)}")
print(f"Average Age: {average_age: .2f}")
print("\nUsers by Country:")
for country, count in count_per_country.items():
    print(f"- {country}: {count}")