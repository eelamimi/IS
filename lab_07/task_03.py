from utils import check_pswd

print("=== Пароль однократного использования ===")
with open("../pswds.txt") as f:
    pswds = [x.strip() for x in f.readlines()]
if len(pswds) == 0:
    print("Одноразовых паролей нет")
    exit(1)
go = True
eq = input("Введите одноразовый пароль --> ") == pswds[0]
check_pswd(eq)
if len(pswds) == 1:
    print("Одноразовые пароли закончились")
    exit(1)
if eq:
    with open("../pswds.txt", "w") as f:
        f.writelines(pswds[1:])
