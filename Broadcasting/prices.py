# price=[100, 200, 300]

# discount=10 # 10%
# final_price=[]
# for p in price:
#   final_price=p-(p*discount/100)
#   final_price.append(final_price)
# print(final_price)  # Output: [90.0, 180.0, 270.0]

# its giving me this error because i am trying to append a float value to a list which is not possible in python
# TypeError: 'float' object is not iterable
# now using numpy
import numpy as np

price=np.array([100, 200, 300])
discount=10 # 10%
final_price=price-(price*discount/100)
print(final_price)  # Output: [270. 180.  90.]