from functions.run_python_file import run_python_file

res = ""
res = run_python_file("calculator", "main.py")
print(f"{res}\n")

res = run_python_file("calculator", "main.py", ["3 + 5"])
print(f"{res}\n")

res = run_python_file("calculator", "../main.py")
print(f"{res}\n")

res = run_python_file("calculator", "nonexistent.py")
print(f"{res}\n")

res = run_python_file("calculator", "lorem.txt")
print(f"{res}\n")
