#!/usr/bin/env python
# coding: utf-8

# In[2]:


try:
    u=float(input("Enter the initial velocity:"))
    v=float(input("Enter the finnal velocity:"))
    a=0.0
    print("Acceleration:",((v-u)/2))
except ValueError:
    print("ENTER A VALID INPUT")


# In[ ]:




