import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("chord-fingers.csv", sep=";")
df.head(10)

print(type(df))
df.dtypes

len(df)

As = df.groupby("CHORD_TYPE")
print(f"Different chord types: {len(As)}")

roots = df.groupby("CHORD_TYPE").size().sort_values(ascending=False)
print(roots)

roots.plot(kind="barh")
plt.savefig('bar.png')

roots.plot(kind="pie")
plt.savefig('pie.png')

def get_chords():
    return roots