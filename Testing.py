import math
import numpy
import matplotlib.pyplot as plt
from scipy import stats
from sklearn.metrics import r2_score

#x = numpy.random.uniform(0.0, 5.0, 1000)# making random data set


#p = numpy.random.normal(5.0, 1.0, 1000)
#j = numpy.random.normal(10.0, 2.0, 1000)

#plt.scatter(p,j)
#plt.show()


#Linear regression example
#i = [5,7,8,7,2,17,2,9,11,4,12,9,6]
#j = [99,86,87,88,111,86,103,87,94,78,77,85,86]

#slope, intercept, r, p, std_err= stats.linregress(i,j)

#def myfunc(i):
 #   return slope * i+intercept

#mymodel= list(map(myfunc,i))
#predict speed of 10 year old car
#speed=myfunc(10)

#print(speed)

#plt.hist(p,100)
#plt.show()

#print(x)

#plt.hist(x,100)
#plt.show()

##Ex: Registered 18 cars as they pass by a tollbooth
##We have the car's speed and time of day the passing occurred
##x is day y is speed

x = [1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
y= [100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]

#drawing line of linear regression
mymodel = numpy.poly1d(numpy.polyfit(x,y,3))

#myLine = numpy.linspace(1,22,100)

#print(r2_score(y,mymodel(x)))

##predict speed of car that passes at time 17
speed = mymodel(17)
print(speed)

#plt.scatter(x,y)
#plt.plot(myLine,mymodel(myLine))
#plt.show()