import streamlit as st
st.title("assignment#7")
name= st.text_input("enter ur name")
age= st.number_input("enter ur age",min_value=1,max_value=100)
gender= st.selectbox("select ur gender",["male","female","other"])
agree= st.checkbox("i agree to the terms and condition")
if st.button("submit"):
    if agree:
        st.success("form submitted successfully")
        st.write("user details")
        st.write("Name",name)
        st.write("age",age)
        st.write("gender",gender)
    else:
        st.warning("please agrre to T&C")
        
