# AI Chat Agent

A web-based AI chat application developed as a Final Year Project. Users sign in with
their Google account and chat with the GPT-OSS-120B language model through the Groq API.
Each user gets 100 free messages per day, and all conversations are saved automatically.
The app also includes WhatsApp and e-commerce integration settings, a user profile page,
and an admin panel.

![Demo img](docs/screenshot/demo.png)

## Project Details

**Project Title** - AI Chat Agent using GPT-OSS-120B with WhatsApp and E-commerce Integration  
**Domain** - Web Programming  
**Backend** - Python, Django  
**Frontend** - HTML, CSS, JavaScript  
**Database** - MySQL  
**AI Model** - GPT-OSS-120B via Groq API  
**Authentication** - Google OAuth 2.0

## Features

- Google account login (no password required)
- AI chat powered by GPT-OSS-120B
- 100 free messages per day per user
- Conversation history saved to database
- Daily message counter with limit notification
- WhatsApp Business API settings
- E-commerce store integration settings
- User profile page
- Admin reports and user management

## Requirements

Make sure the following are installed on your system before starting:

- Python 3.10 or higher
- MySQL 8.0 or higher
- pip (comes with Python)

## Before You Start

This project requires two external accounts to work. Set these up first before
running the application.

### 1. Groq API Key

The app uses the Groq API to power the AI chat. Getting a key is free.

1. Go to https://console.groq.com
2. Sign up for a free account
3. Go to API Keys in the left sidebar
4. Click Create API Key
5. Give it any name and copy the key
6. Save it somewhere, you will need it in the .env setup step

### 2. Google OAuth Credentials

The app uses Google login. You need to create a Google Cloud project to get credentials.

1. Go to https://console.cloud.google.com
2. Click the project dropdown at the top and select New Project
3. Give it any name (example: AI Chat Agent) and click Create
4. In the left sidebar go to APIs and Services, then OAuth consent screen
5. Select External and click Create
6. Fill in the App name (example: AI Chat Agent) and your email address
7. Click Save and Continue through all the remaining steps
8. In the left sidebar go to Credentials
9. Click Create Credentials and select OAuth 2.0 Client ID
10. Set Application type to Web application
11. Give it any name
12. Under Authorized JavaScript origins add:

```
http://127.0.0.1:8000
```

13. Under Authorized redirect URIs add:

```
http://127.0.0.1:8000/auth/complete/google-oauth2/
```

14. Click Save
15. Copy the Client ID and Client Secret shown on the screen
16. Save them somewhere, you will need them in the .env setup step

## How to Run

### Step 1 - Set Up the Database

Open your MySQL client and create the database:

```sql
mysql -u root -p
CREATE DATABASE ai_chat_agent_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Then import the included database file. Open your terminal or command prompt,
navigate to the project folder, and run:

**macOS:**

```bash
mysql -u root -p ai_chat_agent_db < database.sql
```

**Windows:**

```cmd
mysql -u root -p ai_chat_agent_db < database.sql
```

When prompted, enter your MySQL password. If your MySQL has no password, just press Enter.

### Step 2 - Open the Project Folder

Open your terminal (macOS) or command prompt (Windows) and navigate to the
project folder wherever you have placed it on your system.

**macOS:**

```bash
cd path/to/ai_chat_agent
```

**Windows:**

```cmd
cd path\to\ai_chat_agent
```

### Step 3 - Create a Virtual Environment

**macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows:**

```cmd
python -m venv .venv
.venv\Scripts\activate
```

You will see `(.venv)` appear at the start of your terminal line.
This means the virtual environment is active.

### Step 4 - Install Dependencies

```bash
pip install -r requirements.txt
```

Wait for all packages to finish installing before moving to the next step.

### Step 5 - Create the .env File

In the project root folder (the same folder that contains manage.py),
create a new file named exactly `.env` and paste the following into it:

```
SECRET_KEY=any-long-random-string-you-make-up
DEBUG=True
DB_NAME=ai_chat_agent_db
DB_USER=root
DB_PASSWORD=your-mysql-password
DB_HOST=localhost
DB_PORT=3306
GOOGLE_CLIENT_ID=paste-your-google-client-id-here
GOOGLE_CLIENT_SECRET=paste-your-google-client-secret-here
GROQ_API_KEY=paste-your-groq-api-key-here
```

Fill in each field:

`SECRET_KEY` - Any long random string, example: `hd83hf-sk39dk-29dkw-pq82ms`  
`DB_PASSWORD` - Your MySQL password (leave empty if you have none)  
`GOOGLE_CLIENT_ID` - The Client ID from your Google Cloud project  
`GOOGLE_CLIENT_SECRET` - The Client Secret from your Google Cloud project  
`GROQ_API_KEY` - The API key from your Groq account

### Step 6 - Update the Database Site Record

The Google OAuth setup requires one small database update.
Open your MySQL client and run:

```sql
USE ai_chat_agent_db;
UPDATE django_site SET domain='127.0.0.1:8000', name='AI Chat Agent' WHERE id=1;
```

### Step 7 - Run Database Migrations

```bash
python manage.py migrate
```

You should see a list of migrations applied with OK next to each one.

### Step 8 - Create an Admin User

```bash
python manage.py createsuperuser
```

Enter a username, email, and password when prompted.
This account is used to access the admin panel at `/admin/`.

### Step 9 - Make Your Admin User Staff

After logging in with Google, you can give your account admin access
by running this in MySQL (replace YOUR_EMAIL with the email you used to sign in):

```sql
USE ai_chat_agent_db;
UPDATE auth_user SET is_staff=1, is_superuser=1 WHERE email='YOUR_EMAIL';
```

### Step 10 - Start the Server

**macOS:**

```bash
python manage.py runserver
```

**Windows:**

```cmd
python manage.py runserver
```

### Step 11 - Open the App

Open your browser and go to:

```
http://127.0.0.1:8000/
```

The home page should load. Click Sign In to log in with your Google account.

## Pages and URLs

Page - URL  
Home - http://127.0.0.1:8000/  
Login - http://127.0.0.1:8000/login/  
Chat - http://127.0.0.1:8000/chat/  
WhatsApp Settings - http://127.0.0.1:8000/settings/whatsapp/  
E-commerce Settings - http://127.0.0.1:8000/settings/ecommerce/  
Profile - http://127.0.0.1:8000/profile/  
Admin Reports - http://127.0.0.1:8000/admin-panel/reports/  
Admin Users - http://127.0.0.1:8000/admin-panel/users/  
Django Admin - http://127.0.0.1:8000/admin/

## Developer

**Abdul Manan Maqsood**  
Final Year Project - BS Computer Science

---
