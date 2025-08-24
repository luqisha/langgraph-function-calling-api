# 🤖 Django Chat API with LangGraph

A Django-based chat API that integrates with LangGraph for intelligent conversation handling and function calling capabilities.

## ✨ Features

- **Intelligent Chat API**: Powered by LangGraph and Llama3 with with agent capable of function calling
- **Conversation History**: All conversations are automatically stored in the database
- **Admin Interface**: View and manage conversation history through Django admin
- **Structured API Responses**: Consistent response format with proper error handling
- **RESTful Design**: Clean API endpoints following REST principles

🔄 Agent Flow

```text
  User Message
      ↓
  API Endpoint (Django REST)
      ↓
  Agent (LangGraph + Llama 3)
      ↓
      │
      │
      │--→  Calls tools (if needed)
      │           │
      │     Tool Executed
      │           │
      ↓           ↓
      Final Response ---→ API Endpoint
```

## 🔧 Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.12 or higher
- pip
- Git

## 📦 Installation

1. **Clone the repository**

   ```bash
   git clone https://gitlab.com/qtecsolution/django-chat-api-with-lang-graph.git
   cd django-chat-api-with-lang-graph
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**

   **On Windows:**

   ```bash
   venv\Scripts\activate
   ```

   **On macOS/Linux:**

   ```bash
   source venv/bin/activate
   ```

4. **Set up environment variables**

   Create a `.env` file in the project root directory and add the following variables to your `.env` file:

   ```env
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_LLM_MODEL=llama3-8b-8192
   ```

   **Important:** Replace `your_groq_api_key_here` with your actual Groq API key. For quick test get the env file from [here](https://drive.google.com/file/d/1y8qlm4X9g3N4iVCOWgcVTbxxO3ueu3ID/).

   **Note:** You can get yours own API key from [Groq Console](https://console.groq.com/)

5. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

6. **Run database migrations**

   ```bash
   python manage.py migrate
   ```

7. **Create a superuser (required for admin access)**

   ```bash
   python manage.py createsuperuser
   ```

   Follow the prompts to create your admin username, email, and password.

## 🚀 Running the Project

1. **Start the development server**

   ```bash
   python manage.py runserver
   ```

2. **Access the application**
   - Welcome page: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/
   - Chat API: http://127.0.0.1:8000/api/chat/

## 🔌 API Endpoints

### 🏠 Welcome Endpoint

**GET** `/`

Returns API status and basic information about the API and available endpoints. This endpoint confirms that your API is running and healthy! 🎉

**Response:**

```json
{
  "message": "🚀API is working!🚀",
  "timestamp": "2025-01-27T10:30:00Z",
  "version": "1.0.0",
  "endpoints": {
    "admin": "/admin/",
    "chat": "/api/chat/"
  }
}
```

### 💬 Chat Endpoint

**POST** `/api/chat/`

Send a message to the chat API and receive an LLM response.

**Request Body:**

```json
{
  "message": "Hello, how are you?"
}
```

**Sample Success Response (200):**

```json
{
  "success": true,
  "data": {
    "response": "Hello! I'm doing well, thank you for asking. How can I help you today?"
  }
}
```

**Sample Error Response - Blank Message (400):**

```json
{
  "success": false,
  "error": {
    "code": "BLANK_MESSAGE",
    "message": "Message cannot be blank",
    "details": "Please provide a non-empty message"
  }
}
```

**Sample Error Response - Server Error (500):**

```json
{
  "success": false,
  "error": {
    "code": "INTERNAL_ERROR",
    "message": "An internal server error occurred",
    "details": "Please try again later"
  }
}
```

## 🧪 Testing with Postman

### 1. Test Welcome Endpoint

**Request:**

- Method: `GET`
- URL: `http://127.0.0.1:8000/`
- Headers: None required
- Body: None required

**Expected Output:**

```json
{
  "message": "🚀API is working!🚀",
  "timestamp": "2025-01-27T10:30:00Z",
  "version": "1.0.0",
  "endpoints": {
    "admin": "/admin/",
    "chat": "/api/chat/"
  }
}
```

### 2. Test Chat Endpoint

**Example Request 1:**

- Method: `POST`
- URL: `http://127.0.0.1:8000/api/chat/`
- Headers:
  - `Content-Type: application/json`
- Body (raw JSON):

```json
{
  "message": "Tell me a joke."
}
```

**Expected Output:**

```json
{
  "success": true,
  "data": {
    "response": "Why don't scientists trust atoms? Because they make up everything!"
  }
}
```

**Example Request 2:**

- Method: `POST`
- URL: `http://127.0.0.1:8000/api/chat/`
- Headers:
  - `Content-Type: application/json`
- Body (raw JSON):

```json
{
  "message": "What is the weather like in Dhaka today?"
}
```

**Expected Output:**

```json
{
  "success": true,
  "data": {
    "response": "The temperature in Dhaka is 29.1°C with a 82% humidity as on 2025-08-24 12:38:35."
  }
}
```

### 3. Test Error Handling

**Request:**

- Method: `POST`
- URL: `http://127.0.0.1:8000/api/chat/`
- Headers:
  - `Content-Type: application/json`
- Body (raw JSON):

```json
{
  "message": ""
}
```

**Expected Output:**

```json
{
  "success": false,
  "error": {
    "code": "BLANK_MESSAGE",
    "message": "Message cannot be blank",
    "details": "Please provide a non-empty message"
  }
}
```

## ⚙️ Admin Interface

After creating a superuser, you can access the admin panel at `http://127.0.0.1:8000/admin/` to:

- View all conversation history
- Search conversations by message content
- Filter conversations by timestamp
- See previews of user messages and assistant responses

## 📁 Project Structure

```
django-chat-api-with-lang-graph/
├── config/                 # Django project settings
│   ├── __init__.py
│   ├── settings.py         # Project configuration
│   ├── urls.py             # Main URL configuration
│   ├── asgi.py             # ASGI configuration
│   └── wsgi.py             # WSGI configuration
├── chat/                   # Chat application
│   ├── __init__.py
│   ├── admin.py            # Admin interface configuration
│   ├── apps.py             # App configuration
│   ├── models.py           # Database models (ConversationHistory)
│   ├── views.py            # API views with error handling
│   ├── urls.py             # App URL configuration
│   ├── agents.py           # LangGraph agent implementation
│   ├── llm.py              # LLM configuration
│   ├── prompts.py          # Prompt templates
│   └── tools.py            # Function calling tools
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables file
└── README.md               # Documentation
```

## 📚 Dependencies

The project uses the following key packages:

- `django` - Web framework
- `django-rest-framework` - REST API framework
- `langgraph` - Framework for building stateful agents with LLMs
- `langchain` - Framework building LLM workflows
- `groq` - LLM inference provider
- `python-dotenv` - Environment variable management
