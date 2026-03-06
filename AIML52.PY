import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data_jobs.csv")
clean_df = df.sample(frac=0.96, random_state=42)

print("Original rows:", len(df))
print("Updated:", len(clean_df))

df["salary_year_avg"].dropna().plot(kind="kde", label="Original")
clean_df["salary_year_avg"].dropna().plot(kind="kde", label="Updated")

plt.legend()
plt.title("Original vs Updated ")
plt.show()