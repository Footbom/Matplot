import sys
import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np
from tabulate import tabulate

df =  pd.read_csv(r"c:\Users\USER\Downloads\FAOSTAT.csv")
print(df.columns)
df =  pd.read_csv(r"c:\Users\USER\Downloads\FAOSTAT.csv", usecols=['Year', 'Area','Value','Item'])

Ivory_coast = df[(df["Area"] == "Côte d'Ivoire") & (df["Element"] == "Production")]

Ghana = df[(df["Area"] == "Ghana") & (df["Element"]=="Production") ]
print(tabulate(Ghana, headers="keys", tablefmt='grid'))
print(tabulate(Ivory_coast, headers="keys", tablefmt='grid'))

def plot_bargraph():
    plt.figure(figsize = (10,6))

    plt.bar(Ghana["Year"], Ghana["Value"], width=0.4, label ="Ghana", align= "edge")
    plt.bar(Ivory_coast["Year"], Ivory_coast["Value"], width =-0.4 , label = "Cote d'Ivoire", align = "edge")
    plt.xlabel("Year")
    plt.ylabel("production(tonnes)")
    plt.title("Cocoa Production by Year")
    plt.legend()
    plt.show()

def main():
    plot_bargraph()

    return 0 


if __name__ == '__main__':
    sys.exit(main())