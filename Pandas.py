import pandas as pd
import numpy as np


data = {'Name':['Gena', 'Petr', 'Juan'],
        'Age':[19,21,22],
        'Country':['Russia','Russia','Kazakstan'],}


df = pd.DataFrame(data, index= range(1,4))
print(df)
print(20*'*')

number = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
people = ['Vania','Gena', 'Petr', 'Juan', 'Vova', 'Dima', 'Grisha', 'Misha', 'Ania', 'Vika', 'Lena', 'Varia', 'Nekita', 'Sony', 'Google' ]
siriys = pd.Series(people, index = number)
print(siriys)
print(20*'*')

siriys_1 = pd.Series(['Juan', 'Vova', 'Dima', 'Grisha'],name = 'Names')
siriys_2 = pd.Series([4,5,6,7], name = 'Numbers')
df_1 = pd.DataFrame({siriys_1.name: siriys_1, siriys_2.name: siriys_2})
print(df_1)
print(20*'*')

excemple = pd.read_csv('Qwen_csv_20260201_4aqlnemng.txt', sep = ';')
excemple['<CLOSE_1>'] = excemple['<CLOSE>'].apply(lambda x : x*3)
print(excemple)
print('Минимальные значения')
print(f'<OPEN> {excemple['<OPEN>'].min()}')
print(f'<CLOSE {excemple['<CLOSE>'].min()}')
print(f'<VOL> {excemple['<VOL>'].min()}')
print('Максимальные значения')
print(f'<OPEN> {excemple['<OPEN>'].max()}')
print(f'<CLOSE> {excemple['<CLOSE>'].max()}')
print(f'<VOL> {excemple['<VOL>'].max()}')
print('Цель')
print(excemple['<CLOSE_1>'].describe())
print(20*'*')

excemple['<OPEN_min>'] = excemple['<OPEN>'].min()
excemple['<CLOSE_min>'] = excemple['<CLOSE>'].min()
excemple['<VOL_min>'] = excemple['<VOL>'].min()
excemple['<OPEN_max>'] = excemple['<OPEN>'].max()
excemple['<CLOSE_max>'] = excemple['<CLOSE>'].max()
excemple['<VOL_max>'] = excemple['<VOL>'].max()
excemple['<CLOSE_1_finish>'] = (755.7*2)
excemple['<OPEN_r>'] = excemple['<OPEN>'].rank(method='min', ascending=True)
excemple['<CLOSE_r>'] = excemple['<CLOSE>'].rank(method='min', ascending=True)
excemple['<HIGH_r>'] = excemple['<HIGH>'].rank(method='min', ascending=True)
excemple['<LOW_r>'] = excemple['<LOW>'].rank(method='min', ascending=True)
excemple['<VOL_r>'] = excemple['<VOL>'].rank(method='min', ascending=True)
excemple['<OPEN_f>251>'] = np.where(excemple['<OPEN>'] > 251, 'Подходит', 'Не подходит')
excemple['<CLOSE_f>'] = np.where(excemple['<CLOSE>'] > 232, 'Подходит', 'Не подходит')
excemple['<HIGH_f>'] = np.where(excemple['<HIGH>'] > 240, 'Подходит', 'Не подходит')
excemple['<LOW_f>'] = np.where(excemple['<LOW>'] > 229, 'Подходит', 'Не подходит')
excemple['<VOL_f>'] = np.where(excemple['<VOL>'] > 9500, 'Подходит', 'Не подходит')
print(excemple[['<OPEN>', '<OPEN_f>251>']])
print(20*'*')
def filter (x):
    if 251.5> x > 251 :
        return 'Good'
    elif x > 251.5:
        return 'Very Good'
    else:
        return 'Bad'
excemple['<OPEN_f_2>'] = excemple['<OPEN>'].apply(filter)
print(excemple[['<OPEN_f_2>', '<OPEN>']])
print(excemple.pivot_table(index = '<TIME>', columns='<VOL>', values='<OPEN>').fillna('*_*'))

excemple.to_excel('Pandas_3.xlsx', index=False, sheet_name='Pandas')