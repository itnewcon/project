import pandas as pd

# Read files
df = pd.read_csv('raw_data/customer.csv')

filtered = df[ df['city'] == 'Pune' ]

filtered.to_csv('processed_data/output.csv', index=False )

print("Data processed successfully!")

