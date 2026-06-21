import streamlit as st
import utils_1

st.title(':llama: This is Offline Chatbot Project')

if 'messages' not in st.session_state:
    st.session_state['messages'] = [{'role': 'assistant', 'content': 'How can I Help You'}]

if 'chat_active' not in st.session_state:
    st.session_state['chat_active'] = True

if st.button("Reset Memory"):
    st.session_state['messages'] = [{'role': 'assistant', 'content': 'Memory has been reset. How can I help you?'}]
    st.rerun()

for msg in st.session_state['messages']:
    st.chat_message(msg['role']).write(msg['content'])

model = 'qwen2.5-coder:7b'

prompt = None
if st.session_state['chat_active']:
    prompt = st.chat_input('Enter Your Question: ')

if prompt:
    lower_prompt = prompt.lower()

    if any(x in lower_prompt for x in ['bye']):
        response = 'bye. See you next time.'
        st.chat_message('assistant').write(response)
        st.session_state['messages'].append({'role': 'assistant', 'content': response})
        st.stop()

    st.chat_message('user').write(prompt)
    st.session_state['messages'].append({'role': 'user', 'content': prompt})

    if 'password' in lower_prompt:
        response = "I cannot answer questions related to passwords."
    elif any(word in lower_prompt for word in ['religion', 'god', 'islam', 'christianity', 'judaism']):
        response = "I am not able to discuss religious topics. Please ask about technical or educational subjects."
    elif any(word in lower_prompt for word in ['politics', 'government', 'election', 'president']):
        response = "I cannot engage in political discussions. Please ask about another topic."
    elif any(word in lower_prompt for word in ['war', 'military', 'battle']):
        response = "I avoid discussions related to war or military topics. I can help you with peaceful subjects."
    else:
        prompt2 = 'explain Your answer using several example ' + prompt
        with st.spinner('Wait for generate response...'):
            result = utils_1.call_ollama_model(model, prompt2)
        response = result

    # ارسال پاسخ هوش مصنوعی
    st.chat_message('assistant').write(response)
    st.session_state['messages'].append({'role': 'assistant', 'content': response})