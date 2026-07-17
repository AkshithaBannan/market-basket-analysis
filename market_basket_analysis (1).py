"""
Created on Fri Apr  5 18:09:24 2024
"""

#pip install apyori

import pandas as pd
df = pd.read_csv("Market_Basket_Optimisation.csv",header=None)
df


# [[a,b,c],[e,r,w],.....[a,b,c]]

trans = []
for i in range(0, 7501):
  trans.append([str(df.values[i,j]) for j in range(0, 20)])
trans



from apyori import apriori
'''
trans= []
for i in range(0, 7501):
    for j in range(0,19,1):
        trans.append(str(df.values[i,j]))
'''
trans[0]
trans[1]
trans[7500]


rules = apriori(transactions = trans, 
                min_support = 0.003, 
                min_confidence = 0.2, 
                min_lift = 3, 
                min_length = 2, 
                max_length = 2)


rules
results = list(rules)
results
len(results)

results[0]

#=========================================================================

results[0][1] # support
results[0][2][0][0] # base item
results[0][2][0][1] # add item
results[0][2][0][2] # confidence
results[0][2][0][3] # lift

a=[]
b=[]
c=[]
d=[]
e=[]


for i in range(0,9,1):
    a.append(results[i][1]) # support
    b.append(results[i][2][0][0]) # base item
    c.append(results[i][2][0][1]) # add item
    d.append(results[i][2][0][2]) # confidence
    e.append(results[i][2][0][3]) # lift

    
df=pd.concat([pd.DataFrame(b),
              pd.DataFrame(c),
              pd.DataFrame(a),
              pd.DataFrame(d),
              pd.DataFrame(e)],axis=1)

d1 = ['baseitem','additem', 'support','confidence','lift']
df.columns= d1
df































