import pandas as pd
import numpy as np

s1 = pd.Series([0,1], index=['a','b'])
s2 = pd.Series([2,3,4], index=['c','d','e'])
s3 = pd.Series([5,6], index=['f','g'])

print(s1)
print(s2)
print(s3)
print()
print(pd.concat([s1,s2,s3]),'\n') #concat 시 default axis = 0 - 행으로 붙임
print(pd.concat([s1,s2,s3], axis=1, sort=False),'\n') # 열로 붙임 - 축정보가 없으면 NaN으로 들어감

s12 = pd.Series([0,1], index=['a','b'])
s22 = pd.Series([2,3,4], index=['a','d','b'])
s32 = pd.Series([5,6], index=['f','g'])

print()
print(pd.concat([s12,s22,s32]),'\n') #concat 시 default axis = 0 - 행으로 붙임
print(pd.concat([s12,s22,s32], axis=1, sort=False),'\n')