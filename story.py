from groq import Groq
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

st.title('Turn Your imagination in story 📝✨')
Genra = st.selectbox('Select Genre' , ['Horror','Fantasy','Sci - Fi','Comedy','Mystery','Children Stroy'])
Setting = st.selectbox('Select Setting',['Forest','Royal Palace','Space Station','Ancient kingdom','Moderm City','village','Robatic City'])
Problem = st.selectbox('Select  Problem to Overcome',['Over come the fear or guilt','Save the treasure','The hero faces another person or enemy','The character fights rules or injustice','Nature creates danger','A robot turns dangerous','Magical or unknown forces','A betrayal by a trusted person','A dangerous journey'])
Selection = st.radio('Choose a length of story:', ['50 words','200 words', '500 words', '1500 words'])
def story(Genra , Setting,Problem, Selection):
    api_key = os.getenv("API")
    client = Groq(api_key=api_key)
    prompt = f''' Generate a Stroy which has {Genra},it  is  has this {Setting} , the problem of
    stroy will be this  {Problem} and length of the story shoulde be {Selection}you have to generate a solution while compeleting stroy in
    a way the user should statisfy, also do not ask any feedback etc'''

    response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
     messages=[{"role": "system", "content": 'You are a stroy Generator'} ,{'role':'user' , 'content':prompt}],
    temperature=0.7
    )

    return response.choices[0].message.content
st.session_state.Genra = Genra
st.session_state.Setting=Setting
st.session_state.Problem = Problem
st.session_state.Selection = Selection
if st.button('Genrate Stroy'):
    result = story(st.session_state.Genra,st.session_state.Setting,st.session_state.Problem,st.session_state.Selection)
    st.text(result)




