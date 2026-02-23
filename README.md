🧠 AI Personalized Knowledge Mapper

Generate complete, structured knowledge content for any topic and subtopic with depth-based explanations.

🚀 Project Overview

The AI Personalized Knowledge Mapper is a Streamlit app that allows users to generate full, structured knowledge content per topic and subtopic. It supports multiple depth levels and output formats while ensuring that the content is complete and logically organized, avoiding cut-off or incomplete responses.

Unlike visual knowledge graphs, this version focuses on text-based knowledge delivery, making it ideal for learning, study notes, and exam preparation.

✨ Key Features

Supports Depth Levels:

Basic – Fundamental explanations

Intermediate – Detailed explanations with examples and processes

Advanced – In-depth technical insights

Multiple Output Formats:

Key Points ✅

Paragraphs 📝

Short Notes 🗒️

Generates complete subtopic content even for large topics

Downloadable outputs in Markdown and PDF

Session history of previously generated topics

Emoji-enhanced text for clarity and readability

Lightweight and GitHub-safe (no secrets committed)

🏗️ Project Structure
AI_Personalized_Knowledge_Mapper/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .gitignore              # Ignore unnecessary files & secrets
└── src/
    ├── core/
    │   └── planner.py      # Knowledge mapping agent
    ├── llm/
    │   └── llm_client.py   # LLM handling
    └── utils/
        └── logger.py       # Logging utilities
💻 Installation

Clone the repository

git clone https://github.com/shinderiya1912-create/AI_Personalized_Knowledge_Mapper.git
cd AI_Personalized_Knowledge_Mapper

Create a virtual environment (recommended)

python -m venv knowenv
knowenv\Scripts\activate  # Windows
# source knowenv/bin/activate  # macOS / Linux

Install dependencies

pip install -r requirements.txt

Set your API key in a .env file:

GROQ_API_KEY=your_groq_api_key_here
🚀 Usage
streamlit run app.py

Enter your Main Topic and Subtopics (comma-separated)

Choose Depth Level: Basic / Intermediate / Advanced

Choose Output Format: Key Points / Paragraph / Short Notes

Click Generate Knowledge Map

Download content as Markdown or PDF

📂 Example

Topic: Machine Learning
Subtopics: definition, types, applications, advantages, disadvantages

Output Formats:

Key Points ✅

Paragraphs 📝

Short Notes 🗒️

Content is complete, structured, and easy to study.

🛠️ Tech Stack

Python 3.11+

Streamlit – Interactive UI

LangChain + Groq LLM – Knowledge generation

FPDF – PDF export

dotenv – Environment variable management

💡 Future Enhancements

Web search grounded knowledge for real-time updates

Optional expandable deep-dive sections

Multi-agent collaboration for complex topics

Enhanced PDF formatting with sections & emojis

