import streamlit as st
 
num1=st.number_input("Enter First number")
num2=st.number_input("Enter Second number")
operator=st.selectbox("Choose one",["+","-","*","/","%"])
if operator=="+" and st.button("Submit"):
    st.write("Addition of two numbers: ",num1+num2)
elif operator=="-" and st.button("Submit"):
    st.write("Subtraction of two numbers: ",num1-num2)  
elif operator=="*" and st.button("Submit"):
    st.write("Multiplication of two numbers: ",num1*num2) 
elif operator=="/" and st.button("Submit"):
    st.write("Division of two numbers: ",num1/num2) 
elif operator=="%" and st.button("Submit"):
    st.write("Modulo of two numbers: ",num1%num2)  
                 
