students_db = [
    {"id": 1, "name": "Алексей", "grades": [5, 4, 5, 3]},
    {"id": 2, "name": "Мария", "grades": [4, 5, 4]},
    {"id": 3, "name": "Иван", "grades": []},
    {"id": 4, "name": "Ольга", "grades": [3, 2, 3, 4]},
]

def delete_student(student_id):
    for i, student in enumerate(students_db):
        if student['id'] == student_id:
            del students_db[i]
            print(f"Студент с ID {student_id} успешно удален.")
            return
    print(f"Ошибка: Студент с ID {student_id} не найден.")

def get_average_grade(student):
    if not student["grades"]:
        return 0.0
    return sum(student["grades"]) / len(student["grades"])

def find_student_by_id(student_id):
    for student in students_db:
        if student["id"] == student_id:
            return student
    return None

def add_new_student(name, grades_str):
    if grades_str.strip():
        grades = [int(g.strip()) for g in grades_str.split(",")]
    else:
        grades = []
    
    new_id = max([s["id"] for s in students_db], default=0) + 1
    new_student = {"id": new_id, "name": name, "grades": grades}
    students_db.append(new_student)
    print(f"Студент {name} успешно добавлен с ID {new_id}!")

def print_report():
    print("\n--- ОТЧЕТ УСПЕВАЕМОСТИ ---")
    for student in students_db:
        avg = get_average_grade(student)
        print(f"[{student['id']}] {student['name']} | Средний балл: {avg:.2f}")

def main():
    while True:
        print("\n Меню:")
        print("1. Добавить студента")
        print("2. Показать всех студентов")
        print("3. Найти студента") 
        print("4. Удалить студента по ID")
        print("5. Выход")  

        choice = input("Выберите действие: ")

        if choice == "1":
            name = input("Имя студента: ")
            grades = input("Оценки через запятую (например: 4,5,3): ")
            add_new_student(name, grades)
        elif choice == "2":
            print_report()
        elif choice == "3":
            try:
                sid = int(input("Введите ID студента: "))
                student = find_student_by_id(sid)
                if student:
                    print(f"Найдено: {student['name']}, Оценки: {student['grades']}")
                else:
                    print("Студент не найден")
            except ValueError:
                print("Ошибка: ID должен быть числом!")
        elif choice == "4":
            try:
                sid = int(input("Введите ID студента для удаления: "))
                delete_student(sid)
            except ValueError:
                print("Ошибка: ID должен быть числом!")
        elif choice == "5":
            print("Выход из программы...")
            break
        else:
            print("Неверный пункт меню")

if __name__ == "__main__":
    main()