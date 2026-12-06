import pandas as pd 
import os 

bookings = pd.read_csv("messy/bookings_messy.csv")
print("bookings before:", len(bookings))
bookings = bookings.drop_duplicates()
bookings.columns = bookings.columns.str.strip().str.lower()
bookings.to_csv("clean/bookings_clean.csv" , index=False)
print("bookings after:" ,len(bookings))


customers = pd.read_csv("messy/customers_messy.csv")
print("customers before:", len(customers))
customers = customers.drop_duplicates()
customers.columns = customers.columns.str.strip().str.lower()
customers.to_csv("clean/customers_clean.csv" , index=False)
print("customers after:" ,len(customers))


payments = pd.read_csv("messy/payments_messy.csv")
print("payments before:", len(payments))
payments = payments.drop_duplicates()
payments.columns = payments.columns.str.strip().str.lower()
payments.to_csv("clean/payments_clean.csv" , index=False)
print("payments after:" ,len(payments))

print("done! 3 clean files converted")

