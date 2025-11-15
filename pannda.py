import pandas as pd
import numpy as np
examdata={'name' : ['mahi','vruddhi','niku','myna','shanaya','praju','sams','samu','hershys','brainna'],
          'score' : [12,12.8,15,12,np.nan,12,16,13,13,15],
         'attempts' : [1,2,3,3,2,1,2,3,4,2],
         'qualify' : ['yes','yes','no','yes','yes','no','no','yes','yes','no']}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
df = pd.DataFrame(examdata, index=labels)
print("summary of the basic info abt th data frame n its data : ")
print(df.info())

