import numpy as np

# Random numbers from 1 to 100 :
rng = np.random.default_rng(seed=1)
print(rng.integers(low=0, high=101, size=(2, 3)))
print()

# For floating points values :
np.random.seed(seed=1)
print(np.random.uniform(low=-1, high=2, size=(3, 2)))
print()

# To shuffle the elements of array :
rng = np.random.default_rng()
array = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15])
rng.shuffle(array)
print(array)
print()

# To choice the fruit from the array :
fruits = np.array(['apple', 'banana', 'orange','pineapple','kiwi'])
fruit = np.random.choice(fruits)
print(f"Your Random fruit is: {fruit}")