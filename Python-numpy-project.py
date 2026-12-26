import numpy as np

#Multiplication by 2 with simple python list  and exrtact even numbers 
list1 = [86,67,44,78,35,97,18,59]
result = [x*2 for x in list1 if(x%2==0)]
print("Double of just even numbers = ",result)   
#Multiplication by 2 with numpy array and extract even numbers 
num= [86,67,44,78,35,97,18,59]
arr1 = np.array(num)
result = arr1[arr1% 2 == 0] * 2
print(result)