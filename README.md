# 🤖 CodeAlpha_BasicChatbot

A simple, interactive **rule-based chatbot** built with Python as **Task 4** of the CodeAlpha Python Programming Internship. **AlphaBot** simulates a basic conversation in the terminal using keyword matching, conditional logic, and Python standard libraries.

---

## ✨ Features
- **Greetings & Small Talk:** Responds naturally to greetings (`hello`, `hi`, `hey`) and casual questions (`how are you`).
- **Identity Info:** Introduces itself when asked about its name or purpose.
- **Live Date & Time:** Fetches and formats the current system time and date using Python's `datetime` module.
- **Programming Jokes:** Tells random developer jokes to keep the conversation fun.
- **Help Menu:** Built-in `help` command to guide users on what they can ask.
- **Input Validation & Fallback:** Handles empty inputs gracefully and gives a helpful prompt when it doesn't understand a message.
- **Clean Exit:** Exits smoothly when the user types `bye`, `exit`, `quit`, or `goodbye`.

---

## 🛠️ Technologies & Concepts Used
- **Language:** Python 3.x (No external libraries required!)
- **Standard Modules:**
  - `datetime` — for retrieving real-time date and clock information.
  - `random` — for picking varied greetings and jokes.
- **Core Python Concepts:**
  - Functions (`get_response`, `run_chatbot`)
  - Continuous `while` loops & flow control (`continue`, `break`)
  - Conditional statements (`if-elif-else`)
  - String methods (`.lower()`, `.strip()`) & list/generator checks (`any()`)

---

## 📂 Project Structure
```text
CodeAlpha_BasicChatbot/
├── chatbot.py      # Main Python script containing the chatbot logic
└── README.md       # Project documentation
