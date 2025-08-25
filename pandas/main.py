import pandas as pd

df = pd.read_csv("vgchartz-2024.csv")

def test1():
    print("\n\nDataset information:")
    print(df.info())

    print("\n\nDataset description:")
    print(df.describe())

    print("\n\nDataset columns:")
    print(df.columns)

    print("\n\nDataset shape:")
    print(df.shape)

    gtas = df[df["title"] == "Grand Theft Auto V"]
    print(gtas[["title", "total_sales", "console"]])

    #print(f"\n\ntest:\n{df['title']}")

    top_sales = df.nlargest(5, "total_sales")
    print("\ntopsales:\n", top_sales[["title", "total_sales", "console"]])

    sales_per_console = df.groupby("console")["total_sales"].sum()
    print("\nconsoles:\n", sales_per_console)

if __name__ == "__main__":
    test1()