**TO-DO-LIST**

This project is a simple web-based To-Do List application that allows users to add, manage, and track their daily tasks. The app provides a clean and interactive interface where users can create tasks, mark them as completed, delete tasks, and get AI-generated suggestions for new tasks using Google Gemini API. It was developed as a lightweight, user-friendly solution demonstrating integration of frontend, backend, and AI-powered features.

**Tools / Tech Stack Used**

Frontend: HTML, CSS, and JavaScript for the user interface

Backend: Flask (Python) for handling AI suggestions and task management

Data Handling: JSON file used to store tasks

AI Integration: Google Gemini API for generating task suggestions

Environment Management: Python-dotenv for managing API keys securely

**How to Run the Code**

1. Clone the repository:
git clone https://github.com/Prasanna9704/TO-DO-LIST.git
cd TO-DO-LIST

2.Install dependencies:
pip install -r requirements.txt


3. Add your Gemini API key in a .env file:
GEMINI_API_KEY=your_api_key_here

**Kind Note**: For security reasons, the .env file containing API keys is included in .gitignore and is not shared on GitHub. Therefore, to run the project locally, please add your own Gemini API key in a .env file. This ensures safe handling of credentials while allowing AI-generated task suggestions to function correctly.

4. Run the Flask server:
python app.py

5. Open the To-Do List app in your browser:
http://127.0.0.1:5000/

**Features Implemented**

- Task Management: Add, edit, delete, and mark tasks as completed
- AI Task Suggestions: Get smart task ideas from Google Gemini API
- User-Friendly Interface: Interactive UI with task strike-through, delete buttons, and popup messages
- Extensible Design: Tasks are stored in a JSON file, making it easy to update or add new features
- Secure Key Handling: Environment variables used for API key management

**Summary**

The TO-DO-LIST app is a practical demonstration of building a modern task management tool with optional AI-powered suggestions. It highlights how a simple frontend, Flask backend, JSON storage, and AI API integration can be combined to create an interactive, user-friendly web application. The design ensures maintainability, clarity, and easy extensibility, making it suitable for personal productivity or further development into a more advanced task management system.