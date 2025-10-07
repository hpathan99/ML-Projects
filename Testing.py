import math
import numpy
import matplotlib.pyplot as plt

x = numpy.random.uniform(0.0, 5.0, 1000)# making random data set


p = numpy.random.normal(5.0, 1.0, 1000)
j = numpy.random.normal(10.0, 2.0, 1000)

plt.scatter(p,j)
plt.show()

#plt.hist(p,100)
#plt.show()

#print(x)

#plt.hist(x,100)
#plt.show()
