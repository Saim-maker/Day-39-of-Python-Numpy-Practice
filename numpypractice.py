import numpy as np
categories = np.array([
    "Cat", "Dog", "Bird", "Cat",
    "Dog", "Cat", "Bird", "Dog"
])
print(np.unique(categories))


import numpy as np
categories = np.array([
    "Cat", "Dog", "Bird", "Cat",
    "Dog", "Cat", "Bird", "Dog"
])
count = np.unique(categories,return_counts=True)
print(count)

import numpy as np
grades = np.array([
    85, 90, 75, 85, 90,
    60, 75, 100, 60, 85
])
print(np.unique(grades))
print(np.unique(grades,return_counts=True))
print(np.unique(max(grades)))

import numpy as np
rng = np.random.default_rng(10)
print(rng.integers(1, 101, size=10))

import numpy as np
rng = np.random.default_rng(10)
data = rng.random((5,3))
print(data.shape)

import numpy as np
rng = np.random.default_rng(10)
print(rng.integers(0, 2, 10))