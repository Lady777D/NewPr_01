from math import sqrt

a = int(input('введите 1 сторону тр-ка'))
b = int(input('введите 2 сторону тр-ка'))
c = int(input('введите 3 сторону тр-ка'))

perim = a+b+c
p = perim/2

print(perim, p)

perim = a + b + c
p = perim / 2
area = sqrt(p * (p - a) * (p - b) * (p - c))

print(f'площадь равна {area} периметр равен {perim}')


