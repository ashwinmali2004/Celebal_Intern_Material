import numpy as np
# a = np.array([[3,4],[1,2]])
# print(a)
# print(a.shape)

# print(a[0][0]) #[row,col]

# print(a[:,0]) #Slicing 1stCOl
# print(a[0,:]) #1stRow

# print(a.T) #Transpose the Array
# print(np.linalg.inv(a)) #Arrays mustbe r==c
# print(np.linalg.det(a))

# print(np.diag(a)) #diagonal or array
# c = np.diag(a)
# print(np.diag(c))  #diagonal except all zero

# Slicing
# print(a)
# # b = a[0,1]
# # b = a[0,:]
# # b = a[:,0]
# # b = a[-1,-1] #Last Row and Last Column
# print(b)

# a = np.array([[1,2],[3,4],[5,6]])
# print(a)

# bool_idx = a>2
# print(bool_idx)
# print(a[bool_idx]) #it will return only those elements that are true 
# #or
# print(a[a>2])

# print(np.where(a>2, a, -1))
# print(b)

# a = np.array([10,19,23,43,12,50])
# print(a)
# b=[1,3,5] #indexex
# print(a[b])

# # print all the even number
# even = np.argwhere(a%2==0).flatten()
# print(even)
# print(a[even])

# a = np.arange(1,7)
# print(a)
# print(a.shape)
# b = a.reshape((2,3))
# print(b)
# print(b.shape)
# c = a[:, np.newaxis] #changed the shape of data
# print(c)

# concatination
# a = np.array([[1,2],[3,4]])
# print(a)
# b = np.array([[5,6]])
# c = np.concatenate((a,b))
# d = np.concatenate((a,b), axis=None) #single array
# e = np.concatenate((a,b.T), axis=1) #new column
# print(c)
# print(d)
# print(e)

# a = np.array([1,2,3,4])
# b = np.array([5,6,7,8])
# # hstack vstack
# c = np.hstack((a,b))
# d = np.vstack((a,b))
# print(c)
# print(d)



# Broadcasting
# x = np.array([[1,2,3],[4,5,6],[1,2,3],[4,5,6]])
# a = np.array([1,0,1])
# y = x + a 
# print(y)



# DataScience Functions-->
# a = np.array([[1,2,3,4,5,6,78,89,9],[2,3,45,6,7,8,9,1,22]])
# print(a)
# print(a.sum())
# print(a.sum(axis=None))
# print(a.sum(axis=0)) #sum of each column
# print(a.sum(axis=1)) #sum of each row
# # mean(),var(),std(),min(), max().. and many more Data science functions



# DataTypes
# x = np.array([1,3,2])
# # x = np.array([1,3,2], dtype=np.int32) default giving the data type of your choice
# y = np.array([1.5,3.3,2.8])
# print(x)
# print(x.dtype)
# print(y.dtype)


# Copying
# a = np.array([1,2,3])
# b=a
# b[0]=42
# print(b)
# print(a)

# OutPut
# [42  2  3]
# [42  2  3]

# a = np.array([1,2,3])
# b = a.copy()
# b[0] = 42
# print(b)
# print(a)

# Output
# [42  2  3]
# [1 2 3]

 

# Generating Arrays
# a = np.zeros((2,3))
# print(a)

# a = np.ones((2,3))
# print(a)

# a = np.full((2,3), 5.0)
# print(a)

# # IdentityMatrix-->
# a = np.eye(3)
# print(a)

# a = np.arange(20)
# print(a)

# a = np.linspace(0,10,5)
# print(a)

a = np.random.random((3,2))
print(a)

a = np.random.randn(1000)
print(a)
print(a.mean(), a.var())

a = np.random.randint(10, size=(3,3))
print(a)

a = np.random.choice(5, size=10)
print(a)

a = np.random.choice([-8,-7,-6], size=10)
print(a)

