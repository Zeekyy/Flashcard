# flashcards-app/flashcards-app/README.md

# Flashcards App

A web application for managing flashcards, allowing users to enter questions and answers, organize them into subjects, and review them with a user-friendly interface using Bootstrap.

## Features

- Create and manage subjects for flashcards.
- Add flashcards with questions and answers under specific subjects.
- Review flashcards in a simple and interactive manner.

## Technologies Used

- Flask
- Flask-SQLAlchemy
- Bootstrap
- SQLite

## Project Structure

```
flashcards-app
├── templates
│   ├── index.html
│   ├── subject.html
│   ├── add_subject.html
│   └── add_flashcard.html
├── static
│   ├── css
│   │   └── styles.css
│   └── js
│       └── scripts.js
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd flashcards-app
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Initialize the database:
   ```
   python
   >>> from app import db
   >>> db.create_all()
   >>> exit()
   ```

5. Run the application:
   ```
   python app.py
   ```

6. Open your browser and go to `http://127.0.0.1:5000`.

## Usage

- Navigate to the main page to view existing subjects and add new ones.
- Click on a subject to view and manage its flashcards.
- Use the provided forms to add new flashcards to your subjects.

