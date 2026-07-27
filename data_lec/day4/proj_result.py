import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rc('font', family='Malgun Gothic')
data = pd.read_csv('./proj_data/total_data.csv')
print(data.columns)
data['문화인프라 종합'] = data['영화관 수'] + data['도서관 수'] + data['미술관 합계'] + data['체육관 합계']

target_data = data.loc[:, ['자치구','문화환경 만족도(종합) (점)','문화인프라 종합']]
target_data.sort_values(by='문화인프라 종합', inplace=True)
# print(target_data)

plt.figure(figsize=(8,6))

plt.scatter(target_data['문화인프라 종합'], target_data['문화환경 만족도(종합) (점)'])
plt.xlabel('자치구 문화인프라 수', size = 12)
plt.ylabel('문화환경 만족도', size = 12)
for i in range(len(target_data)): # 행 개수만큼 순회
    row = target_data.iloc[i] # 한 행씩 꺼내기
    name = row['자치구'] # 이름이 저장된 열
    x = row['문화인프라 종합'] # x좌표가 저장된 열
    y = row['문화환경 만족도(종합) (점)'] # y좌표가 저장된 열

    plt.text(x, y, name) # x 좌표, y좌표, 이름 순서로 input 지정
# 회귀선
slope, intercept = np.polyfit(target_data['문화인프라 종합'], target_data['문화환경 만족도(종합) (점)'], 1)
plt.plot(target_data['문화인프라 종합'], slope * target_data['문화인프라 종합'] + intercept, color='red', label='Regression Line', linestyle='dashed')
plt.legend()
plt.show()