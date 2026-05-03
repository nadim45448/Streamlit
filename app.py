import streamlit as st
import pandas as pd
import  time

# Text Utility...................
# title
# header
# subheader
# write
# markdown
# code
# LaTex

st.title('Startup Dashboard')
st.header('Dashboard')
st.subheader('Machine Learning')

st.write("Normal Text")
st.markdown("""
### My favourite movies
- Race 3
- Dhoom
""")
st.code("""
def sum(a,b):
    return a+b
res = sum(1,2)
print(res)
""")
st.latex('x^2+y^2+2=0')

# Dataframe
df = pd.DataFrame({
    'name':['nadim','bin','hossain'],
    'marks':[90,85,99]
})
st.dataframe(df)

# metrics
st.metric('Revenue', 'BDT 3l','3%')

# json
st.json({
    'name':['nadim','bin','hossain'],
    'marks':[90,85,99],
    'sub':['python','java','ruby']
})

# # image
# st.image('')
# st.video('')

# creating layouts.........
# sidebar
# columns

# st.sidebar.header('About')
st.sidebar.title('About')
# st.sidebar.subheader('About Dashboard')

col1, col2 = st.columns(2)
with col1:
    st.image('football.jpg')
with col2:
    st.image('football.jpg')

# showing status ..............
# progress bar
# error message -> success
st.error('Login failed')
st.success('Login Successful')
st.info('Login Successful')
st.warning('Login Successful')

bar = st.progress(0)
for i in range(101):
    time.sleep(0.1)
    bar.progress(i)

#  taking user inputs......................................
#  text, number, date
# button -> baloons
#  dropdown
# file uploader

email = st.text_input('Email','')
number = st.number_input('Number')
st.date_input('Enter Date')

# button
email1 = st.text_input('Enter email')
password = st.text_input('Enter password')
gender = st.selectbox('Select gender',['male','female','others'])

btn = st.button('Login')

# if the button is clicked
if btn:
    if email1 == 'nadim@gmail.com' and password == '1234':
        st.balloons()
        st.write(gender)
    else:
        st.error('Login Failed')

# file upload
file = st.file_uploader('Upload a csv file')

if file is not None:
    df = pd.read_csv(file)
    st.dataframe(df.describe())
