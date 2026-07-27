import datetime
import time

name = input("Swagat h, Apna naam enter kare : ")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("GOOD MORNING,", name)
elif 11 <= presentHour <= 17:
    print("GOOD AFTERNOON,", name)
elif 17 <= presentHour <= 20:
    print("GOOD EVENING,", name) 
else:
    print("GOOD NIGHT,", name)           

print("---WELCOME",name, "you can ask me any question for your python interview---")
print("You can ask me basic question, Type 'bye' to exit from bot")

# CHATBOT MEMORY CREATION [ DICTIONARY OF RESPONSES ]
responses = {
# =========================================================================
    # --- 50 BASIC PYTHON INTERVIEW QUESTIONS & ANSWERS ---
    # =========================================================================
    "what is python": "Python is a high-level, interpreted programming language known for its simple syntax, readability, and versatility in web apps, data science, and automation.",
    "who created python": "Python was created by Guido van Rossum and was first released in 1991.",
    "is python interpreted or compiled": "Python is primarily an interpreted language. The source code is compiled into bytecode (.pyc files) first, which is then executed by the Python Virtual Machine (PVM).",
    "what are the built in data types": "Python has several built-in data types: Numeric (int, float, complex), Sequence (list, tuple, range), Text (str), Mapping (dict), Set (set, frozenset), and Boolean (True, False).",
    "difference between list and tuple": "Lists are mutable (can be changed after creation) and use square brackets []. Tuples are immutable (cannot be changed after creation) and use parentheses ().",
    "what is a dictionary": "A dictionary is an unordered collection of data stored in key-value pairs inside curly braces {}. Keys must be unique and immutable.",
    "what does mutable mean": "Mutable means that the internal state or content of an object can be modified in place after it is created. Examples include lists, dictionaries, and sets.",
    "what does immutable mean": "Immutable means that the value or content of an object cannot be changed once it is created. Examples include strings, integers, floats, and tuples.",
    "how do you comment code": "In Python, you use the hash symbol (#) for single-line comments. For multi-line comments, developers typically use triple quotes (''' or \"\"\") as docstrings.",
    "what is indentation error": "Python uses spacing/indentation instead of curly braces to define blocks of code. An IndentationError occurs if you mix tabs and spaces or fail to align your blocks correctly.",
    "difference between double equals and is": "The double equals (==) operator checks if the values of two objects are equal. The 'is' operator checks if both variables point to the exact same object in computer memory.",
    "what is type casting": "Type casting is converting a variable from one data type to another. For example, converting a string to an integer using int('10') or a number to a string using str(5).",
    "what does len function do": "The len() function returns the total number of items or characters inside an object, such as the number of elements in a list or the number of characters in a string.",
    "how do you take user input": "You use the input() function to take inputs from the user via the terminal console. By default, the input() function always reads and returns data as a string type.",
    "what is a loop": "A loop is used to repeat a specific block of code multiple times. Python has two primary types of loops: 'for' loops (used for iterating over a sequence) and 'while' loops (which run as long as a condition is true).",
    "what does range function do": "The range() function generates a sequence of numbers over time. For example, range(5) generates numbers from 0 up to (but not including) 5, which is highly useful in 'for' loops.",
    "purpose of break keyword": "The 'break' keyword is used to instantly terminate the execution of a loop, completely jumping out of it even if the loop condition is still true.",
    "purpose of continue keyword": "The 'continue' keyword skips the rest of the code inside the current iteration of a loop and jumps straight to the next cycle or pass of that loop.",
    "what is the pass statement": "The 'pass' statement is a null statement. Since Python requires code blocks to have indentation, you use 'pass' as a blank placeholder to avoid syntax errors when writing empty functions or loops.",
    "how do you append to a list": "You add a new item to the very end of an existing list by calling the list's built-in .append() method, like this: my_list.append(new_item).",
    "how do you remove from a list": "You can remove an item from a list using .remove(value) to delete a specific item by its value, or use .pop(index) to delete an item at a specific position number.",
    "what is local scope": "Local scope refers to variables that are created inside a specific function. These variables can only be accessed and used inside that specific function block.",
    "what is global scope": "Global scope refers to variables created in the main, outermost body of a Python script. These variables can be read and accessed anywhere throughout the entire file.",
    "how do you define a function": "You define a reusable function in Python using the 'def' keyword, followed by the function name, a pair of parentheses containing optional arguments, and a colon (:).",
    "what are args in functions": "*args is a special parameter syntax that allows a function to accept any number of extra, positional arguments passed in as a single tuple container.",
    "what are kwargs in functions": "**kwargs is a special parameter syntax that allows a function to accept any number of keyword-named arguments passed in as a single dictionary container.",
    "what is a lambda function": "A lambda function is a small, anonymous, single-line function that can accept arguments but only executes a single calculation expression, returning the result automatically.",
    "what is a python set": "A set is an unordered collection of unique elements enclosed in curly braces {}. Sets automatically filter out duplicate values and don't maintain a specific order.",
    "how do you open a file safely": "You open files safely using the 'with open()' statement context manager. This structure guarantees that Python automatically closes the file stream when the block ends, preventing memory leaks.",
    "what is list comprehension": "List comprehension is a shorter, elegant way to create a new list from an existing sequence in a single line of code, replacing traditional 3-line or 4-line 'for' loops.",
    "what is a module": "A module is simply a Python script file containing reusable variables, functions, or classes that you can import into other separate Python projects using the 'import' keyword.",
    "what is a package": "A package is a folder directory that houses multiple separate Python modules grouped together. It traditionally contains an __init__.py file to signal to Python that it's a package.",
    "what is pip": "Pip is the official package manager tool for Python. It allows developers to download, install, update, and manage third-party external libraries (like Flask or Django) from online repositories.",
    "what is a virtual environment": "A virtual environment (venv) is an isolated project folder that keeps libraries and dependencies for a single project separate, preventing version conflicts with your global computer settings.",
    "what is an exception": "An exception is a runtime error or unexpected event that happens while a program is running (like dividing by zero), which crashes the script unless handled properly.",
    "how do you handle exceptions": "You handle exceptions using a 'try' and 'except' block. Code that might crash is placed in the 'try' block, and if an error happens, the script jumps safely into the 'except' block instead of crashing.",
    "what is object oriented programming": "OOP is a coding methodology where programs are designed around real-world objects and classes, using key concepts like Inheritance, Encapsulation, and Polymorphism.",
    "what is a class": "A class is a blueprint, template, or prototype used to construct individual objects. It defines the variables (attributes) and functions (methods) that the objects will have.",
    "what is an object": "An object is an instance or concrete creation built from a class blueprint. For example, if 'Car' is the class, 'my_personal_car' is a specific object built from it.",
    "what is the init method": "The __init__ method is a special initialization function (constructor) that runs automatically whenever you create a new object instance from a class, used to set initial variables.",
    "what is self keyword": "The 'self' keyword represents the specific object instance that is currently being worked on. It is used to bind and connect variables directly onto that object inside a class.",
    "what is inheritance": "Inheritance allows a brand new child class to automatically adopt and inherit all functions, properties, and attributes from an existing parent class, maximizing code reusability.",
    "what is string slicing": "String slicing allows you to extract specific chunks or substrings out of a text string using index markers structured as string[start_index:stop_index].",
    "what does strip method do": "The string .strip() method automatically removes any empty leading and trailing whitespaces, tabs, or blank new-line formats from the outer edges of a text string.",
    "what does lower method do": "The string .lower() method takes any text string and converts all uppercase characters inside it into lowercase characters, which is perfect for processing chatbot inputs.",
    "what is the global interpreter lock": "The GIL is a structural rule in standard Python (CPython) that allows only one thread to execute code instructions at a time, ensuring memory safety but limiting native multi-core performance.",
    "what does enumerate function do": "The enumerate() function wraps around a loop sequence and automatically keeps track of a running counter, returning both the current loop number and the actual data item simultaneously.",
    "what is a docstring": "A docstring is a multi-line comment written using triple quotes directly under a function or class definition, used to formally document and explain what that specific block of code does.",
    "purpose of checking name equals main": "Writing 'if __name__ == \"__main__\":' ensures that a code block only runs if the script is executed directly, preventing that specific code block from accidentally running if the file is imported elsewhere.",
    "what is python clear method": "The .clear() method is a built-in function used on lists, dictionaries, or sets to completely wipe out and empty all data items inside them, leaving the container completely blank.",
}

# Function to get response of Chatbot
def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
        
    # FIXED: This return statement is now outside the for loop!
    return "Buddy ask me something else, I'm currently in learning phase"

# Take user input
while True:
    userInput = input("\nPlease ask your Question : ")
    reply = getResponseOfBot(userInput)
    print("Bot response :", reply)

    # FIXED: Check for any common exit words to break cleanly
    check_exit = userInput.lower()
    if "bye" in check_exit or "exit" in check_exit or "quit" in check_exit or "goodbye" in check_exit:
        print("Bye, Buddy have nice day")
        break