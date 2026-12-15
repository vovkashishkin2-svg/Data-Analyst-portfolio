import numpy as np

SEP = '*' * 20

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
list_np = np.array(numbers)
print(list_np)
print(SEP)

list_np = list_np.reshape(3, 3)
print(list_np)
print(SEP)

# первый столбец всех строк
print(list_np[:, 0])
print(SEP)

print(np.where(list_np > 3, 'Больше 3', 'Не больше 3'))
print(SEP)

list_np = list_np.ravel()
print(SEP)

letters = np.array(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'j'])
# буквы + числа в одном массиве -> общий dtype строковый, числа станут строками
print(np.concatenate([letters, list_np]))
print(SEP)

a3 = np.stack((letters, list_np), axis=1)
print(a3)

# файлы кладём рядом со скриптом, а не в родительскую папку
np.save('pairs.npy', a3)
new = np.load('pairs.npy')  # load и так возвращает ndarray, np.array тут лишний

new = np.column_stack((new, list_np))
print(new)

# fmt='%s' обязателен: массив строковый, с дефолтным числовым форматом savetxt упадёт
np.savetxt('pairs.txt', new, delimiter=',', fmt='%s')
new = np.loadtxt('pairs.txt', delimiter=',', dtype=str)
print(new)


