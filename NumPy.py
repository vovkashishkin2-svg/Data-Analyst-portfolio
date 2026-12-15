import numpy as np
import random

list = [1,2,3,4,5,6,7,8,9]
list_np = np.array(list)
print(list_np)
print('*'*20)
list_np = list_np.reshape(3,3)
print(list_np)
print('*'*20)
print(list_np[:,0])
print('*'*20)
print(np.where(list_np>3,'Не ноль','Ноль'))
print('*'*20)
list_np = list_np.ravel()
print('*'*20)
great = ['a','b','c','d','e','f','g','h', 'j']
great = np.array(great)
print(np.concatenate([great, list_np]))
print('*'*20)
a3 = np.stack((great,list_np), axis=1)
a3 = np.stack((great,list_np), axis=1)
print(a3)
np.save('../111.npy', a3)
new = np.load('../111.npy')
new = np.array(new)
new = np.column_stack((new, list_np))
print(new)
np.savetxt('../new.txt', new, delimiter=',', fmt='%s')
new = np.loadtxt('../new.txt', delimiter=',', dtype=str)
print(new)



