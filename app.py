
import pandas as pd
import pickle

# Step 1: Load the trained model
filename = 'model-reg-67130701702.pkl'   # โหลดจากไฟล์ในโฟลเดอร์เดียวกับ app.py
with open(filename, 'rb') as file:
    model = pickle.load(file)

# Step 2: Create new DataFrame for prediction
new_data = pd.DataFrame({
    'youtube': [50],
    'tiktok': [50],
    'instagram': [50]
})

# Step 3: Make predictions
predicted_sales = model.predict(new_data)
print(f"Estimated Sales: {predicted_sales[0]:.2f}")

