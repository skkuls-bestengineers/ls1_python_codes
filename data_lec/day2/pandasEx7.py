import pandas as pd
import numpy as np

np.random.seed(0)

frame = pd.DataFrame(np.random.randn(4,3),
                     columns=['seoul', 'busan', 'incheon'],
                     index=['kim', 'lee', 'choi', 'oh'])
print(frame)
print()

def func1(x):
    # print('x.max='+str(x.max()))
    # print('x.min='+str(x.min()))
    return x.max() - x.min()

#apply의 조건 - Dataframe/Series에 사용 가능
result = frame.apply(func1, axis=0) #axis=0은 default - Dataframe에 축에 해당하는 값 (axis=0이니 칼럼))을 func1에다 넣음
print(result)
#scalar 값이 넘어왔으니 series가 결과값
result2 = frame.apply(func1, axis=1) #행 기준으로 전달
print(result2)

def func2(x):
    return pd.Series([x.mean(), x.std(), x.min(), x.max()],
                     index=['mean', 'std', 'min', 'max'])

#series값이 넘어왔으니 dataframe이 결과값
result3 = frame.apply(func2, axis=0)
print(result3)

result4 = frame.apply(func2, axis=1)
print(result4)
#
# def func3(x):
#     return print(x.min(), x.max())
# frame.apply(func3, axis=0)

# data형이 str등 다르면 안 됨
# frame['nara'] = ['korea', 'india', 'america', 'korea']
# print(frame)
# print(frame.apply(func1, axis=0))
f1 = lambda x:x.max() - x.min()
result5 = frame.apply(f1, axis=0)
print(result5)
result6 = frame.apply(lambda x:x.max() - x.min(), axis=0) #익명함수
print(result6)
print()

sd1 = frame['seoul']
print(sd1)
print()

def func3(x):
    return f'{x:.2f}'
result7 = frame['seoul'].apply(func3) #Series는 축 정보 필요없음 - Series의 data 하나하나가 함수로 넘어감
print(result7)
print()

#map은 series 객체에서만 사용 가능
result8 = sd1.map(func3)
print(result8)