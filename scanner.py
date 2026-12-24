#What's this project about?
# Instead of manually trying to catch all the security issues in your app, imagine running a scanner that instantly spots SQL injection, hardcoded secrets, and weak cryptography.
# In this project, you will use Gemini API to build a security scanner tool in your command line that detects vulnerabilities in Python code.
# What You'll Build
# A Python-based security scanner that uses Gemini AI to detect vulnerabilities in code.
# By the end of this project, you'll have:
# 🔑 Connected to Gemini API with a securely stored API key.
# 🛡️ Crafted a security prompt that catches SQL injection, weak hashing, and command injection.
# 🔍 Scanned real Python files and found 4 vulnerabilities.
# 💎 Secret Mission: Color-coded severity ratings to prioritize what to fix first. 
import os
import sys
#sys is a built-in python library that lets your script interact
#with the command line
#We'll use sys.argv to capture the filename you type
#after python3 scanner.py
from dotenv import load_dotenv
import google.genai as genai
from colorama import init, Fore, Style

#Initialize colorama
init(autoreset=True)
#This tells colorama to automatically reset colors back to normal
#after each print statement. Without it, everything after a red print
#would stay red too!

# 2. DEFINE THE COLOR FUNCTION (next)
def add_colors_to_output(text):
    text = text.replace("SEVERITY: CRITICAL", f"SEVERITY: {Fore.RED}{Style.BRIGHT}CRITICAL{Style.RESET_ALL}")
    text = text.replace("SEVERITY: HIGH", f"SEVERITY: {Fore.YELLOW}{Style.BRIGHT}HIGH{Style.RESET_ALL}")
    text = text.replace("SEVERITY: MEDIUM", f"SEVERITY: {Fore.BLUE}MEDIUM{Style.RESET_ALL}")
    text = text.replace("SEVERITY: LOW", f"SEVERITY: {Fore.GREEN}LOW{Style.RESET_ALL}")
    return text

# 3. RUN YOUR MAIN SCANNER CODE (at the bottom)
# (Your code that loads files, calls Gemini, and prints results goes here)

#Imports are like toolbox. Without them, you'd have to write a lot of additional
#functionality yourself
#os - Let's Python talk to your computer's system. Important for reading other files in your project
#dotenv - Lets Python read our API key from a .env file
# google.genai - Google's library for talking to Gemini
load_dotenv() #Loads any secret from .env file
api_key = os.getenv("GOOGLE_API_KEY") #Retrieves your API key from the .env file
client = genai.Client(api_key=api_key) #Sends your API key to gemini
security_prompt = """
Analyze this code for security vulnerabilities. Be concise.

For each issue use this exact format:

---
SEVERITY: [CRITICAL/HIGH/MEDIUM/LOW]
TYPE: [Vulnerability Name]
DESCRIPTION: [One sentence explaining the issue]
IMPACT: [One sentence on potential damage]
FIX: [Code snippet only]
---

Code:
{code}
"""

# The above is called prompt engineering
# Prompt engineering is the art of crafting effective inputs 
# for AI models to get the best possible output. 
# It involves choosing the right words, providing context, 
# and defining the desired format or tone. Essentially, 
# it is learning how to "talk" to an AI to get the exact 
# result you need.



#This try-catch function checks wether our API key works by sending Gemini the prompt "Why is the sky blue?"
#If it doesn't work, we'll get back the connection failed response


if len(sys.argv) < 2: #checks if you typed a filename when running the script
    print("Usage: python scanner.py <file_path>") 
    sys.exit(1)

code_path = sys.argv[1] #grabs the filename you typed
with open(code_path, "r") as f: #opens the file for reading
    code = f.read() #reads all that code from that file into a variable called "code"
prompt = security_prompt.format(code=code) 
#Remember the {code} placeholder in your security prompt? This line swaps
#(prompt) it out for the real code from the file, and saves the
#result as prompt.

try:
    response = client.models.generate_content(
        model = 'gemini-3.5-flash-lite', contents=prompt
    )
    print(add_colors_to_output(response.text)) #response.text gives us the readable text output
except Exception as e:
    print(f"❌ Connection failed: {e}")


#The prompt works but all it asks is "Why is the sky blue?"
#Not exactly a security scan
#We need to replace it with a structured security prompt that tells Gemini exactly what to 
#look for and how to report its findings

#Upgrade your scanner so it can read real Python files from your computer and send their
#code to Gemini for a full security analysis

#Adding colorama: Secret mission
#It's a python library that ADDS COLORED TEXT TO TERMINAL OUTPUT. It works
#across windows, macOS, and Linux, handling platform differences automatically.