"""
✅ Features:

User full name input

Remove extra spaces

Capitalize properly (title case)

Random secret word add

Show code name in a design box
✅ Bonus:

Full name splitted? (first & last detect)

More stylish UI
"""
import random
import string
name = input("Enter your full name: ")
name = name.strip().title()
splited_name = name.split()
print("""
========================
AGENT VERIFIED
Your Code Name: 
{name}
========================""".format(name=name))

secret_word = random.choice(string.ascii_lowercase)
print(f"""
+--------------------------+
| Name: {name}            |
| Code Name: {splited_name}  |
| Splited Parts with Index : {list(enumerate(splited_name))}   |
| Secret Word: {secret_word} |
+--------------------------+
""")