import random
from matplotlib import pyplot as plt
x=[10]*10
y=[i for i in range(10)]
ap = {
        'arrowstyle': '->',
    }
plt.rcParams['text.usetex'] = False
# !!! Добавление аннотации
fg, ax = plt.subplots()
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
plt.xlabel("N")
plt.ylabel("Nоп")
ax.scatter(x, y, alpha=0.5)
plt.annotate(text="наихудшая выборка",xy=(10,9),xytext=(10.1,9.),arrowprops=ap)
plt.annotate(text="наилучшая выборка",xy=(10,1),xytext=(10.1,1.),arrowprops=ap)
plt.annotate(text="среднестатистическая выборка",xy=(10,7),xytext=(10.1,7.),arrowprops=ap)
plt.show()
max_range=50
x=range(2,max_range)
y=[i-2+random.random()*10 for i in range(2,max_range)]
fg, ax = plt.subplots()
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
plt.xlabel("N")
plt.ylabel("Nоп")
#plt.rcParams['text.usetex'] = True
ax.plot(x,y,label=r"$N_{оп}^{max}(N)$")
plt.plot([i for i in range(max_range)],[i*1.3 for i in range(max_range)],c="red",label="")
#plt.annotate(text="",xy=(40,40*1.3),xytext=(30,55),arrowprops=ap)
plt.legend()
plt.show()
