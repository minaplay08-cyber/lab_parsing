# -*- coding: utf-8 -*-

print("=" * 50)
print("ШАГ 2: Чтение данных из файла")
print("=" * 50)

with open('students.txt', 'r', encoding='utf-8') as file:
    file_lines = file.readlines()

print("Содержимое файла students.txt:")
print("-" * 30)
for i, line in enumerate(file_lines, 1):
    print(f"{i}: {line.strip()}")

print("\n" + "=" * 50)
print("ШАГ 3: Парсинг строк")
print("=" * 50)

all_students_raw = []

for line in file_lines:
    clean_line = line.strip()
    if not clean_line:
        continue
    parts = clean_line.split('; ')
    student_name = parts[0]
    grades_list = parts[1:]
    all_students_raw.append({
        'name': student_name,
        'grades_raw': grades_list
    })
    print(f"Студент: {student_name}")
    print(f"  Список оценок (сырой): {grades_list}")

print("\n" + "=" * 50)
print("ШАГ 4: Структурированные данные")
print("=" * 50)

students = []

for student_raw in all_students_raw:
    student_dict = {'name': student_raw['name']}
    for grade_item in student_raw['grades_raw']:
        subject, grade_str = grade_item.split('=')
        grade = int(grade_str)
        student_dict[subject] = grade
    students.append(student_dict)
    print(f"\nДанные студента: {student_dict['name']}")
    for subject, grade in student_dict.items():
        if subject != 'name':
            print(f"  {subject}: {grade}")

print("\n" + "=" * 50)
print("ШАГ 5: Фильтрация студентов по предмету")
print("=" * 50)

target_subject = input("Введите название предмета для анализа: ").strip()

filtered_students = []

for student in students:
    if target_subject in student:
        filtered_students.append((student['name'], student[target_subject]))

if filtered_students:
    print(f"\nНайдено {len(filtered_students)} студент(ов) с предметом '{target_subject}':")
    print("-" * 40)
    for name, grade in filtered_students:
        print(f"{name}: {grade} баллов")
else:
    print(f"\nПредмет '{target_subject}' не найден у студентов.")

print("\n" + "=" * 50)
print("ШАГ 6: Статистика по предмету")
print("=" * 50)

if filtered_students:
    grades_only = [grade for _, grade in filtered_students]
    avg_grade = sum(grades_only) / len(grades_only)
    max_grade = max(grades_only)
    min_grade = min(grades_only)
    count_students = len(grades_only)
    
    print(f"Статистика по предмету '{target_subject}':")
    print(f"  • Количество студентов: {count_students}")
    print(f"  • Средний балл: {avg_grade:.2f}")
    print(f"  • Максимальный балл: {max_grade}")
    print(f"  • Минимальный балл: {min_grade}")
    
    top_students = [name for name, grade in filtered_students if grade == max_grade]
    print(f"  • Лучшие студенты: {', '.join(top_students)}")
else:
    print(f"Невозможно вычислить статистику: предмет '{target_subject}' не найден.")

print("\n" + "=" * 50)
print("ШАГ 7: Запись результатов в файл")
print("=" * 50)

from datetime import datetime

result_content = []
result_content.append("=" * 50)
result_content.append(f"АНАЛИЗ УСПЕВАЕМОСТИ ПО ПРЕДМЕТУ: {target_subject}")
result_content.append("=" * 50)
result_content.append("")

if filtered_students:
    result_content.append("СПИСОК СТУДЕНТОВ:")
    result_content.append("-" * 30)
    for name, grade in filtered_students:
        result_content.append(f"  {name}: {grade} баллов")
else:
    result_content.append("")
    result_content.append(f"Студентов с предметом '{target_subject}' не найдено.")

result_content.append("")
result_content.append("СТАТИСТИКА:")
result_content.append("-" * 30)
result_content.append(f"  Количество студентов: {count_students}")
result_content.append(f"  Средний балл: {avg_grade:.2f}")
result_content.append(f"  Максимальный балл: {max_grade}")
result_content.append(f"  Минимальный балл: {min_grade}")
result_content.append("")
result_content.append(f"Дата анализа: {datetime.now().strftime('%d.%m.%Y %H:%M')}")

try:
    with open('analysis_result.txt', 'w', encoding='utf-8') as result_file:
        for line in result_content:
            result_file.write(line + '\n')
    print("Результаты успешно записаны в файл 'analysis_result.txt'")
except Exception as e:
    print(f"Ошибка при записи в файл: {e}")