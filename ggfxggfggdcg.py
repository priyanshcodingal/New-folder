import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 

np.random.seed(42)
years = list(range(1974, 2024))

def gen_temp(base,trend):
    return[round(base + trend*i + np.random.normal(0, 0.4),2)for i in range(50)]

data = {

"Year": years,

"Delhi": gen_temp(25.2, 0.035),

"London": gen_temp(11.3, 0.020),

"New_York": gen_temp(13.1, 0.022),

"Sydney": gen_temp(17.8, 0.018),

"Moscow": gen_temp(5.4, 0.030)

}

df = pd.DataFrame(data)
cities = ["Delhi", "London","New_York", "Sydney", "Moscow"]

for i in np.random.choice(df.index, 8, replace=False):
    df.loc[i, np.random.choice(cities)] = np.nan

print("before cleaning : ",df[cities].isnull().sum().sum())

df[cities] = df[cities].fillna(df[cities].mean())

print("After cleaning : ",df[cities].isnull().sum().sum())

print("city temperature analysis")
for city in cities:
    change = df[city].iloc[-1] - df[city].iloc[0]
    print(f"{city}:Avg = {df[city].mean():.2f}c," f"change = {change:.2f}c")

plt.figure(figsize=(10,5))
for city in cities:
    plt.plot(df["Year"], df[city], label = [city])

plt.title("temperature trends(1974 - 2024)")
plt.xlabel("year")
plt.ylabel("temperature")
plt.legend()
plt.grid()
plt.show()

df.to_csv("clarned_climate_dataset.csv", index=False)


