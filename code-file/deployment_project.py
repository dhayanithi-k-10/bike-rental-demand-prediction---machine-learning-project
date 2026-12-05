#!/usr/bin/env python
# coding: utf-8

# In[13]:


import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')
import streamlit as st
import pickle


# In[14]:


gb_model=pickle.load(open('grad.pkl','rb'))


# In[15]:


st.title('Bike Sharing Rental')


# In[16]:


def user_input_parameters():
    season= st.sidebar.selectbox( "Choose a Season",["springer", "summer", "fall", "winter"])
    yr= st.sidebar.selectbox( "Choose year",[2011,2012])
    mnth= st.sidebar.slider('Select  month',1,12)
    hr= st.sidebar.slider('Select your hour',0,23)
    holiday= st.sidebar.selectbox( "is holiday",["Yes", "No"])
    weekday= st.sidebar.slider('Select weekday',0,6)
    workingday= st.sidebar.selectbox( "is workingday",["Working Day", "No work"])
    weathersit= st.sidebar.selectbox( "Choose a weather",["Clear", "Mist", "Light Snow", "Heavy Rain"])
    temp= st.sidebar.number_input('Enter normalized temperature')
    atemp= st.sidebar.number_input('Enter normalized feeling temperature',format="%.4f")
    hum_value= st.sidebar.slider('Enter  humidity(%)',0,100)
    windspeed_value= st.sidebar.slider('Enter windspeed',0,67)  
    hum = hum_value / 100 
    windspeed = windspeed_value / 67
    dict1= {'season':season,'yr':yr,'mnth':mnth,'hr':hr,'holiday':holiday,'weekday':weekday,
            'workingday':workingday,'weathersit':weathersit,'temp':temp,'atemp':atemp,'hum':hum,'windspeed':windspeed}
    features= pd.DataFrame(dict1,index=[0])
    features['is_peak_hour'] = (features['hr'].isin([8,16,17,18,19])).astype(int)
    features['temp_hum']=features['temp']*features['hum']
    features['temp_windspeed']=features['temp']*features['windspeed']
    features['is_cold'] = (features['temp'] < 0.3).astype(int)
    features['is_hot'] = (features['temp'] > 0.7).astype(int)
    features['is_business_hour'] = (features['hr'].between(9, 17)).astype(int)
    return features
df=user_input_parameters()
button= st.button('Predict')
if button is True:
    pred = gb_model.predict(df)
    st.success(f"Predicted Bike Rental Demand: {pred[0]:.0f}")


# In[ ]:




