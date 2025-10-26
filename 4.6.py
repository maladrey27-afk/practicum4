# Вводим счет в формате "число:число"
score = input("Введите счет матча: ")
# Разделяем строку на две части по двоеточию
team1_score, team2_score = score.split(':')
# Преобразуем в числа
team1_score = int(team1_score)
team2_score = int(team2_score)
# Определяем победителя
if team1_score > team2_score:
    print(1)  # Выиграла первая команда
elif team2_score > team1_score:
    print(2)  # Выиграла вторая команда
else:
    print(0)  # Ничья