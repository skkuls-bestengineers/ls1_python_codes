import pandas as pd

tips = pd.read_csv('./data/tips.csv')
tips['tip_pct'] = tips['tip'] / tips['total_bill']
print(tips.head())

def g_func(gdata, n=5, column='total_bill'):
    return gdata.sort_values(by=column, ascending=False).head(n)

result = tips.groupby('smoker').apply(g_func) #smoker Yes/NO 그룹 중 최다 지출 5명
print(result)
# 1) tips.groupby('smoker') -> 흡연/비흡연으로 그룹
# 2) .apply(g_func) -> 흡연 그룹 데이터가 gdata로 / 비흡연 그룹 데이터가 gdata로 (두번 넘어감)
# 3) g_func에는 그룹이 되어있는 dataframe이 넘어감 (gdata)

#apply의 장점 = 매개변수를 설정해줄 수 있음
result2 = tips.groupby('smoker').apply(g_func, n=3, column='tip_pct')
print(result2)
print()
print('3:')
result3 = tips.groupby('smoker').apply(g_func, 3, 'tip_pct')
print(result3)
