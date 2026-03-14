import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

st.title("🏠 House Price Prediction AI")

st.write("This AI predicts house price based on house features.")

# Load dataset
data = pd.read_csv("house_data.csv")

# Convert yes/no columns
yes_no_cols = [
    'mainroad','guestroom','basement',
    'hotwaterheating','airconditioning','prefarea'
]

for col in yes_no_cols:
    data[col] = data[col].map({'yes':1,'no':0})

# Convert furnishingstatus
data['furnishingstatus'] = data['furnishingstatus'].map({
    'furnished':2,
    'semi-furnished':1,
    'unfurnished':0
})

# Features and target
X = data.drop("price",axis=1)
y = data["price"]

# Train model inside app
model = LinearRegression()
model.fit(X,y)

st.sidebar.header("Enter House Details")

area = st.sidebar.number_input("Area (sq ft)",500,10000,2000)
bedrooms = st.sidebar.slider("Bedrooms",1,10,3)
bathrooms = st.sidebar.slider("Bathrooms",1,5,2)
stories = st.sidebar.slider("Stories",1,4,2)

mainroad = st.sidebar.selectbox("Main Road",["yes","no"])
guestroom = st.sidebar.selectbox("Guest Room",["yes","no"])
basement = st.sidebar.selectbox("Basement",["yes","no"])
hotwaterheating = st.sidebar.selectbox("Hot Water Heating",["yes","no"])
airconditioning = st.sidebar.selectbox("Air Conditioning",["yes","no"])

parking = st.sidebar.slider("Parking Spaces",0,3,1)

prefarea = st.sidebar.selectbox("Preferred Area",["yes","no"])

furnishingstatus = st.sidebar.selectbox(
    "Furnishing Status",
    ["furnished","semi-furnished","unfurnished"]
)

# Convert inputs
mainroad = 1 if mainroad=="yes" else 0
guestroom = 1 if guestroom=="yes" else 0
basement = 1 if basement=="yes" else 0
hotwaterheating = 1 if hotwaterheating=="yes" else 0
airconditioning = 1 if airconditioning=="yes" else 0
prefarea = 1 if prefarea=="yes" else 0

furnishing_map = {
    "furnished":2,
    "semi-furnished":1,
    "unfurnished":0
}

furnishingstatus = furnishing_map[furnishingstatus]

# Prediction
if st.button("Predict Price"):

    input_data = pd.DataFrame({
        'area':[area],
        'bedrooms':[bedrooms],
        'bathrooms':[bathrooms],
        'stories':[stories],
        'mainroad':[mainroad],
        'guestroom':[guestroom],
        'basement':[basement],
        'hotwaterheating':[hotwaterheating],
        'airconditioning':[airconditioning],
        'parking':[parking],
        'prefarea':[prefarea],
        'furnishingstatus':[furnishingstatus]
    })

    prediction = model.predict(input_data)

    st.success(f"🏠 Estimated House Price: ₹{int(prediction[0]):,}")