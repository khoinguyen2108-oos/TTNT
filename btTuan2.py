import re

# Bước 1: Bỏ dấu kéo theo
def remove_implication(expr):
    return re.sub(r'\(([^()]+)->([^()]+)\)', r'(!\1|\2)', expr)

# Bước 2: Đưa phủ định vào sát mệnh đề (De Morgan)
def de_morgan(expr):
    while True:
        new_expr = expr
        new_expr = re.sub(r'!\(([^()]+)&([^()]+)\)', r'(!\1|!\2)', new_expr)
        new_expr = re.sub(r'!\(([^()]+)\|([^()]+)\)', r'(!\1&!\2)', new_expr)
        new_expr = new_expr.replace('!!', '')
        if new_expr == expr:
            break
        expr = new_expr
    return expr

# Bước 3: Phân phối OR qua AND
def distribute(expr):
    pattern1 = r'([^()]+)\|\(([^()]+)&([^()]+)\)'
    pattern2 = r'\(([^()]+)&([^()]+)\)\|([^()]+)'
    while re.search(pattern1, expr) or re.search(pattern2, expr):
        expr = re.sub(pattern1, r'(\1|\2)&(\1|\3)', expr)
        expr = re.sub(pattern2, r'(\1|\3)&(\2|\3)', expr)
    return expr

def to_cnf(expr):
    expr = remove_implication(expr)
    expr = de_morgan(expr)
    expr = distribute(expr)
    return expr

formula = input("Nhập công thức mệnh đề: ")
print("Dạng chuẩn hội:", to_cnf(formula))
