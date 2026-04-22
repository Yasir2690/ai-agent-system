\# 🚀 AI Agent System



A production-ready AI agent with multiple capabilities including chat, research, web search, document analysis, multi-agent collaboration, and image description generation.



\## ✨ Features



\- \*\*💬 Smart Chat\*\* - Conversational AI with persistent memory

\- \*\*🔬 Deep Research\*\* - Generate detailed research reports

\- \*\*🌐 Live Web Search\*\* - Search the web and get AI-powered answers

\- \*\*📁 Document Analysis\*\* - Upload PDF, DOCX, or TXT files and ask questions

\- \*\*👥 Multi-Agent Collaboration\*\* - 3 specialized agents working together

\- \*\*🎨 AI Image Description\*\* - Generate vivid descriptions of any image concept

\- \*\*🤖 Multiple AI Models\*\* - Switch between Fast (8B), Powerful (70B), and Balanced models

\- \*\*🎛️ Temperature Control\*\* - Adjust creativity from 0.0 to 2.0



\## 🚀 Quick Start



\### 1. Clone the repository

```bash

git clone https://github.com/YOUR\_USERNAME/ai-agent-system.git

cd ai-agent-system

2. Create virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Set up API keys
Create a .env file with:

OPENAI_API_KEY=your_groq_api_key_here
OPENAI_BASE_URL=https://api.groq.com/openai/v1
MODEL_NAME=llama-3.1-8b-instant

5. Run the application
bash
streamlit run working_agent.py
🛠️ Technologies Used
Frontend: Streamlit

LLM: Groq API (Llama 3.1, Llama 3.3, Mixtral)

Document Processing: PyPDF2, python-docx

Language: Python 3.11+

📁 Project Structure
text
ai-agent-system/
├── working_agent.py      # Main application
├── requirements.txt      # Dependencies
├── .env                  # API keys (create yourself)
├── .gitignore           # Ignored files
├── data/                # Auto-generated folder
│   ├── memory.json      # Conversation memory
│   └── research_output/ # Research reports
└── README.md
🎯 Usage Examples
Chat
text
User: "Explain quantum computing simply"
AI: [Detailed explanation]
Research
text
Topic: "Future of AI in healthcare"
Output: Comprehensive research report
Document Analysis
text
Upload: "company_policy.pdf"
Question: "What is the remote work policy?"
AI: [Extracts answer from document]
Multi-Agent
text
Task: "Analyze market trends for electric vehicles"
Output: Planner → Researcher → Writer collaboration
🔧 Configuration
Setting	Options	Default
Model	Fast/Powerful/Balanced	Fast (8B)
Temperature	0.0 - 2.0	0.7




