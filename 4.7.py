score = input ('Введите рекорды игроков: ')
kirill, arina, sergey = score.split( )
kirill = int(kirill)
arina = int(arina)
sergey = int(sergey)
best = kirill
if arina > best:
    best = arina
if sergey > best:
    best = sergey
print(best)