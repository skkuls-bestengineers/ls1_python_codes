'''
문제 1: 온라인 쇼핑몰 주문 분석

온라인 쇼핑몰의 고객 정보와 1월·2월 주문 데이터를 통합하여 매출 현황을 분석하는 프로그램을 작성하세요.

제공 파일

* ./data/customers.json
* ./data/orders_jan.csv
* ./data/orders_feb.csv

요구사항

1. `customers.json`은 `read_json()`, 두 주문 파일은 `read_csv()`로 불러오세요.
2. 1월과 2월 주문 데이터에 각각 `주문월` 열을 추가하세요.
3. `concat()`을 이용하여 두 주문 데이터를 하나로 합치세요.
4. 고객번호를 기준으로 주문 데이터와 고객 데이터를 `merge()`하세요.
5. `수량 × 단가`를 계산하여 `주문금액` 열을 추가하세요.
6. `pd.cut()`을 이용하여 고객의 나이를 `20대`, `30대`, `40대`, `50대 이상`으로 구분하세요.
7. 지역별 주문금액 합계·평균과 주문 건수를 계산하세요.
8. 상품분류별 주문금액 합계·평균·최댓값과 판매 수량 합계를 계산하세요.
9. 연령대와 상품분류별 주문금액 평균을 계산하세요.
10. 각 상품분류에서 주문금액이 가장 큰 주문을 2개씩 출력하세요. `groupby()`와 `apply()`를 사용하세요.
11. 상품분류를 행, 주문월을 열로 하는 월별 매출표를 만드세요.
12. 월별 매출표에 `stack()`을 적용하여 `상품분류`, `주문월`, `매출액` 구조로 변환하세요.
13. 전체 주문을 주문금액 기준으로 내림차순 정렬하세요.
'''
import pandas as pd
import numpy as np
# 1. `customers.json`은 `read_json()`, 두 주문 파일은 `read_csv()`로 불러오세요.
customers = pd.read_json('./data/customers.json', encoding='utf-8')
orders_jan = pd.read_csv('./data/orders_jan.csv')
orders_feb = pd.read_csv('./data/orders_feb.csv')

print(customers.head())
print(orders_jan.head())
print(orders_feb.head())

# 2. 1월과 2월 주문 데이터에 각각 `주문월` 열을 추가하세요.
orders_jan['주문월'] = '1월'
orders_feb['주문월'] = '2월'
print(orders_jan.head())
print(orders_feb.head())

print('3')
#3. `concat()`을 이용하여 두 주문 데이터를 하나로 합치세요. / 1월과 2월 데이터 형식이 동일하니 가능
# orders = pd.concat([orders_jan, orders_feb]) 만 했을 때 맨 뒷부분 인덱스가 2월 기준임 / 1월 인덱스가 고려되지 않음

orders = pd.concat(
    [orders_jan, orders_feb],
    ignore_index=True # -> concat할 때 기존 index를 사용해버리면 혼란 - ignore_index 쓰는 게 좋음
)

print(orders.head())
print(orders.tail())

# 4. 고객번호를 기준으로 주문 데이터와 고객 데이터를 `merge()`하세요.
merged_data = pd.merge(customers, orders, on='고객번호')
print(merged_data.head())

# 5. `수량 × 단가`를 계산하여 `주문금액` 열을 추가하세요.

merged_data['주문금액'] = merged_data['수량'] * merged_data['단가']
# result = merged_data.apply(lambda x: x['수량']*x['단가']) 왜 안 되지
print(merged_data.head())

# `6 pd.cut()`을 이용하여 고객의 나이를 `20대`, `30대`, `40대`, `50대 이상`으로 구분하세요.
bins = [20, 30, 40, 50, 100]
cdata = pd.cut(merged_data['나이'], bins=bins, right=False,
               labels=['20대', '30대', '40대', '50대 이상'])
merged_data['연령대'] = cdata
print(cdata.value_counts())
print(merged_data[["고객명", "나이", "연령대"]].drop_duplicates()) #중복처리 작업 필요
print(cdata.value_counts())
print(merged_data.head())

# 7. 지역별 주문금액 합계·평균과 주문 건수를 계산하세요.

grouped = merged_data.groupby('지역')
print(grouped['주문금액'].mean())
print(grouped['주문금액'].sum())
print(grouped['주문금액'].count()) #그냥 grouped.count()는 열이 다 나옴

''' answer 방식:
region_result = merged.groupby("지역").agg(
    주문금액합계=("주문금액", "sum"),
    주문금액평균=("주문금액", "mean"),
    주문건수=("주문번호", "count")
)

print("지역별 주문 분석")
print(region_result)'''
# 8. 상품분류별 주문금액 합계·평균·최댓값과 판매 수량 합계를 계산하세요.

grouped2 = merged_data.groupby('상품분류')
print(grouped2['주문금액'].sum())
print(grouped2['주문금액'].mean())
print(grouped2['주문금액'].max())
print(grouped2['수량'].sum())
'''
category_result = merged.groupby("상품분류").agg(
    주문금액합계=("주문금액", "sum"), - 이전에는  grouped_pct.agg([('이름', 'mean'), 'std'])) #튜플로 함수를 감싸면 - key 이름으로 함수 결과값 열을 지정
    주문금액평균=("주문금액", "mean"), - 이건 dictionary 형태로 이름 = ('데이터', '적용함수')도 가능
    최대주문금액=("주문금액", "max"),
    판매수량합계=("수량", "sum")
)

print("상품분류별 주문 분석")
print(category_result)'''
# 9. 연령대와 상품분류별 주문금액 평균을 계산하세요.
grouped3 = merged_data.groupby(['연령대', '상품분류'])
group3_pct = grouped3['주문금액']
print(group3_pct.mean())

# 10. 각 상품분류에서 주문금액이 가장 큰 주문을 2개씩 출력하세요. `groupby()`와 `apply()`를 사용하세요.
def g_func(gdata, n=2, column='주문금액'):
    return gdata.sort_values(by=column, ascending=False).head(n) #.copy() 붙이면 좋음 -> 원본 훼손 방지

result = merged_data.groupby('상품분류').apply(g_func)
print(result)
print()
# 11. 상품분류를 행, 주문월을 열로 하는 월별 매출표를 만드세요.
monthly_grouped = merged_data.groupby(['상품분류', '주문월'])['주문금액']
monthly_sales = monthly_grouped.sum() #Series 형태임 -> unstack 해서 열을 행으로 올려야
new_monthly = monthly_sales.unstack(fill_value=0) #dataframe 형태 생성
print(new_monthly.head(), '!!!!!!!!')
new_monthly = new_monthly.reindex(
    columns=['1월', '2월'],
    fill_value=0
)
print(new_monthly.head(), '!!!!!!!!')

# 12. 월별 매출표를 긴 형태로 변환
long_sales = new_monthly.stack()
long_sales = long_sales.reset_index(name='매출액')
print("긴 형태의 월별 매출 데이터")
print(long_sales)
#아이고~~~~~# 13. 주문금액 내림차순 정렬
sorted_orders = merged_data.sort_values(by='주문금액', ascending=False)
print(sorted_orders)