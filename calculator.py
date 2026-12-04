def parse_expression(*expr):
    try:
        # convert the expression into values
        if len(expr) == 3:
            try:num1 = float(expr[0])
            except:print(f"Sorry. Could not convert {expr[0]} to type float.");return None;
            operator = expr[1] if expr[1] in ['+', '-', '/', '*', '**'] else None
            if operator is None:print(f"Sorry. The operator {expr[1]} seems invalid. Try, '+', '-', '*', '/', or '**'");return None;
            try:num2 = float(expr[2])
            except:print(f"Sorry. Could not convert {expr[2]} to type float.");return None;
            return num1, operator, num2
    except Exception as e:print(e);return None;

def calculate(num1, operator, num2):
    # Return the calculated value
    match operator:
        case '+':return num1 + num2;
        case '-':return num1 - num2;
        case '*':return num1 * num2;
        case '/':return num1 / num2;
        case '**':return num1 ** num2;
        case _:return None