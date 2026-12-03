# Folder structure:
# mypackage/
# __init__.py
# addition.py
# multiplication.py
#
# File: mypackage/addition.py
def add(a, b):
 return a + b
#
# File: mypackage/multiplication.py
def multiply(a, b):
 return a * b
#
# Main file:
from mypackage.addition import add
from mypackage.multiplication import multiply
print("Sum:", add(10, 20))
print("Product:", multiply(10, 20))