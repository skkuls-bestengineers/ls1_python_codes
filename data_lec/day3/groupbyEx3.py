import pandas as pd

tips = pd.read_csv('./data/tips.csv')
tips.info()

tips['tip_pct'] = tips['tip']/tips['total_bill']
print(tips.head())

#sex로 대분류 / smoker로 중분류
grouped = tips.groupby(['sex', 'smoker'])
grouped_pct = grouped['tip_pct']
print(grouped_pct.mean())
print()

print(grouped_pct.agg('mean')) #aggregation 에 mean 함수 이름 넣어서도 동일 기능
print()
print(grouped_pct.agg(['mean', 'std'])) #agg의 장점 - 함수를 한꺼번에 여러 개 사용 가능

print()
print(grouped_pct.agg([('gmean', 'mean'), 'std'])) #튜플로 함수를 감싸면 - key 이름으로 함수 결과값 열을 지정
print()

print(grouped.agg({'tip':'mean', 'size': 'sum'})) # 어떤 data에 어떤 함수를 적용할지 dict로 지정
print()
print(grouped.agg({'tip':[('gmean','mean'), 'std'], 'size': ['sum', 'sum', 'min']}))

# print(grouped.agg({'tip':('gmean','mean')})) - 오류 나는 이유 : .agg()에서 집계 이름 매핑 기능은 list 내부의 튜플 구조로 전달될 때만 작동
# 리스트 없이 튜플만 집어넣으면 이름을 바꾸라는 신호가 아니라 ('gmean', 'mean')이라는 연산 조합 하나를 통째로 적용해라라고 오해
print(grouped.agg({'tip':[('gmean','mean')]}))