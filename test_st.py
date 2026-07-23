import streamlit as st

st.title("My First Streamlit App")
st.write("Hello! Welcome to my first Streamlit app!")
st.title("This is a title")
st.header("This is a header")
st.subheader("This is a sub header")
st.write("This is a normal text")
st.markdown("This is **bold** text using markdown")

name=st.text_input("enter your name:")
st.write("hello",name)
age=st.number_input("enter your age:")
st.write("your age is",age)

if st.button("click me"):
    st.write("you clicked the button!")
    
number = st.slider("pick a number",0,100)   
st.write("you picked:",number) 

city = st.selectbox("choose your city",["Chennai","Delhi","Mumbai"])
st.write("You selected:",city)
agree = st.checkbox ("I agree to the terms")
if agree:
    st.write("Thank you for agreeing!")

st.success("This is a success message(green).")
st.info("This is an info message(blue).")
st.warning("This is a warning message(yellow).")
st.error("This is an error message(red).")