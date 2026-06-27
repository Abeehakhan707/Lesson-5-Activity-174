import matplotlib.pyplot as plt
import numpy as np

Day = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
New_Births = [12, 15, 11, 9, 1, 9, 21]

plt.plot(
    Day,
    New_Births,
    color='purple',
    marker='D',
    linestyle='solid',
    linewidth=1,
    markerfacecolor='yellow',
    markeredgecolor='black'
)

plt.title('Birth Rate Data of July')
plt.xlabel('Day')
plt.ylabel('New Births')

plt.show()


Day = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
New_Births = [17, 5, 2, 11, 1, 8, 29]

plt.plot(
    Day,
    New_Births,
    color='green',
    marker='d',
    linestyle='solid',
    linewidth=1,
    markerfacecolor='yellow',
    markeredgecolor='black'
)

plt.title('Birth Rate Data of August')
plt.xlabel('Day')
plt.ylabel('New Births')

plt.show()

x = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
y1 = [12, 15, 11, 9, 1, 9, 21]
y2 = [17, 5, 2, 11, 1, 8, 29]

plt.plot(x,y1,linestyle='dashed',marker='p', markerfacecolor='pink', markeredgecolor='blue', label='July')
plt.plot(x,y2,linestyle='solid',marker='h', markerfacecolor='orange', markeredgecolor='blue', label='August')
plt.title('Birth Rate Data')
plt.xlabel('Days')
plt.ylabel('New Births')
plt.legend()
plt.show()


import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 11)
y = 6 * x**2 + x + 1

plt.plot(
    x,
    y,
    color='blue',
    marker='o',
    linestyle='solid',
    linewidth=2,
    markerfacecolor='yellow',
    markeredgecolor='black',
    label='y = 6x² + x + 1'
)

plt.title('Graph of y = 6x² + x + 1')
plt.xlabel('Values of x')
plt.ylabel('Values of y')
plt.xticks(x)
plt.grid(True)
plt.legend()
plt.show()

