# Problem-1.py

class Calculator:
    def __init__(self, a: float, b: float):
        self.a = a
        self.b = b

    def operate(self, operation: str):
        if operation == "add":
            return self.a + self.b
        elif operation == "subtract":
            return self.a - self.b
        elif operation == "multiply":
            return self.a * self.b
        elif operation == "divide":
            if self.b == 0:
                return "Error: Division by zero"
            return self.a / self.b
        else:
            return "Invalid operation"

# Example usage:
if __name__ == "__main__":
    calc = Calculator(10, 5)
    print("Addition:", calc.operate("add"))
    print("Subtraction:", calc.operate("subtract"))
    print("Multiplication:", calc.operate("multiply"))
    print("Division:", calc.operate("divide"))
