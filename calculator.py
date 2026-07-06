def do_calculate(operation, operand1, operand2):
    if operation == "add":
        return operand1 + operand2
    elif operation == "sub":
        return operand1 - operand2
    elif operation == "mul":
        return operand1 * operand2
    elif operation == "div":
        if operand2 == 0:
            raise ValueError("Cannot divide by zero")
        return operand1 / operand2
    else:
        raise ValueError(f"Unsupported operation: {operation}")
