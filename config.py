from flask import Flask

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///flashcards.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'your_secret_key'  

    