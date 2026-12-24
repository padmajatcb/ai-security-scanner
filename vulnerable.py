import hashlib
import sqlite

def authenticate(username, password):
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    conn = sqlite.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query)
    return cursor.fetchone()

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def process_input(user_input):
    import os
    os.system(f"echo {user_input}")


DB_PASSWORD = "password123"
API_SECRET = "sk-live-abcd1234"

def connect_to_database():
    return f"Connecting with password: {DB_PASSWORD}"

#A simple script that stores a database password
#and an API secret key, then uses them to connect to a database. Can 
#you spot any problems with it?
# Here are some hints:
# Look at the authenticate function. How is the query being built? What would happen if someone typed something unexpected as their username?
# Look at hash_password. Do a quick search for Is MD5 secure? if you're curious.
# Look at process_input. What does os.system do? What if user_input contained a different command?

#MD5 is not secure
#MD5 is a mathematical formula that turns text or files into a short, fixed-length code
#MD5 - Message-Digest Algorithm 5
#What's the security issue?
#1. one way code, so you cannot easily reverse it back into the original text
#2. It is insecure because fast computers can now guess the original text in seconds
# 3. Two different files can produce the exact same code, which lets
#hackers trick your system. 
