import streamlit as st
import time


prompt = st.chat_input('Enter Your Question?')
if prompt:
    st.write(f'Ok : Your question is{prompt}')
    
    
message = st.chat_message('ai').write('How can i help you?')
message_user = st.chat_message('user').write('who is ronaldo') #human
    
    
# with st.spinner('wait for answer...'):
#     time.sleep(6)
        
# st.write('Done')

# counter = 0
# if st.button('ADD'):
#     counter = 1
#     st.write(f'counter: {counter}')


st.write(f'sesstion-state: {st.session_state}')

if 'counter' not in st.sesstion_state:
    st.session_state['counter'] = 0
    
if st.button('ADD'):
    st.session_state['counter'] += 1
    st.write(f'counter: {st.session_state['counter']}')