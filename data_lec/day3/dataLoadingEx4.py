import pandas as pd

frame = pd.read_json('./data/students_result.json',
                     encoding = 'utf-8') #json 파일은 encoding 형식을 명시하는 게 중요 (주로 utf-8)
print(frame) # json 내 key 값을 무조건 column으로 잡음

#stack - column을 row으로 삽입시켜줌 / transpose와는 다름
#unstack - row를 column으로 피벗시킴