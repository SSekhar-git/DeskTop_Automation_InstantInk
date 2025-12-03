import time, re, string, random, pyperclip
from faker import Faker

#Helper functions, log_step() → Logs actions to REPORT list
#generate_random_mailbox() → Creates random email (Faker library)
#generate_random_name() → Generates random first/last names

REPORT = []
fake = Faker()

def log_step(desc, status="PASS"):
    REPORT.append((desc, status))
    print(f"{desc}: {status}")

def generate_random_mailbox(prefix_len=6, domain="mailsac.com"):
    # Generate just the local part (before @) to avoid double @ symbols
    local_part = fake.user_name()[:prefix_len]
    return f"{local_part}@{domain}"

def generate_random_name(first_len=12, last_len=12):
    return fake.first_name(), fake.last_name()
