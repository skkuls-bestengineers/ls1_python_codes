from traceback import print_tb

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rc('font', family='Malgun Gothic')

data = pd.read_csv('./plot_data/covid_data.csv',
                   index_col='국가')

chartdata = data['4월06일'] #Series 객체
print(chartdata)
colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k']
plt.figure(figsize = (9,6))
plt.bar(chartdata.index, chartdata,#index (국가)를 x data로 사용 / y를 chartdata
        color = colors, alpha = 0.8) #color 설정, alpha로 투명도
plt.xlabel('국가명', fontsize=15) #x 라벨과 글씨 크기
plt.ylabel('발생 수', fontsize=15)
plt.title('국가별 코로나 발생 건 수 (4월 6일)', fontsize=20)


ratio = chartdata / chartdata.sum() * 100
print(ratio)

for idx in range(chartdata.size):
    #해당하는 차트 데이터의 크기만큼 iterate
    ratioVal = f'{ratio.iloc[idx]:.2f}%'
    plt.text(x=idx, y=chartdata.iloc[idx]/2, # x, y 는 텍스트 위치 - y를 chartdata.iloc[idx]/2 하면 막대 중심에 적힘
             s=ratioVal, ha='center', fontsize=8) #bar에다 텍스트 적음 , s= string , 그려지는 중심점 - center
    value = format(chartdata.iloc[idx], ',')+'건'
    plt.text(x=idx, y=chartdata.iloc[idx]+2000,
             s=value, ha='center', fontsize=8)

meanval = chartdata.mean()
meantext = f'평균: {int(meanval)}건%'
plt.axhline(y=meanval, color='r', lw=1, linestyle='--')
plt.text(x=chartdata.size -1, y=meanval+3000,
         s=meantext, ha='center', fontsize=8)
plt.show()