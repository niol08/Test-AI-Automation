import pdfplumber
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def extract_data(path):
  data=[]
  
  with pdfplumber.open(path) as pdf:
   for page in pdf.pages:
    table=page.extract_table()
    if table:
     for row in table:
      cleaned_row=[item.strip() if item else '' for item in row]
      data.append(cleaned_row)
  return np.array(data)
 
pdf_path='./Question 3 - Program Application (Public).pdf'
data=extract_data(pdf_path)

if len(data) > 0:
    df = pd.DataFrame(data[1:], columns=data[0]) 
    df['Order Amount'] = df['Order Amount'].str.replace('$', '').str.replace(',', '').astype(float)
    
    john_doe_large_orders = df[
        (df['Customer Name'].str.lower().str.contains('john doe', na=False)) & 
        (df['Order Amount'] > 100)
    ]
    
    total_amount = john_doe_large_orders['Order Amount'].sum()
    
    country_revenue = df[df['Order Amount'] > 100].groupby('Country')['Order Amount'].sum()
    top_country = country_revenue.sort_values(ascending=False).head(1)
    
    large_orders = df[df['Order Amount'] > 100]
    average_amount = large_orders['Order Amount'].mean()

    country_revenue_50 = df[df['Order Amount'] > 50].groupby('Country')['Order Amount'].sum()
    
    plt.figure(figsize=(10, 6))
    country_revenue.plot(kind='bar')
    plt.title('Total Revenue by Country (Orders > $50)')
    plt.xlabel('Country')
    plt.ylabel('Revenue ($)')
    plt.xticks(rotation=45)

    print("\nJohn Doe orders over $100:")
    print(john_doe_large_orders)
    print(f"\nTotal amount for John Doe's orders over $100: ${total_amount:,.2f}")
    print("\nCountry with highest revenue (orders > $100):")
    print(f"{top_country.index[0]}: ${top_country.values[0]:,.2f}")
    
    print("\nAll countries revenue (orders > $100):")
    for country, revenue in country_revenue.items():
        print(f"{country}: ${revenue:,.2f}")
    print(f"\nAverage order amount for orders over $100: ${average_amount:,.2f}")
    
    for i, v in enumerate(country_revenue_50):
        plt.text(i, v, f'${v:,.0f}', ha='center', va='bottom')
    plt.tight_layout()
    plt.show()