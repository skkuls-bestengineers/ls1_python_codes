import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rc('font', family='Malgun Gothic')

# data = [5, 25, 50, 20]
# plt.pie(data) #pie 그래프의 data는 1차원 데이터만 가능 (numpy, Series ...)
# plt.show()

data = pd.read_csv('./plot_data/covid_data.csv',
                   index_col = '국가')
chartdata = data.loc[['독일', '프랑스', '중국', '영국'], '4월06일'] #Series data
print(chartdata)

mylabel = chartdata.index
print(mylabel) # index 객체에 str가 있음
# index 내부에 iterate 객체가 있어서 안에 있는 데이터를 가져다 쓰는 형식

mycolor = ['blue','#6aff00', 'yellow', '#ff113c'] # #을 붙여서 RGB로 색 설정도 가능

def getLabelFormat(pct, allvalues):
    absolute = int(pct / 100 * np.sum(allvalues))
    return f'{pct:.2f}%\n{absolute}명'

plt.figure(figsize = [8,8])
plt.pie(chartdata,
        labels = mylabel,
        startangle = 90, #디폴트는 가로선 / 90으로 하면 세로선을 기준으로 시작,
        colors = mycolor,
        autopct=lambda pct: getLabelFormat(pct, chartdata), #autopct로 이미 pie 자체에서 pct값을 찍어냄 - 그걸 함수로 넘기는 것
        textprops = dict(color='#cccccc', weight='bold',size=12), #text property들 수정 = dict 기반
        counterclock = False, #디폴트 는 반시계 방향으로 데이터 표현
        explode = (0, 0.1, 0, 0.3), # 강조하고 싶을 때 사용 - 중심으로부터 얼만큼 떨어뜨릴지 / 0.1 = 10% 떨어뜨리겠다
        shadow = True, #그림자 설정
        )

plt.legend(title='국가명', title_fontsize = 15, loc='best') #범례 설정
plt.xlabel('<국가명>', fontsize = 14)
# plt.ylabel('코로나 감염자 비율', fontsize = 14)

plt.show()