import streamlit as st
import pandas as pd
import pickle

st.title("Bank Loan Prediction")
dbfile = open("SvcModel.pickle", 'rb')
model = pickle.load(dbfile)

age = st.number_input("Enter Your Age = ", 18, 60)
exp = st.number_input("Enter your experience =", 0, 50)
income = st.number_input("Enter your income = ", 5, 230)
fam = st.number_input("Enter our family member =", 0,5)
edu = st.selectbox("Enter your education level 1 for Bachelor's 2 for Master's and 3 for PHD =", [1,2,3])
mortgage = st.number_input("Enter your mortgage amount=", 0,700)
per_loan = st.selectbox("Enter if you have any personal loan or not 0 if No anf 1 if Yes =", [0,1])
sec_acc = st.selectbox("Enter if you have any securities account or not 0 if No anf 1 if Yes =", [0,1])
cd_acc = st.selectbox("Enter if you have any cd account or not 0 if No anf 1 if Yes =", [0,1])


if st.button('Submit'):
    # Create DataFrame from inputs
    df = pd.DataFrame({
        'Age': [age],
        'Experience': [exp],
        'Income': [income],
        'Family': [fam],
        'Education': [edu],
        'Mortgage': [mortgage],
        'Personal_Loan': [per_loan],
        'Securities_Account': [sec_acc],
        'CD_Account': [cd_acc]
    })
    
    # Make prediction
    result = model.predict(df)
    st.subheader("Prediction Result")
    if result[0] == 1:
        st.success("✅ Your Loan is Approved")
    else:
        st.error("❌ Your Loan is Not Approved")
    