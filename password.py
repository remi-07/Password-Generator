import random
length = int(input("Enter the length of the password:"))
letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
symbols = "!@#$%^&*_-"
all_characters = letters + numbers + symbols
password = ""
for i in range(length):
    char = random.choice(all_characters)
    password = password + char
print("The Generated password", password)
    
