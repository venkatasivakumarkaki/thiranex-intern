from flask import Flask, request
import bcrypt

app = Flask(__name__)

password = b"KUmar#23"

hashed = bcrypt.hashpw(password, bcrypt.gensalt())

print("Hashed Password:", hashed)

if bcrypt.checkpw(password, hashed):
    print("Login Successful")
else:
    print("Wrong Password")