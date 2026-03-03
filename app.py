import time
import numpy as np

# Number of elements
n = 1_000_000

# Python List Test
start_time = time.time()
python_list = list(range(n))
python_result = [x * 2 for x in python_list]
list_time = time.time() - start_time

# NumPy Array Test
start_time = time.time()
numpy_array = np.arange(n)
numpy_result = numpy_array * 2
numpy_time = time.time() - start_time

print("----- Execution Time Comparison -----")
print(f"Python List Time: {list_time:.6f} seconds")
print(f"NumPy Array Time: {numpy_time:.6f} seconds")