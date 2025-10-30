import pickle 
import numpy as np
import streamlit as st
try:
    with open('Saving_3.pkl','rb')as f:
        model=pickle.load(f)
    print("Model Loaded well")
except:
    print("Model Not loaded")

st.title("Energy consumption prediction")
st.write("Fill the following to get predicted level")
#Building Type','Square Footage','Appliances Used','Number of Occupants
Type=st.selectbox("Building Type",['Industrial', 'Commercial', 'Residential'])
Footage=st.number_input("Square Footage")
Appliences=st.number_input("Appliences used")
Occupants=st.number_input("Numbers of Occupants")

building=0
if Type =='Industrial':
    building=0
if Type =='Commerci':
    building=1
if Type =='Residential':
    building=2

if st.button("Predict"):
    Data=np.array([[building,Footage,Appliences,Occupants]])
    Pred=model.predict(Data)
    st.success(f'Energy consumed will be {Pred[0]:.2f}W')