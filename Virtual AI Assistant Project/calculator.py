## Create the basic Arithmetic Calculator functions
## Perform Calculations based on the user input
def calculate(num1, operator, num2):
    if operator in ["+", "add"]:
        return num1 + num2
    elif operator in ["-", "subtract"]:
        return num1 - num2
    elif operator in ["*", "multiply"]:
        return num1 * num2
    elif operator in ["/", "divide"]:
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return num1 / num2
    else:
        raise ValueError(
            "Invalid operation. Use +, -, *, or /."
        )


## parse the Calculator Expression
def parse_expression(expression):
    parts = expression.split()
    if len(parts) != 3:
        raise ValueError(
            "Use this format: calculate 12 + 8"
        )
    try:
        num1 = float(parts[0])
        num2 = float(parts[2])
    except ValueError:
        raise ValueError("Please enter valid numbers.")
    operator = parts[1]
    result = calculate(
        num1,
        operator,
        num2
    )
    ## Remove unnecessary decimal values
    if isinstance(result, float) and result.is_integer():
        result = int(result)
    return result