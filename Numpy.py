import numpy as np
array=np.array([[["A","B"],["D","E"],["z"," "]]])
#array=array*2
word=array[0,0] +array[0,2]
print(word)
numbers=np.array([[1,2,3,4],
                                    [5,6,7,8],
                                    [9,10,11,12],
                                    [13,14,15,16]])
print(numbers[::-3])
#comparison opertator
score= np.array([100,56,88])
print(score >=100)
#agreget function 
array=np.array([[1,2,4],[6,7,8]])
print(np.sum(array))
print(np.square(array))
print(np.mean(array))
print(np.var(array))
#filtering
ages=np.array([[15,100,23,45],
[56,21,23,29]])
teenagers=ages[(ages <18) &(ages < 60)]
print(f"teenagers",teenagers)
adults=ages[ages>=18]
print(f"adults ",adults)
old=ages [ages >=60]
print (f"Adults" ,old)
#random number generator 
rg=np.random.default_rng()
print(rg.integers(1,90,size=(2,4)))
#generating float numbers
print(np.random.uniform())
ft=np.random.uniform(2.0,99.9,size=(2,4))
print(ft)
