import random

characters="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890~!@#$%^&*"
password=""

length=int(input("Enter password length :"))

for i in range(length):
    ch=random.choice(characters)
    password=password+ch
    
print("Password Is :",password)
    
    
