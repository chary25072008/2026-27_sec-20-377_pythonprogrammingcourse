# File 1: mymodule.py
def add(a, b):
  return a + b
# File 2: Unit-5C_Task-2_User_Defined_Module.py
import mymodule
a = 10
b = 20
print("Sum:", mymodule.add(a, b))
