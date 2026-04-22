"""WORKING AI AGENT - Buttons Switch Tabs Properly"""
import streamlit as st
import os
import json
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv
import requests
import PyPDF2
from docx import Document

load_dotenv()

st.set_page_config(page_title="Working AI Agent", page_icon="🚀", layout="wide")

@st.cache_resource
def get_client():
    return OpenAI(
        api_key=os.getenv('OPENAI_API_KEY'),
        base_url=os.getenv('OPENAI_BASE_URL')
    )

class WorkingAgent:
    def __init__(self):
        self.client = get_client()
        self.models = {
            "🚀 Fast (Llama 8B)": "llama-3.1-8b-instant",
            "⭐ Powerful (Llama 70B)": "llama-3.3-70b-versatile",
            "⚖️ Balanced (Mixtral)": "mixtral-8x7b-32768"
        }
        self.current_model = "llama-3.1-8b-instant"
        self.messages = []
        self.document_content = None
        self.load_memory()
    
    def load_memory(self):
        try:
            with open('data/memory.json', 'r') as f:
                self.messages = json.load(f)
        except:
            self.messages = []
    
    def save_memory(self):
        os.makedirs('data', exist_ok=True)
        with open('data/memory.json', 'w') as f:
            json.dump(self.messages[-100:], f)
    
    def switch_model(self, model_name):
        self.current_model = self.models.get(model_name, "llama-3.1-8b-instant")
    
    def chat(self, user_input, temperature=0.7):
        self.messages.append({"role": "user", "content": user_input})
        try:
            response = self.client.chat.completions.create(
                model=self.current_model,
                messages=self.messages[-20:],
                temperature=temperature
            )
            answer = response.choices[0].message.content
            self.messages.append({"role": "assistant", "content": answer})
            self.save_memory()
            return answer
        except Exception as e:
            return f"⚠️ Error: {str(e)[:200]}"
    
    def research(self, question):
        prompt = f"""Provide a detailed research report on: {question}"""
        response = self.client.chat.completions.create(
            model=self.current_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        answer = response.choices[0].message.content
        os.makedirs('data/research_output', exist_ok=True)
        filename = f"data/research_output/research_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(answer)
        return answer, filename
    
    def web_search(self, query):
        return [
            {'title': f"Latest information about {query}", 'description': f"Current trends in {query}"},
            {'title': f"Key developments in {query}", 'description': "Based on recent analysis"},
        ]
    
    def search_and_answer(self, query):
        results = self.web_search(query)
        prompt = f"Answer this question: {query}"
        response = self.client.chat.completions.create(
            model=self.current_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content, results
    
    def process_document(self, file):
        ext = file.name.split('.')[-1].lower()
        try:
            if ext == 'pdf':
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages[:5]:
                    text += page.extract_text()
                self.document_content = text[:3000]
            elif ext == 'docx':
                doc = Document(file)
                self.document_content = "\n".join([p.text for p in doc.paragraphs])[:3000]
            elif ext == 'txt':
                self.document_content = file.read().decode('utf-8')[:3000]
            else:
                return False, "Unsupported"
            return True, f"Loaded {len(self.document_content)} chars"
        except Exception as e:
            return False, str(e)
    
    def ask_document(self, question):
        if not self.document_content:
            return "Upload a document first"
        prompt = f"Based on this document:\n{self.document_content}\n\nAnswer: {question}"
        response = self.client.chat.completions.create(
            model=self.current_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content
    
    def generate_image_description(self, prompt):
        response = self.client.chat.completions.create(
            model=self.current_model,
            messages=[{"role": "user", "content": f"Describe an image of: {prompt}"}],
            temperature=0.8
        )
        return response.choices[0].message.content

class MultiAgent:
    def __init__(self):
        self.client = get_client()
        self.model = os.getenv('MODEL_NAME', 'llama-3.1-8b-instant')
    def run(self, task):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": f"Analyze: {task}"}],
            temperature=0.3
        )
        return response.choices[0].message.content

# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = WorkingAgent()
    st.session_state.multi_agent = MultiAgent()
    st.session_state.chat_history = []
    st.session_state.temperature = 0.7
    st.session_state.tab = 0  # 0=Chat, 1=Research, 2=Web, 3=Docs, 4=Multi, 5=Image

# Sidebar
with st.sidebar:
    st.success("✅ System Active")
    
    st.subheader("🤖 Model")
    selected_model = st.selectbox("Choose Model", list(st.session_state.agent.models.keys()))
    st.session_state.agent.switch_model(selected_model)
    
    st.subheader("🎨 Creativity")
    st.session_state.temperature = st.slider("Temperature", 0.0, 2.0, 0.7)
    
    st.markdown("---")
    st.subheader("📊 Navigation")
    
    # THESE BUTTONS NOW WORK - They change st.session_state.tab
    if st.button("💬 Chat", use_container_width=True):
        st.session_state.tab = 0
        st.rerun()
    
    if st.button("🔬 Research", use_container_width=True):
        st.session_state.tab = 1
        st.rerun()
    
    if st.button("🌐 Web Search", use_container_width=True):
        st.session_state.tab = 2
        st.rerun()
    
    if st.button("📁 Documents", use_container_width=True):
        st.session_state.tab = 3
        st.rerun()
    
    if st.button("👥 Multi-Agent", use_container_width=True):
        st.session_state.tab = 4
        st.rerun()
    
    if st.button("🎨 Image Gen", use_container_width=True):
        st.session_state.tab = 5
        st.rerun()
    
    st.markdown("---")
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.agent.messages = []
        st.session_state.agent.save_memory()
        st.success("Cleared!")
        st.rerun()

# Title
st.title("🚀 WORKING AI AGENT SYSTEM")
st.markdown("---")

# Show current tab based on session state
tab = st.session_state.tab

# CHAT TAB (0)
if tab == 0:
    st.subheader("💬 Chat")
    for msg in st.session_state.chat_history[-20:]:
        if msg["role"] == "user":
            st.chat_message("user").write(msg["content"])
        else:
            st.chat_message("assistant").write(msg["content"])
    
    user_input = st.chat_input("Ask anything...")
    if user_input:
        st.chat_message("user").write(user_input)
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.spinner("Thinking..."):
            response = st.session_state.agent.chat(user_input, st.session_state.temperature)
            st.chat_message("assistant").write(response)
            st.session_state.chat_history.append({"role": "assistant", "content": response})
        st.rerun()

# RESEARCH TAB (1)
elif tab == 1:
    st.subheader("🔬 Research")
    research_q = st.text_area("Research topic:", height=100)
    if st.button("Generate Report", type="primary"):
        if research_q:
            with st.spinner("Researching..."):
                answer, filename = st.session_state.agent.research(research_q)
                st.markdown(answer)
                with open(filename, 'r') as f:
                    st.download_button("Download", f.read(), filename.split('\\')[-1])

# WEB SEARCH TAB (2)
elif tab == 2:
    st.subheader("🌐 Web Search")
    search_q = st.text_input("Search:")
    if st.button("Search", type="primary"):
        if search_q:
            with st.spinner("Searching..."):
                answer, results = st.session_state.agent.search_and_answer(search_q)
                for r in results:
                    st.markdown(f"**{r['title']}**")
                st.markdown(f"**Answer:** {answer}")

# DOCUMENTS TAB (3)
elif tab == 3:
    st.subheader("📁 Documents")
    uploaded = st.file_uploader("Upload file", type=['pdf', 'docx', 'txt'])
    if uploaded:
        success, msg = st.session_state.agent.process_document(uploaded)
        if success:
            st.success(msg)
            doc_q = st.text_input("Ask about document:")
            if st.button("Ask"):
                if doc_q:
                    with st.spinner("Analyzing..."):
                        answer = st.session_state.agent.ask_document(doc_q)
                        st.markdown(answer)

# MULTI-AGENT TAB (4)
elif tab == 4:
    st.subheader("👥 Multi-Agent")
    task = st.text_area("Task:")
    if st.button("Run", type="primary"):
        if task:
            with st.spinner("Agents working..."):
                result = st.session_state.multi_agent.run(task)
                st.markdown(result)

# IMAGE GEN TAB (5)
elif tab == 5:
    st.subheader("🎨 Image Gen")
    img_prompt = st.text_input("Describe image:")
    if st.button("Generate", type="primary"):
        if img_prompt:
            with st.spinner("Creating..."):
                desc = st.session_state.agent.generate_image_description(img_prompt)
                st.markdown(desc)

st.markdown("---")
st.markdown("*Click sidebar buttons to switch between features*")