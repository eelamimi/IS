import random
import getpass

questions_db = {
    "standard": [
        {"question": "Ваш любимый цвет?", "answer": "синий"},
        {"question": "Город вашего рождения?", "answer": "москва"},
        {"question": "Имя вашего первого питомца?", "answer": "шарик"},
        {"question": "Ваше любимое блюдо?", "answer": "борщ"},
        {"question": "Марка вашего первого автомобиля?", "answer": "лада"}
    ],
    "user_oriented": [
        {"question": "Ваш текущий пароль?", "answer": "pass123"},
        {"question": "Номер вашей кредитной карты?", "answer": "1234567890"},
        {"question": "Дата вашего рождения?", "answer": "01.01.2000"},
        {"question": "Название вашей первой школы?", "answer": "школа5"},
        {"question": "Девичья фамилия матери?", "answer": "иванова"}
    ]
}

print("=== Запрос-Ответ ===")
total_standard = len(questions_db["standard"])
total_user = len(questions_db["user_oriented"])
all_questions = questions_db["standard"] + questions_db["user_oriented"]
num_questions = random.randint(3, len(all_questions))
selected_questions = random.sample(all_questions, min(num_questions, len(all_questions)))

print(f"Система выбрала {len(selected_questions)} вопросов.\n")

correct_answers = 0
for i, q_item in enumerate(selected_questions, 1):
    print(f"Вопрос {i}: {q_item['question']}")
    user_answer = input("Ваш ответ --> ").strip().lower()
    if user_answer == q_item['answer'].lower():
        print("Верно!\n")
        correct_answers += 1
    else:
        print("НЕверно!\n")

# Проверка результата
if correct_answers == len(selected_questions):
    print("Доступ разрешён!")
    print(f"Вы правильно ответили на все {correct_answers} вопросов.")
else:
    print("Доступ запрещён!")
    print(f"Правильных ответов: {correct_answers} из {len(selected_questions)}")

print("\n=== Дополнительная информация ===")
print(f"Всего в базе: {total_standard} стандартных и {total_user} пользовательских вопросов")
print(f"Было задано: {len(selected_questions)} вопросов")