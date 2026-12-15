# Dunder __builtins__ , init__ 
message = "PYTHON: Everything is object"
print(message)

result = type(message)
print("result: result")

'''In Python , there are builtin tools:
1) TYPES > int flloat str list dict
2) FUNCTION > print() len() input() type() int()
3) CONSTANS > True False None
'''

print(dir(__builtins__))