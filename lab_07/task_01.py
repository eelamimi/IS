from utils import check_pswd

with open('../pswd.txt', 'r') as f:
    pswd = f.readline()
pswd_len = len(pswd)

print("=== Простой пароль ===")
check_pswd(input("Введите пароль --> ") == pswd)
