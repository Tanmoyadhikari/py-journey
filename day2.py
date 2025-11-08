
"""
Day 2 Exercises Python Crash Course by Eric Matthes -> String Manipulation and Comparison & Numbers  (Pages: 24-35)

2-3. Personal Message: Store a person’s name in a variable, and print a message to that person. Your message should be simple, such as, “Hello Eric,
would you like to learn some Python today?”


2-4. Name Cases: Store a person’s name in a variable, and then print that person’s name in lowercase, uppercase, and titlecase.

2-5. Famous Quote: Find a quote from a famous person you admire. Print the
quote and the name of its author. Your output should look something like the
following, including the quotation marks:
Albert Einstein once said, “A person who never made a
mistake never tried anything new.”

2-6. Famous Quote 2: Repeat Exercise 2-5, but this time store the famous person’s name in a variable called famous_person. Then compose your message and store it in a new variable called message. Print your message.

2-7. Stripping Names: Store a person’s name, and include some whitespace
characters at the beginning and end of the name. Make sure you use each
character combination, "\t" and "\n", at least once.
Print the name once, so the whitespace around the name is displayed.
Then print the name using each of the three stripping functions, lstrip(),
rstrip(), and strip().
"""
name  = "  eric  "
print("Hello " + name.title().strip() + ", would you like to learn some Python today?")
print(f"person's name lowercase {name.lower()}")
print(f"person's name uppercase {name.upper()}")
print(f"person's name titlecase {name.title()}")
print('Albert Einstein once said, "A person who never made a mistake never tried anything new."')
famous_person = "Albert Einstein"
message = f'{famous_person} once said, "A person who never made a mistake never tried anything new."'
print(message)
print("Name with whitespace characters:")
print(repr(name))
print("Name after stripping whitespace:")
print(f"lstrip: {name.lstrip()}")
print(f"rstrip: {name.rstrip()}")
print(f"strip: {name.strip()}")

#swapcase
print(f"person's name swapcase {name.swapcase()}")
#capitalize
print(f"person's name capitalize {name.capitalize()}")
#casefold
print(f"person's name casefold {name.casefold()}")
#isupper
print(f"person's name isupper {name.isupper()}")
#islower
print(f"person's name islower {name.islower()}")
#isalpha
print(f"person's name isalpha {name.isalpha()}")
#isdigit
print(f"person's name isdigit {name.isdigit()}")
#isalnum
print(f"person's name isalnum {name.isalnum()}")
#isspace
print(f"person's name isspace {name.isspace()}")
#split
print(f"person's name split {name.split()}")
#join
print(f"person's name join {', '.join(name.split())}")
#replace
print(f"person's name replace {name.replace('e', 'E')}")
#find
print(f"person's name find {name.find('r')}")
#rfind
print(f"person's name rfind {name.rfind('r')}")
#index
print(f"person's name index {name.index('r')}")
#rindex
print(f"person's name rindex {name.rindex('r')}")
#count
print(f"person's name count {name.count('r')}")
#format
print(f"person's name format {name.format()}")
#f-strings
print(f"person's name f-strings {name}")
#slicing
print(f"person's name slicing {name[1:4]}")
#concatenation
print(f"person's name concatenation {name + ' is a programmer.'}")
#repetition
print(f"person's name repetition {name * 3}")
#membership operators
print(f"person's name membership operators { 'e' in name }")
print(f"person's name membership operators { 'x' not in name }")
#sorted
print(f"person's name sorted {sorted(name)}")


# Numbers Assignments
print(5 + 3)    # Addition
print(10 - 2)   # Subtraction
print(4 * 2)    # Multiplication
print(16 / 2)   # Division

#commenting a code block
"""
This is a comment
spanning multiple lines
"""

favorite_number = 7
print(f"My favorite number is {favorite_number}.")

import this
"""
Topics Covered:
       1) == Operator for Equality Check
       2) != Operator for Inequality Check
       3) Lexicographical Comparison
       4) Case-Insensitive Comparison
       5) Using startswith() and endswith() Methods
       6) String Comparison in Python
       7)Ways to Print Escape Characters in Python


methods : title(), upper(), lower(), swapcase(), capitalize(), casefold(), isupper(), islower(), isalpha(), isdigit(), isalnum(),
isspace(),strip(), lstrip(), rstrip(), split(), join(), replace(), find(), rfind(), index(), rindex(), count(), format(), f-strings, slicing, concatenation, repetition, membership operators (in, not in), shorted(),\t,\n


String Manipulation in Python

*(lexicographical order)*
        Probleam Name : Sort a list of strings in lexicographical order.
        # নিচের কোডটি একটি তালিকা (list) কে বর্ণানুক্রমিকভাবে (lexicographical order) সাজানোর উদাহরণ প্রদর্শন করে।
                # আপনার দেওয়া মূল তালিকা
                fruits = ['mango', 'apple', 'banana', 'cherry', 'nut', 'pineapple']

                # তালিকাটিকে বর্ণানুক্রমিকভাবে সাজানো হলো
                sorted_fruits = sorted(fruits)

                # সাজানো তালিকাটি প্রিন্ট করা হলো
                print(sorted_fruits)

                # আউটপুট: ['apple', 'banana', 'cherry', 'mango', 'nut', 'pineapple']

    1. swapcase(): এই মেথডটি স্ট্রিং-এর প্রতিটি অক্ষরকে বিপরীত কেসে রূপান্তর করে। অর্থাৎ বড় অক্ষরকে ছোট এবং ছোট অক্ষরকে বড় করে।
        example: "Hello World".swapcase() -> "hELLO wORLD"
    2. capitalize(): এই মেথডটি স্ট্রিং-এর প্রথম অক্ষরকে বড় করে এবং বাকী সব অক্ষরকে ছোট করে। samne space thakle kaj kore na.
        example: "hello world".capitalize() -> "Hello world"
    3. casefold(): এই মেথডটি স্ট্রিং-এর সব অক্ষরকে ছোট করে এবং এটি একটি শক্তিশালী কেস-অবহেলা তুলনা প্রদান করে।
        example: "Hello World".casefold() -> "hello world"
    4. isupper(): এই মেথডটি চেক করে স্ট্রিং-এর সব অক্ষর বড় কিনা। যদি সব অক্ষর বড় হয় তবে এটি True রিটার্ন করে, অন্যথায় False। white space থাকলে false রিটার্ন করে।
        example : "HELLO".isupper() -> True
        example: " Hello".isupper() -> False
        example: "Hello ".isupper() -> False
        example: " Hellp o ".isupper() -> False

    5. islower(): এই মেথডটি চেক করে স্ট্রিং-এর সব অক্ষর ছোট কিনা। যদি সব অক্ষর ছোট হয় তবে এটি True রিটার্ন করে, অন্যথায় False। whitespace  থাকলে false রিটার্ন করে।
        example: "HELLO".islower() -> True
                " Hello".islower() -> False
                "Hello ".islower() -> False
                " Hellp o ".islower() -> False

    6. isalpha(): এই মেথডটি চেক করে স্ট্রিং-এর সব অক্ষর অক্ষর (alphabetic) কিনা। যদি সব অক্ষর অক্ষর হয় তবে এটি True রিটার্ন করে, অন্যথায় False। white space থাকলে false রিটার্ন করে।
        example:    "Hello".isalpha() -> True
                    "Hello World".isalpha() -> False
                    "Hello123".isalpha() -> False
                    "Hello 123".isalpha() -> False

    7. isdigit(): এই মেথডটি চেক করে স্ট্রিং-এর সব অক্ষর সংখ্যা (digit) কিনা। যদি সব অক্ষর সংখ্যা হয় তবে এটি True রিটার্ন করে, অন্যথায় False। white space থাকলে false রিটার্ন করে।
        example:    "12345".isdigit() -> True
                    "123 45".isdigit() -> False
                    "12345abc".isdigit() -> False
                    "12345 ".isdigit() -> False

    8. isalnum(): এই মেথডটি চেক করে স্ট্রিং-এর সব অক্ষর অক্ষর বা সংখ্যা (alphanumeric) কিনা। যদি সব অক্ষর অক্ষর বা সংখ্যা হয় তবে এটি True রিটার্ন করে, অন্যথায় False। white space থাকলে false রিটার্ন করে।
        example:    "Hello123".isalnum() -> True
                    "Hello 123".isalnum() -> False
                    "Hello123!".isalnum() -> False

    9. isspace(): এই মেথডটি চেক করে স্ট্রিং-এর সব অক্ষর স্পেস (whitespace characters like tabs, newlines) কিনা। যদি সব অক্ষর স্পেস হয় তবে এটি True রিটার্ন করে, অন্যথায় False। 
        example:    "   \t\n".isspace() -> True
                    "  Hello  ".isspace() -> False
                    "Hello".isspace() -> False
                    "  ".isspace() -> True

    10. split(): এই মেথডটি স্ট্রিংকে একটি তালিকায় (list) বিভক্ত করে, যেখানে প্রতিটি উপাদান একটি শব্দ বা অংশ হয়। 
        example: "Hello World".split() -> ["Hello", "World"]
        example: "Hello,World".split(",") -> ["Hello", "World"]
        

    11. join(): এই মেথডটি একটি তালিকার উপাদানগুলোকে একটি স্ট্রিংয়ে যুক্ত করে, যেখানে প্রতিটি উপাদান একটি নির্দিষ্ট বিভাজক দ্বারা পৃথক হয়। 
        example: ", ".join(["Hello", "World"]) -> "Hello, World"
        example: " - ".join(["2024", "06", "15"]) -> "2024 - 06 - 15"


    12. replace(): এই মেথডটি স্ট্রিং-এর নির্দিষ্ট অংশকে অন্য অংশ দিয়ে প্রতিস্থাপন করে।
        example: "Hello World".replace("World", "Python") -> "Hello Python"
        example: "2024-06-15".replace("-", "/") -> "2024/06/15"

    13. find(): এই মেথডটি স্ট্রিং-এর মধ্যে নির্দিষ্ট সাবস্ট্রিং-এর প্রথম অবস্থান (index) খুঁজে বের করে। যদি সাবস্ট্রিং পাওয়া না যায়, তবে এটি -1 রিটার্ন করে।
        example: "Hello World".find("World") -> 6
        example: "Hello World".find("Python") -> -1


    14. rfind(): এই মেথডটি স্ট্রিং-এর মধ্যে নির্দিষ্ট সাবস্ট্রিং-এর শেষ অবস্থান (index) খুঁজে বের করে। যদি সাবস্ট্রিং পাওয়া না যায়, তবে এটি -1 রিটার্ন করে।
        example: "Hello World World".rfind("World") -> 12
        example: "Hello World".rfind("Python") -> -1


    15. index(): এই মেথডটি স্ট্রিং-এর মধ্যে নির্দিষ্ট সাবস্ট্রিং-এর প্রথম অবস্থান (index) খুঁজে বের করে। যদি সাবস্ট্রিং পাওয়া না যায়, তবে এটি একটি ValueError ত্রুটি (exception) উত্থাপন করে।
        example: "Hello World".index("World") -> 6
        example: "Hello World".index("Python") -> ValueError


    16. rindex(): এই মেথডটি স্ট্রিং-এর মধ্যে নির্দিষ্ট সাবস্ট্রিং-এর শেষ অবস্থান (index) খুঁজে বের করে। যদি সাবস্ট্রিং পাওয়া না যায়, তবে এটি একটি ValueError ত্রুটি (exception) উত্থাপন করে।
        example: "Hello World World".rindex("World") -> 12
        example: "Hello World".rindex("Python") -> ValueError


    17. count(): এই মেথডটি স্ট্রিং-এর মধ্যে নির্দিষ্ট সাবস্ট্রিং-এর উপস্থিতির সংখ্যা গণনা করে।
        example: "Hello World".count("World") -> 1
        example: "Hello World World".count("World") -> 2


    18. format(): এই মেথডটি স্ট্রিং-এর মধ্যে প্লেসহোল্ডার (placeholders) ব্যবহার করে ডাইনামিক কন্টেন্ট যোগ করার জন্য ব্যবহৃত হয়।
        example: "Hello {}".format("World") -> "Hello World"
        example: "The answer is {}".format(42) -> "The answer is 42"
        example: "Hello {name}".format(name="World") -> "Hello World"
        example: "Hello {0}".format("World") -> "Hello World"
        example: "Hello {0} {1}".format("World", "!") -> "Hello World !"
        example: "Hello {0} {1}".format("World", "!") -> "Hello World !"
        example: "Hello {0} {1}".format("World", "!") -> "Hello World !"
        example: "Hello {0} {1}".format("World", "!") -> "Hello World !"


    19. f-strings: f-strings (formatted string literals) হল একটি স্ট্রিং ফরম্যাটিং পদ্ধতি যা Python 3.6 এবং তার পরবর্তী সংস্করণে উপলব্ধ। এটি স্ট্রিং-এর মধ্যে ভেরিয়েবল এবং এক্সপ্রেশন সরাসরি এম্বেড করার অনুমতি দেয়।
        example: name = "World"
                 f"Hello {name}" -> "Hello World"
        example: age = 25
                 f"I am {age} years old." -> "I am 25 years old."
        example: a = 5
                 b = 10
                 f"The sum of {a} and {b} is {a + b}." -> "The sum of 5 and 10 is 15."


    20. Slicing: এই পদ্ধতিটি স্ট্রিং-এর একটি অংশ (substring) বের করার জন্য ব্যবহৃত হয়, যেখানে আপনি শুরু এবং শেষ ইনডেক্স নির্দিষ্ট করতে পারেন।
        example: "Hello World"[0:5] -> "Hello"
        example: "Hello World"[6:] -> "World"
        example: "Hello World"[:5] -> "Hello"
        example: "Hello World"[-5:] -> "World"


    21. Concatenation: এই পদ্ধতিটি দুটি বা ততোধিক স্ট্রিংকে একত্রিত করার জন্য ব্যবহৃত হয়।
        example: "Hello " + "World" -> "Hello World"
        example: "Python " + "is " + "fun." -> "Python is fun."


    22. Repetition: এই পদ্ধতিটি একটি স্ট্রিংকে নির্দিষ্ট সংখ্যক বার পুনরাবৃত্তি করার জন্য ব্যবহৃত হয়।
        example: "Hello " * 3 -> "Hello Hello Hello "
        example: "Ha" * 5 -> "HaHaHaHaHa"


    23. Membership Operators: এই অপারেটরগুলি স্ট্রিং-এর মধ্যে একটি সাবস্ট্রিং-এর উপস্থিতি পরীক্ষা করার জন্য ব্যবহৃত হয়।
        example: "Hello" in "Hello World" -> True
        example: "World" not in "Hello" -> True


    24. sorted(): এই ফাংশনটি স্ট্রিং-এর অক্ষরগুলোকে বর্ণানুক্রমিকভাবে সাজানোর জন্য ব্যবহৃত হয় এবং একটি তালিকা (list) রিটার্ন করে।
        example: sorted("Hello World") -> [' ', 'H', 'W', 'd', 'e', 'l', 'l', 'o', 'o', 'r']
        example: sorted("Python") -> ['P', 'h', 'n', 'o', 't', 'y']


    25. Lexicographical Comparison: স্ট্রিংগুলোর মধ্যে তুলনা করার সময়, Python লেক্সিকোগ্রাফিক্যাল অর্ডার ব্যবহার করে, যা ডিকশনারি অর্ডারের মতো। এটি প্রতিটি অক্ষরের ASCII বা Unicode মানের উপর ভিত্তি করে কাজ করে।
        example: "apple" < "banana" -> True
        example: "grape" > "apple" -> True
        example: "Apple" < "apple" -> True (কারণ বড় অক্ষরের ASCII মান ছোট)

"""