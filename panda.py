
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the file, explicitly giving headers to fix the alignment issue
column_names = ['date', 'datetime', 'cash_type', 'card', 'money', 'coffee_name']
df = pd.read_csv('index_1.csv', names=column_names, skiprows=1)

# 2. Clean up any extra spaces in column values
df.columns = df.columns.str.strip()

# 3. Force the money column to be a decimal number 
df['money'] = pd.to_numeric(df['money'], errors='coerce')

# 4. Group by date to find total money made each day
daily_revenue = df.groupby('date')['money'].sum().reset_index()

# 5. Plot the correct chart
daily_revenue.plot(x='date', y='money', kind='line', marker='o', color='brown', figsize=(10, 5))

# 6. Customize the visuals
plt.title('Total Daily Revenue')
plt.xlabel('Date')
plt.ylabel('Total Earnings ($)')
plt.grid(True)
plt.tight_layout()
plt.show()
