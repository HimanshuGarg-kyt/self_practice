import numpy as np
import matplotlib.pyplot as plt
a = np.arange(0,100,11)
print(a.shape)

a = np.random.uniform(1,10,(2,3))
b =  np.random.uniform(1,10,(1,4))
print(a*b)