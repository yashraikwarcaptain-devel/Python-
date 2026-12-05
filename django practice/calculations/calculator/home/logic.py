import ast
import math
import operator


def run_calculator(num1, num2, operation):
    n1 = float(num1) if num1 != "" else 0.0
    n2 = float(num2) if num2 != "" else 0.0

    operations = {
        "+": lambda: n1 + n2,
        "-": lambda: n1 - n2,
        "*": lambda: n1 * n2,
        "/": lambda: "Cannot divide by zero" if n2 == 0 else round(n1 / n2, 6),
        "**": lambda: n1 ** n2,
        "%": lambda: (n1 * n2) / 100,
        "sqrt": lambda: "Invalid input" if n1 < 0 else round(math.sqrt(n1), 6),
        "sin": lambda: round(math.sin(math.radians(n1)), 6),
        "cos": lambda: round(math.cos(math.radians(n1)), 6),
        "tan": lambda: round(math.tan(math.radians(n1)), 6),
        "log": lambda: "Invalid input" if n1 <= 0 else round(math.log10(n1), 6),
        "fact": lambda: "Invalid input" if n1 < 0 or not n1.is_integer() else math.factorial(int(n1)),
        "c_to_f": lambda: round((n1 * 9 / 5) + 32, 2),
        "km_to_mi": lambda: round(n1 * 0.621371, 4),
    }

    action = operations.get(operation)
    return action() if action else "Unsupported operation"


def run_converter(category, value, from_unit, to_unit):
    try:
        val = float(value)
    except (ValueError, TypeError):
        return "Invalid number"

    if from_unit == to_unit:
        return round(val, 6)

    currency_to_usd = {
        "USD": 1.0, "INR": 0.0118, "EUR": 1.08, "GBP": 1.27,
        "JPY": 0.0065, "AED": 0.2723, "CAD": 0.72, "AUD": 0.65,
    }
    time_to_sec = {
        "ms": 0.001, "sec": 1.0, "min": 60.0, "hr": 3600.0,
        "day": 86400.0, "week": 604800.0, "year": 31536000.0,
    }
    weight_to_kg = {
        "mg": 1e-6, "g": 0.001, "kg": 1.0,
        "ton": 1000.0, "oz": 0.0283495, "lb": 0.453592,
    }
    length_to_m = {
        "mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0,
        "in": 0.0254, "ft": 0.3048, "yd": 0.9144, "mi": 1609.344,
    }

    if category == "currency":
        return round((val * currency_to_usd[from_unit]) / currency_to_usd[to_unit], 4)
    elif category == "time":
        return round((val * time_to_sec[from_unit]) / time_to_sec[to_unit], 6)
    elif category == "weight":
        return round((val * weight_to_kg[from_unit]) / weight_to_kg[to_unit], 6)
    elif category == "length":
        return round((val * length_to_m[from_unit]) / length_to_m[to_unit], 6)
    elif category == "temperature":
        if from_unit == "C":
            c = val
        elif from_unit == "F":
            c = (val - 32) * 5 / 9
        elif from_unit == "K":
            c = val - 273.15
        else:
            return "Invalid unit"

        if to_unit == "C":
            return round(c, 4)
        elif to_unit == "F":
            return round((c * 9 / 5) + 32, 4)
        elif to_unit == "K":
            return round(c + 273.15, 4)

    return "Unsupported category"


def run_scientific(expression, angle_mode="DEG"):
    if not expression or not str(expression).strip():
        return 0

    expr = (
        str(expression)
        .replace("×", "*")
        .replace("÷", "/")
        .replace("−", "-")
        .replace("^", "**")
        .replace("π", "pi")
        .replace("√(", "sqrt(")
    )

    def to_rad(x):
        return math.radians(x) if angle_mode == "DEG" else x

    def from_rad(x):
        return math.degrees(x) if angle_mode == "DEG" else x

    allowed_names = {
        "pi": math.pi,
        "e": math.e,
        "phi": (1 + math.sqrt(5)) / 2,
        "sin": lambda x: math.sin(to_rad(x)),
        "cos": lambda x: math.cos(to_rad(x)),
        "tan": lambda x: math.tan(to_rad(x)),
        "asin": lambda x: from_rad(math.asin(x)),
        "acos": lambda x: from_rad(math.acos(x)),
        "atan": lambda x: from_rad(math.atan(x)),
        "sinh": math.sinh,
        "cosh": math.cosh,
        "tanh": math.tanh,
        "log": math.log10,
        "ln": math.log,
        "exp": math.exp,
        "sqrt": math.sqrt,
        "cbrt": lambda x: math.copysign(abs(x) ** (1 / 3), x),
        "abs": abs,
        "fact": lambda x: math.factorial(int(x)),
        "nCr": lambda n, r: math.comb(int(n), int(r)),
        "nPr": lambda n, r: math.perm(int(n), int(r)),
    }

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def _eval(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        elif isinstance(node, ast.Name) and node.id in allowed_names:
            val = allowed_names[node.id]
            if isinstance(val, (int, float)):
                return val
            raise ValueError("Function needs parentheses")
        elif isinstance(node, ast.BinOp) and type(node.op) in operators:
            return operators[type(node.op)](_eval(node.left), _eval(node.right))
        elif isinstance(node, ast.UnaryOp) and type(node.op) in operators:
            return operators[type(node.op)](_eval(node.operand))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            func_name = node.func.id
            if func_name in allowed_names and callable(allowed_names[func_name]):
                args = [_eval(arg) for arg in node.args]
                return allowed_names[func_name](*args)
        raise ValueError("Invalid syntax")

    try:
        tree = ast.parse(expr, mode="eval")
        result = _eval(tree.body)
        if isinstance(result, float):
            if math.isnan(result) or math.isinf(result):
                return "Math Error"
            result = round(result, 10)
            if result.is_integer():
                return int(result)
        return result
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except Exception:
        return "Syntax / Domain Error"