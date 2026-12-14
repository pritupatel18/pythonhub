
import streamlit as st

st.set_page_config(
    page_title="Python Learning Hub",
    page_icon="🐍",
    layout="wide"
)

# Sidebar
st.sidebar.title("🐍 Python Learning Hub")

menu = st.sidebar.selectbox(
    "Select Topic",
    [
        "Home",
        "Python Introduction",
        "Variables and Data Types",
        "Operators",
        "Conditional Statements",
        "Loops",
        "Functions",
        "Data Structures",
        "Object Oriented Programming"
    ]
)

# Home Page
if menu == "Home":

    st.title("🐍 Python Learning Hub")

    st.subheader("Learn Python Programming")

    st.write(
        "Welcome to Python Learning Hub! "
        "Learn Python programming with simple notes, "
        "examples and practice questions."
    )

    st.divider()

    st.header("What You Will Learn")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("📘 Python Basics")
        st.write("Variables, data types and operators")

    with col2:
        st.success("🔄 Programming")
        st.write("Conditions, loops and functions")

    with col3:
        st.warning("🎯 Advanced Python")
        st.write("Data structures and OOP")

    st.divider()

    st.subheader("Start Learning Today!")

# Python Introduction
elif menu == "Python Introduction":

    st.title("Python Introduction")

    st.write("""
    Python is a high-level, interpreted and general-purpose
    programming language.

    Python is easy to learn and has simple syntax.
    """)

    st.subheader("Features of Python")

    st.markdown("""
    - Easy to learn
    - Interpreted language
    - Object-oriented
    - Open source
    - Platform independent
    """)

    st.subheader("First Python Program")

    st.code('print("Hello World")', language="python")

# Variables and Data Types
elif menu == "Variables and Data Types":

    st.title("Variables and Data Types")

    st.write("Variables are used to store data values.")

    st.subheader("Example")

    st.code("""
name = "Rahul"
age = 20
marks = 85.5

print(name)
print(age)
print(marks)
""", language="python")

    st.subheader("Basic Data Types")

    st.code("""
a = 10
b = 10.5
c = "Python"
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))
""", language="python")

# Operators
elif menu == "Operators":

    st.title("Python Operators")

    st.write("Operators perform operations on variables and values.")

    st.subheader("Types of Operators")

    st.markdown("""
    1. Arithmetic Operators
    2. Comparison Operators
    3. Logical Operators
    4. Assignment Operators
    5. Membership Operators
    6. Identity Operators
    """)

    st.code("""
a = 10
b = 5

print(a + b)
print(a - b)
print(a * b)
print(a / b)
""", language="python")

# Conditional Statements
elif menu == "Conditional Statements":

    st.title("Conditional Statements")

    st.write("Conditional statements are used for decision making.")

    st.subheader("If-Else Example")

    st.code("""
age = 18

if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")
""", language="python")

# Loops
elif menu == "Loops":

    st.title("Python Loops")

    st.write("Loops are used to execute statements repeatedly.")

    st.subheader("For Loop")

    st.code("""
for i in range(1, 6):
    print(i)
""", language="python")

    st.subheader("While Loop")

    st.code("""
i = 1

while i <= 5:
    print(i)
    i += 1
""", language="python")

# Functions
elif menu == "Functions":

    st.title("Python Functions")

    st.write("A function is a reusable block of code.")

    st.subheader("Example")

    st.code("""
def greet():
    print("Welcome to Python")

greet()
""", language="python")

# Data Structures
elif menu == "Data Structures":

    st.title("Python Data Structures")

    st.subheader("List")

    st.code("""
numbers = [10, 20, 30]
print(numbers)
""", language="python")

    st.subheader("Tuple")

    st.code("""
numbers = (10, 20, 30)
print(numbers)
""", language="python")

    st.subheader("Dictionary")

    st.code("""
student = {
    "name": "Rahul",
    "marks": 85
}

print(student)
""", language="python")

    st.subheader("Set")

    st.code("""
numbers = {10, 20, 30}
print(numbers)
""", language="python")

# OOP
elif menu == "Object Oriented Programming":

    st.title("Object Oriented Programming")

    st.write("""
    OOP is a programming approach based on classes and objects.
    """)

    st.subheader("Class and Object Example")

    st.code("""
class Student:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

s1 = Student("Rahul")
s1.display()
""", language="python")

st.sidebar.divider()
st.sidebar.caption("Python Learning Hub | 2026")
