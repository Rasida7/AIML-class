import streamlit as st

st.write('#Titanic Prediction')

st.write("*If the given person were on titanic, would they survive or not, Use our AI model to find out prediction*")

passenger_age=st.number_input("Enter passenger age",
          min_value=1,max_value=100)

#Passenger gender dropdown
gender=st.selectbox("Gender",options=["Male","Female"])

p_class=st.selectbox("Class",options=["1","2","3"])

sib_spouse=st.number_input("Number of siblings and spouse",
min_value=0, max_value=10)

parent_child=st.number_input("Number of parents and children",
                min_value=0,max_value=10)

if st.button("Predict"):
    import requests
   
    output =  requests.get(f"http://localhost:8000/predict?age={passenger_age}&gender={gender}&p_class={p_class}&sib_sp={sib_spouse}&parent_child={parent_child}")


    st.write(output.json())
   


