import streamlit as st
import numpy as np
import pandas as pd
# st.title("Hello, Streamlit")
# st.write(":streamlit: This is my first steamlit app")
# st.text("Lets get started")

# #conditional logic
# name = st.text_input("enter yout name")
# if st.button("submit"):
#     st.success(f"Hello ,{name} !")

# #displying data and charts
# df = pd.DataFrame(np.random.randn(10,2), columns = ['A' , 'B'])
# st.line_chart(df)
# st.bar_chart(df)

# #media layout and advanced widget
# st.sidebar.title("Navigation")
# st.image("images.jpg")
# st.video("https://www.youtube.com/watch?v=fsJstnDU-5U&list=PLgkF0qak9G4-TC9_tKW1V4GRcJ9cdmnlx&index=3")

# #file uploading and cashing topics
# upload_file = st.file_uploader("upload a csv" , type = 'csv')
# if upload_file:
#     df = pd.read_csv(upload_file)
#     st.dataframe(df)

st.title("Text and markdown demo")
st.header("This is header")
st.subheader("This is sub-header")
st.markdown("**Bold** , *italic*, 'code' , [Link](https://streamlit.io)")
st.code("for i in range(5): print(i)" , language = "python")
st.text_input("What is your name...?")
st.text_area("Write something Here......")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("choose a range",0,100)
st.selectbox("Select Fruit:", ["Apple" , "Banana" , "Kiwi" , "Orange"])
st.multiselect("choose toppings", ["tomato sauce","cheese" , "onion"])
st.radio("pick one",["option A", "option B" , "option C"])
st.checkbox("I Agree with terms and conditions")

if st.checkbox("Show details"):
    st.info("Here are more details.....")

option = st.radio("choose view",["Show chart","Show table"])
if option == "show chart":
    st.write("chart would appear here")
else:
    st.write("table would appear here")

with st.form("login_form"):
    username = st.text_input("username")
    password = st.text_input("password")
    submitted = st.form_submit_button("Submit")

    if submitted:
        st.success(f"welcome,{username} !")