Jarvis AI – Python Voice Assistant

Jarvis AI is a simple voice assistant built in Python using Speech Recognition, Text-to-Speech, and modular functions.
It can listen to commands, search Wikipedia, open websites, tell time, and send emails.

🚀 Features

🎤 Speech Recognition

🔊 Text-to-Speech

🌐 Open websites (Google, YouTube, etc.)

📚 Wikipedia search

⏰ Tell the current time

📧 Send emails

💬 Basic conversation (“Who are you?”, etc.)

🧩 Project Structure
Jarvis-AI/
│
├── jarvis.py                # Main assistant program
├── README.md                # Documentation
├── requirements.txt         # Required libraries
│
├── modules/                 # All features divided into modules
│   ├── speech.py            # Voice input + TTS
│   ├── features.py          # Greetings, time, intro
│   ├── emailer.py           # Email sending logic
│   ├── web.py               # Website & Wikipedia functions
│   └── system.py            # System commands (exit, etc.)
│
└── assets/
    └── icon.png             # Icon for the project

📦 Installation
1️⃣ Clone the repository
git clone https://github.com/your-username/Jarvis-AI.git
cd Jarvis-AI

2️⃣ Install the requirements
pip install -r requirements.txt

3️⃣ Run the assistant
python jarvis.py

🔐 Email Setup

For email sending to work, you must:

Enable 2-Step Verification in Gmail

Create a Gmail App Password

Use it here:

server.login("your_email@gmail.com", "your_app_password")

📌 Future Enhancements

Add alarms & reminders

Add GUI interface (Tkinter/PyQt)

Add more system commands

Add a custom wake word

👨‍💻 Author

Mayanka Mewada
MCA Student • Python Developer • AI Learner
