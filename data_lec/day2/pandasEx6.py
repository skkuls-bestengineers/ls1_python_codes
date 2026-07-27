import pandas as pd
import numpy as np

frame = pd.DataFrame(np.random.randn(10000, 3),
                     columns=['서울', '부산', '인천'])
print(frame)
frame.iloc[:3, [1,2]] = np.nan
print(frame)

print(frame.mean()) #skipna가 default : True여서 값이 나옴
print(frame.mean(skipna=False)) #nan 포함 칼럼은 nan
print()

print(frame.describe()) #통계 수치에 대한 포괄적인 정보 제공
print()

frame.info() #외부 file로 받은 dataframe일 때 index, column 정보 제공 - data 초기 수령 시 찍어봐야 하는 함수
print()

print(frame.head(15)) #초기 15개 데이터
print(frame.tail()) #기본 5개