import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

tickets = {"russell_2000": "^RUT",
           "sp_small_600": "^SP600",
           "sp_mid_400": "^MID",
           "russell_mid": "^RMC"}

tickets = {"russell_2000": "^RUT",
           "sp_small_600": "^SP600",
           "sp_mid_400": "^MID",
           "russell_mid": "^RMC"}

data = {}

for name, ticket in tickets.items():
    data[name] = yf.download(
        ticket,
        start = "2010-01-01",
        auto_adjust = True)


russell = data["russell_2000"].head()
print(russell)
