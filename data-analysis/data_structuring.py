# Tasks

# 1. Convert valid records into dictionaries like:
# {
#   "name": "Ash",
#   "email": "ash@email.com",
#   "country": "CANADA",
#   "age": 25
# }

# 2. Store all user dictionaries in a list

# 3. Remove duplicate users (email is unique)

raw_users = [
    "Ash|ash@email.com|Canada|25",
    "John | john@email.com | USA | 30",
    "mary|MARY@email.com|canada|22",
    " | invalid@email.com | USA | ",
    "Sophia|sophia@email.com|UK|28",
    "Ash|ash@email.com|Canada|25"
]

# Tasks

# 1. Split each record into fields
cleaned_users = []
seen_emails = set()

for record in raw_users:
    fields = record.split("|")
    
    if len(fields) != 4:
        continue
    
    name, email, country, age = [f.strip() for f in fields if fields != " "]
    
    email = email.lower()

    # ✅ Duplicate check
    if email in seen_emails():
        continue

    seen_emails.add(email)

    if not (name and email and country and age.isdigit()):
        continue
    
    user = {
        "name": name.title(),
        "email": email.lower(),
        "country": country.upper(),
        "age": int(age)
    }
    
    cleaned_users.append(user)