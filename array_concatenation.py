import numpy as np

x = np.array([[3], [5], [7]])

y = np.array([[5], [7], [9]])

z = np.concatenate([x, y], axis=1)
print(z)

# Return
# array([[3, 5],
#        [5, 7],
#        [7, 9]])
