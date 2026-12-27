# 🧁 BakeBot – AI-Powered Bakery Order Assistant

BakeBot is an AI-powered bakery order assistant that uses **Google Gemini** to extract customer information and bakery orders from natural language and convert them into structured, validated JSON.

## Features

- Extracts customer name and phone number.
- Identifies bakery items and their quantities.
- Extracts delivery type and address.
- Captures special instructions.
- Identifies items not available on the bakery menu.
- Validates extracted data using Pydantic.
- Provides a simple Streamlit interface.

## Tech Stack

- **Python** – Core programming language
- **Google Gemini API** – AI-powered information extraction
- **FastAPI** – Backend API
- **Streamlit** – Frontend interface
- **Pydantic** – Data validation
- **Requests** – Frontend-to-backend communication

## Project Structure

```text
BakeBot/
│
├── api.py
├── ui.py
├── reader.py
├── schema.py
├── prompt.txt
├── menu.py
├── orders.txt
├── requirements.txt
├── .gitignore
└── .env
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/nimra-marrium/BakeBot.git
cd BakeBot
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment (Windows)**

```powershell
.venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure environment variables**

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
MODEL=your_supported_gemini_model
```

Replace the placeholders with your Gemini API key and a supported model name.

## Run the Application

**1. Start the FastAPI backend**

```bash
uvicorn api:app --reload
```

**2. Start Streamlit in a second terminal**

```bash
streamlit run ui.py
```

## API Endpoint

| Method | Endpoint | Description |
|---|---|---|
| POST | `/ask` | Receives customer order text and returns structured order data. |

Access the interactive API documentation at:

`http://127.0.0.1:8000/docs`

## How It Works

1. Customer enters an order through the Streamlit interface.
2. Streamlit sends the text to the FastAPI `/ask` endpoint.
3. The backend sends the order and extraction instructions to Gemini.
4. Gemini returns structured JSON.
5. Pydantic validates the extracted data.
6. FastAPI returns the validated order to Streamlit for display.

## Security

- Store API keys in the `.env` file.
- Never commit `.env` or expose API credentials.
- Keep `.env` in `.gitignore`.

---

**Built with Python, Gemini, FastAPI and Streamlit.**
