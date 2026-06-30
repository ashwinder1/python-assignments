# You are given raw user data coming from a messy system export.
# Your task is to clean, structure, analyze, and summarize the data using Python.
# Part 1: String Cleaning (Strings)
# Tasks

# Split each record into fields

# Remove extra spaces

# Convert:

# Name → Title Case

# Email → lowercase

# Country → uppercase

# Ignore records where any field is missing

# Convert age to int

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

for record in raw_users:
    fields = record.split("|")
    
    if len(fields) != 4:
        continue
    
    name, email, country, age = [f.strip() for f in fields]
    
    if not (name and email and country and age.isdigit()):
        continue
    
    user = {
        "name": name.title(),
        "email": email.lower(),
        "country": country.upper(),
        "age": int(age)
    }
    
    cleaned_users.append(user)

print(cleaned_users)
