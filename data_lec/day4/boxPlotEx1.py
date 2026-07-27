import matplotlib.pyplot as plt
import numpy as np

np.random.seed(0)

# data = np.random.randn(10000) #표준정규분포 기반 data
# plt.boxplot(data)
# plt.show()

N = 500
normal1 = np.random.normal(loc=100, scale=15, size=N) #평균 100, std 15, N개
normal2 = np.random.normal(loc=88, scale=30, size=N)

fig = plt.figure(figsize=(9,7))
plt.boxplot([normal1, normal2],
            tick_labels=['normal1', 'normal2'], #x축에 라벨값 지정
            vert=False, #박스 그래프가 가로로 누워서 나옴
            showmeans=True, #평균값이 같이 나옴
            )
plt.show()