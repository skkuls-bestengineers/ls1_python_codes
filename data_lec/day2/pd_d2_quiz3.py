'''문제2: 온라인 쇼핑몰 주문 분석

온라인 쇼핑몰의 주문 데이터를 분석하는 프로그램을 작성하세요.

요구사항

1. `data`와 `order_ids`를 이용하여 DataFrame을 생성하고 인덱스 이름을 `주문번호`로 지정하세요.
2. `head()`, `info()`, `describe()`를 이용하여 주문 데이터의 기본 정보를 확인하세요.
3. `loc`를 이용하여 `O102`부터 `O105`까지의 고객명, 상품분류, 수량, 단가를 출력하세요.
4. `iloc`를 이용하여 앞에서부터 3개 주문의 수량, 단가, 배송일수를 출력하세요.
5. `수량 × 단가`를 계산하여 `주문금액` 열을 추가하세요. `apply()`를 사용하세요.
6. 주문금액이 500,000원 이상인 주문의 고객명, 상품분류, 주문금액을 출력하세요.
7. 배송일수가 4일 이상인 주문을 배송 지연 주문으로 판단하고 해당 주문의 전체 정보를 출력하세요.
8. 배송일수를 다음 기준으로 변환하여 `배송상태` 열을 추가하세요. `map()`을 사용하세요.

* 3일 이하: `정상`
* 4일 이상: `지연`

9. 전체 만족도 평균을 계산하세요. 결측값을 제외한 결과와 결측값을 포함한 결과를 모두 출력하세요.
10. 만족도를 `"4.80점"` 형식으로 변환하세요. 결측값은 `"미입력"`으로 표시하고 결과를 `만족도표시` 열에 추가하세요.
11. 상품분류는 오름차순, 주문금액은 내림차순으로 정렬하세요.
12. 원본 DataFrame을 유지하면서 `만족도` 열을 삭제한 새로운 DataFrame을 만드세요.'''

import pandas as pd
import numpy as np

data = {
    "고객명": ["김민수", "이서연", "박지훈", "최유진", "정하늘", "강도윤"],
    "상품분류": ["노트북", "모니터", "키보드", "노트북", "마우스", "모니터"],
    "수량": [1, 2, 3, 1, 2, 1],
    "단가": [1200000, 280000, 85000, 950000, 45000, 320000],
    "배송일수": [2, 5, 3, 6, 1, 4],
    "만족도": [4.8, 3.5, np.nan, 4.1, 4.7, np.nan]
}

order_ids = ["O101", "O102", "O103", "O104", "O105", "O106"]

#1 `data`와 `order_ids`를 이용하여 DataFrame을 생성하고 인덱스 이름을 `주문번호`로 지정하세요.
frame = pd.DataFrame(data, index=order_ids)
frame.index.name = '주문번호'
print(frame)

#2 `head()`, `info()`, `describe()`를 이용하여 주문 데이터의 기본 정보를 확인하세요.
print(frame.head())
print(frame.info())
print(frame.describe())

#3 loc`를 이용하여 `O102`부터 `O105`까지의 고객명, 상품분류, 수량, 단가를 출력하세요.
print(frame.loc['O102':'O105', '고객명':'단가'])

#4 `iloc`를 이용하여 앞에서부터 3개 주문의 수량, 단가, 배송일수를 출력하세요.
print(frame.iloc[:3, [2, 3, 4]])

#5 `수량 × 단가`를 계산하여 `주문금액` 열을 추가하세요. `apply()`를 사용하세요.
def f1(x):
    return x['수량'] * x['단가']

result = pd.DataFrame(frame.apply(f1, axis=1))
print(result)
frame['주문금액'] = result
print(frame)

#6 주문금액이 500,000원 이상인 주문의 고객명, 상품분류, 주문금액을 출력하세요.
target_mask = frame['주문금액'] >= 500000
print(target_mask)
print(frame.loc[target_mask, ['고객명', '상품분류', '주문금액']])

#7 배송일수가 4일 이상인 주문을 배송 지연 주문으로 판단하고 해당 주문의 전체 정보를 출력하세요.
target_mask2 = frame['배송일수'] >= 4
print(target_mask2)
print(frame.loc[target_mask2])

#8 배송일수를 다음 기준으로 변환하여 `배송상태` 열을 추가하세요. `map()`을 사용하세요.
def f2(x):
    if x<=3:
        return '정상'
    else:
        return '지연'

result2 = frame['배송일수'].map(f2)
frame['배송상태'] = result2
print(frame)

#9 전체 만족도 평균을 계산하세요. 결측값을 제외한 결과와 결측값을 포함한 결과를 모두 출력하세요.
print(frame['만족도'].mean())
print(frame['만족도'].mean(skipna=False))

#10 만족도를 `"4.80점"` 형식으로 변환하세요. 결측값은 `"미입력"`으로 표시하고 결과를 `만족도표시` 열에 추가하세요.
def f3(x):
    if pd.isnull(x):
        return '미입력'

    return f'{x:.2f}점'

result3 = frame['만족도'].apply(f3)
frame['만족도표시'] = result3
print(frame)

#11 상품분류는 오름차순, 주문금액은 내림차순으로 정렬하세요.
sorted_dframe = frame.sort_values(by=['상품분류', '주문금액'], ascending=[True, False])
print(sorted_dframe)

#12 원본 DataFrame을 유지하면서 `만족도` 열을 삭제한 새로운 DataFrame을 만드세요.
frame2 = frame.drop('만족도', axis=1) #frame.drop(columns='만족도')
print(frame2)