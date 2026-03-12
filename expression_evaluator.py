

while True:

    expr = input("Enter mathematical expression (type exit to stop): ")

    if expr.lower() == "exit":
        break

    try:
        result = eval(expr)
        print("Result:", result)
    except:
        print("Invalid expression")
