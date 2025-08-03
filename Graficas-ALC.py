# -*- coding: utf-8 -*-
"""
Created on Thu Jun  3 10:26:33 2021

@author: cesar
"""

import pandas as pd
import matplotlib.pyplot as plt
df = pd.DataFrame({"Alcaldia":["GAM","COYOACAN","MIGUEL .H"],
                   "2018":[25,29,22],
                   "2019":[21,35,31],
                   "2020":[39,45,18]})
                   
fig, ax = plt.subplots()
df.plot(x = "Alcaldia", y = "2018", ax = ax)
df.plot(x = "Alcaldia", y = "2019", ax = ax)
df.plot(x = "Alcaldia", y = "2020", ax = ax)
plt.title("Violencia de genero por alcaldia") 
plt.show()
