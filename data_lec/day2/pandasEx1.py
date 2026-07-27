import pandas as pd

#pd.Series(python의 list나 tuple range ndarray (=Sequence형 객체들)을 넣을 수 있음)
sd1 = pd.Series([4, -7, 9, 3])
print(sd1) #자동 생성 idx와 data가 출력 = idx 지정도 가능
print()

sd2 = pd.Series([4, -7, 9, 3], index=['a', 'b', 'c', 'd'])
print(sd2) #idx가 지정됨
print()

sd3 = pd.Series([4, -7, 9, 3], index=['a', 'b', 'a', 'd'])
print(sd3) #중복 idx도 가능

print(sd3['d'])
print(sd3[['d', 'b']])
print(sd3['a'])
print()

print(sd3 * 3)
print()
print(sd3 > 3)
print()
print(sd3[sd3 > 3])
print()

import numpy as np
print(np.square(sd3)) # 얘보다 그냥 pandas에서 제공하는 함수 쓰는 게 좋긴 함 - ndarray이기에 연산 가능
print()

ddata = {'ohio':2000, 'texas':4300, 'utah':1000}
print(ddata)
print()
print(pd.Series(ddata)) #dict의 key값을 idx로ㅡvalue를 data로 매칭됨

