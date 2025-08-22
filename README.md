# Django Chat API with LangGraph

## Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.12 or higher
- pip (Python package installer)
- Git (for cloning the repository)

## Installation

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

4. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Run database migrations**

   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

## Running the Project

1. **Start the development server**

   ```bash
   python manage.py runserver
   ```

2. **Access the application**
   - Main API: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/
   - Chat API: http://127.0.0.1:8000/api/chat/

## API Usage

### Chat Endpoint

**POST** `/api/chat/`

Send a message to the chat API.

**Request Body:**

```json
{
  "message": "Hello, how are you?"
}
```

**Response:**

```json
{
  "response": "You said: Hello, how are you?"
}
```

**Error Response (if message is blank):**

```json
{
  "error": "Blank message provided"
}
```

## Project Structure

```
django-chat-api-with-lang-graph/
├── backend/                # Django project settings
│   ├── __init__.py
│   ├── settings.py         # Project configuration
│   ├── urls.py             # Main URL configuration
│   ├── asgi.py             # ASGI configuration
│   └── wsgi.py             # WSGI configuration
├── chat/                   # Chat application
│   ├── __init__.py
│   ├── admin.py            # Admin interface configuration
│   ├── apps.py             # App configuration
│   ├── models.py           # Database models
│   ├── views.py            # API views
│   ├── urls.py             # App URL configuration
│   └── tests.py            # Test files
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
└── README.md               # This file
```
