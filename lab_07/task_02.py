import random

from utils import check_pswd

with open('../pswd.txt', 'r') as f:
    pswd = f.readline()
pswd_len = len(pswd)

print("=== Выборка символов ===")
a = random.randint(1, pswd_len)
b = random.randint(1, a - 1) if a > pswd_len / 2 else random.randint(a + 1, pswd_len)
pswd_a = input(f"Введите символ на позиции {a} --> ")
pswd_b = input(f"Введите символ на позиции {b} --> ")
check_pswd(pswd_a == pswd[a - 1] and pswd_b == pswd[b - 1])
