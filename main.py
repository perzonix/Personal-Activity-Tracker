import json
import os
from datetime import datetime


if os.path.exists('data.json'):
    with open('data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
else:
    data = []
    
    
def g_time(user_input):
    total_minutes = 0
    parts = user_input.lower().split()

    for part in parts:
        try:
            if 'ч' in part:
                val = part.replace('ч', '')
                if val.isdigit():
                    total_minutes += int(val) * 60
            elif 'м' in part:
                val = part.replace('м', '')
                if val.isdigit():
                    total_minutes += int(val)
        except ValueError:
            continue
            
    return total_minutes
    
    
def add_activity():
    activity = input('Напишите активность, которую вы хотите добавить: ').strip() # убрать пробелы, чтобы исключить ошибку работы команды 3
    time = g_time(input('Сколько время заняла активность (например, 1ч 20м): '))
    if time <= 0:
        print('Ошибка... Вы ввели неверное время.')
        return

    
    data_activity = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    new_data = {
        'активность' : activity,
        'длительность' : time,
        'дата' : data_activity
    }
    data.append(new_data)
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f , ensure_ascii=False, indent=4)
        
        
def history_activity():
    if not data:
        print('Нет истории...')
    else:
        print("\n--- История активностей ---")
        for item in data:
            total_mins = item.get('длительность', 0)
            
            h = total_mins // 60
            m = total_mins % 60

            time_str = ""
            if h > 0: time_str += f"{h}ч "
            if m > 0 or h == 0: time_str += f"{m}м"
            
            print(f"{item['дата']} | {item['активность']} | {time_str}")


def full_time_activity():
    if not data:
        print('Нет истории...')
        return

    totals = {}

    for item in data:
        name = item['активность']
        time = item['длительность']

        if name in totals:
            totals[name] += time # если такая активность уже существует, то складываем время
        else:
            totals[name] = time

    print("--- Статистика по категориям ---")

    for name, time in totals.items():
        print(f"{name}: {time} мин.")
    

def main():     

    while True:
        print('======= МЕНЮ =======') # для красоты
        print('1. Добавить активность.')
        print('2. Посмотреть историю активностей. ')
        print('3. Посмотреть общее время по категориям. ')
        print('4. Выйти из программы.')
        
        command = input('Введите номер команды: ')
        if command == '1':
            add_activity()
            
        elif command == '2':
            history_activity()
            
        elif command == '3':
            full_time_activity()
            
        elif command == '4':
            break
        else:
            print('Ошибка... Вы ввели неверную команду.')
        

if __name__ == '__main__':
    main()