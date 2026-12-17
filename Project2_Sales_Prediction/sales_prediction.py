import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# 1. Create sample sales data (last 12 months Ad Spend and Sales)
data = {
    'Month': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    'Ad_Spend': [1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 5500, 6000, 6500],
    'Sales': [12000, 15500, 18000, 22000, 25500, 29000, 31500, 36000, 39500, 43000, 46500, 50000]
}
df = pd.DataFrame(data)
df.to_csv('sales_data.csv', index=False)

# 2. Train the Linear Regression model (learn Sales from Ad_Spend)
X = df[['Ad_Spend']]
y = df['Sales']

model = LinearRegression()
model.fit(X, y)

# 3. Predict future sales for Ad Spend of 7000, 8000, and 9000 INR
future_ads = pd.DataFrame({'Ad_Spend': [7000, 8000, 9000]})
predicted_sales = model.predict(future_ads)

future_df = future_ads.copy()
future_df['Predicted_Sales'] = predicted_sales.round(2)
future_df.to_excel('sales_predictions.xlsx', index=False)

print("=== Last 12 Months Data ===")
print(df)
print("\n=== Next 3 Months Sales Prediction ===")
print(future_df)

# 4. Create and save the chart as an image
plt.figure(figsize=(8, 5))
plt.scatter(df['Ad_Spend'], df['Sales'], color='blue', label='Actual Sales')
plt.plot(df['Ad_Spend'], model.predict(X), color='red', label='Trend Line')
plt.scatter(future_ads['Ad_Spend'], predicted_sales, color='green', marker='x', s=100, label='Future Predictions')
plt.title('Sales Prediction based on Ad Spend')
plt.xlabel('Ad Spend (INR)')
plt.ylabel('Sales (INR)')
plt.legend()
plt.grid(True)
plt.savefig('sales_prediction_chart.png')
print("\nSaved: sales_data.csv, sales_predictions.xlsx, and sales_prediction_chart.png")