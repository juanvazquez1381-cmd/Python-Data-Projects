import yfinance as yf
import pandas as pd

def indices_frame(Tickets, start_date):
    """This function will place individual stock indices into its own DataFrame
    Object.

    Given a dictionary that containts a number of stock indices, this function will
    place each stock indice into a DataFrame to allow the user to conduct data analysis
    on each indice to look for trends, and give user a tool to better create and faciliate
    trading strategies or build portfolios.
    """

    data = {}

    for name, ticket in tickets.items():
        data[name] = yf.download(
        ticket,
        start = start_date,
        auto_adjust = True)

    return data
