# %%
%matplotlib inline
import pandas as pd
import matplotlib.pyplot as plt
plt.style.use("dark_background")

bookings = pd.read_csv("../messy/bookings_messy.csv")
payments = pd.read_csv("../messy/payments_messy.csv")
# %%
bookings["area"].value_counts().head(5).plot(kind="bar", color="green")
plt.title("top 5 area")
plt.show()

# %%
payments["method"].value_counts().plot(kind="bar", color="cyan")
plt.title("payments method")
plt.show()

# %%
plt.bar(["before" , "aftere"] , [8133, 8073], color=["purple","grey"])
plt.title("before vs after cleaning")
plt.show() 



# %%