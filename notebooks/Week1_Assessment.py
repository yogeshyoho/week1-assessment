#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np

marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 88, 95],
    [55, 60, 70]
])

print("Student averages:", np.mean(marks, axis=1))
print("Subject averages:", np.mean(marks, axis=0))

get_ipython().run_line_magic('timeit', 'np.mean(marks, axis=1)')


# In[ ]:




