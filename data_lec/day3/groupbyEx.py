import pandas as pd

tips = pd.read_csv('./data/tips.csv')
tips['tip_pct'] = tips['tip'] / tips['total_bill']

# pivot table = group 형태보다 편하게 쓸 수 있는 함수
print(tips.pivot_table(values=['tip_pct', 'size'], #values 중에서 어떤 data를 취급할지 명시
                       index=['sex', 'smoker'],  #values 중에서 어떤 index를 취급할지 명시 (groupby)
                       aggfunc=['mean', 'std'])) #aggfunc 여러 개 가능

print()
print(tips.pivot_table(values=['tip_pct','size'],
                      index='day', #index 방향으로는 day로 group됨
                      columns='smoker', #column 방향으로는 smoker로 group됨
                      aggfunc='sum'))