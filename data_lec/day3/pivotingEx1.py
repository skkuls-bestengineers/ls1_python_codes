#stack - column을 row으로 피벗시켜줌 / transpose와는 다름
#unstack - row를 column으로 피벗시킴

import pandas as pd
import numpy as np

frame = pd.DataFrame(np.arange(9).reshape(3,3),
                     index = pd.Index(['seoul', 'busan', 'incheon'], name='city'),
                     columns = pd.Index(['one','two','three'], name='number'))
#index나 column은 객체를 index로 지정돼있음 - pd.Index()로 우리가 직접 객체 생성 가능
# code 효율성이 증가됨 - 우리가 미리 꺼내서 전달해주기에
print(pd.Index(['seoul', 'busan', 'incheon'], name='city'))
print(frame)
print()

result = frame.stack()
print(result) #index가 2개인 Series가 됨 - Series에서 index는 여러개일 수 있음
print(type(result))
print(result.index)
print()

print('1')
print(result.unstack()) #unstack하면 가장 우측 index (level)를 돌려줌
print()
print('2')
print(result.unstack(level=0)) #0번 level이 column으로 피벗됨
print()
print('3')
print(result.unstack('city')) # 이름 기준으로도 피벗됨
print()

frame2 = pd.DataFrame({
    '이름': ['철수', '영희', '민수'],
    '수학': [70, 40, 90],
    '영어': [90, 88, 77],
    '과학': [98, 89, 90]
})

print(frame2)
print()
print(frame2.set_index('이름'))
print()
stacked = frame2.set_index('이름').stack()
print(stacked)
print(type(stacked))
print()
print(stacked.reset_index()) #index를 없애버림 - dataframe 형식으로 만들어짐
print()

reset_frame = stacked.reset_index()
reset_frame.columns = ['이름','과목','점수'] #컬럼명 지정된 dataframe 만들어냄
print(reset_frame)