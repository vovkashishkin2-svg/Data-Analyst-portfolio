import pandas as pd
import numpy as np

SEP = '*' * 20

data = {'Name': ['Gena', 'Petr', 'Juan'],
        'Age': [19, 21, 22],
        'Country': ['Russia', 'Russia', 'Kazakstan']}

df = pd.DataFrame(data, index=range(1, 4))
print(df)
print(SEP)

number = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
people = ['Vania', 'Gena', 'Petr', 'Juan', 'Vova', 'Dima', 'Grisha', 'Misha',
          'Ania', 'Vika', 'Lena', 'Varia', 'Nekita', 'Sony', 'Google']
siriys = pd.Series(people, index=number)
print(siriys)
print(SEP)

siriys_1 = pd.Series(['Juan', 'Vova', 'Dima', 'Grisha'], name='Names')
siriys_2 = pd.Series([4, 5, 6, 7], name='Numbers')
df_1 = pd.DataFrame({siriys_1.name: siriys_1, siriys_2.name: siriys_2})
print(df_1)
print(SEP)

quotes = pd.read_csv('Qwen_csv_20260201_4aqlnemng.txt', sep=';')
# в выгрузке заголовки в скобках <> — чищу один раз, чтобы не таскать их по всему коду
quotes.columns = quotes.columns.str.replace(r'[<>]', '', regex=True).str.strip()

quotes['CLOSE_1'] = quotes['CLOSE'] * 3  # умножаю колонку целиком, лямбда тут лишняя
print(quotes)

print('Минимальные значения')
print(f"OPEN: {quotes['OPEN'].min()}")
print(f"CLOSE: {quotes['CLOSE'].min()}")
print(f"VOL: {quotes['VOL'].min()}")
print('Максимальные значения')
print(f"OPEN: {quotes['OPEN'].max()}")
print(f"CLOSE: {quotes['CLOSE'].max()}")
print(f"VOL: {quotes['VOL'].max()}")

print('Цель')
print(quotes['CLOSE_1'].describe())
print(SEP)

for col in ['OPEN', 'CLOSE', 'VOL']:
    quotes[col + '_min'] = quotes[col].min()
    quotes[col + '_max'] = quotes[col].max()

# раньше тут было 755.7*2 руками — теперь считается из данных
quotes['CLOSE_1_finish'] = quotes['CLOSE'].max() * 2

for col in ['OPEN', 'CLOSE', 'HIGH', 'LOW', 'VOL']:
    quotes[col + '_r'] = quotes[col].rank(method='min', ascending=True)

# порог у каждой колонки свой, держу их в одном месте
limits = {'OPEN': 251, 'CLOSE': 232, 'HIGH': 240, 'LOW': 229, 'VOL': 9500}
for col, limit in limits.items():
    quotes[col + '_f'] = np.where(quotes[col] > limit, 'Подходит', 'Не подходит')

print(quotes[['OPEN', 'OPEN_f']])
print(SEP)


def rate_open(x):
    if 251.5 > x > 251:
        return 'Good'
    elif x > 251.5:
        return 'Very Good'
    else:
        return 'Bad'


quotes['OPEN_f_2'] = quotes['OPEN'].apply(rate_open)
print(quotes[['OPEN_f_2', 'OPEN']])

# по VOL колонок получается почти по числу уникальных объёмов —
# для отчёта группировал бы по дате/часу, тут просто демо pivot_table
print(quotes.pivot_table(index='TIME', columns='VOL', values='OPEN').fillna('*_*'))

quotes.to_excel('Pandas_3.xlsx', index=False, sheet_name='Pandas')
