

# definition
def name(*args, **kwargs): # positional, Keyword, default, variable-length arguments
   # --------------------------------
   
   """
   args - are collected as a list [], and can be accessed using indexing args[0], args[1], etc.
   *args - allows for variable-length positional arguments, meaning you can pass any number of arguments
   """
   #function body
   print (f"{args[1]}, {kwargs['name']}")
   #return parameter.upper() #captures input and stores it as the function name
   #variable scope
   # LOCAL -- defined inside a function and can only be accessed within that function
   # GLOBAL -- defined outside of all functions and can be accessed anywhere in the code

#name("argument")
# CALLL THE FUNCTION/INVOKE
name("Hellooooo", "Maryam-university", name="Maryam", fname="John")


def numbers(name, age, grade=3):
   print(f"here are the values: {name}, {age}, {grade}")

num = {'name': 1, 'age':30}
numbers(**num)

