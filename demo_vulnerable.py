import os
import subprocess

password = "admin123"

def execute_command(user_input):
    subprocess.run(user_input, shell=True)
print("Analyse de sécurité en cours")
