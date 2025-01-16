from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///flashcards.db'
db = SQLAlchemy(app)

class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    flashcards = db.relationship('Flashcard', backref='subject', lazy=True)

class Flashcard(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(200), nullable=False)
    answer = db.Column(db.String(200), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.id'), nullable=False)

@app.route('/')
def index():
    subjects = Subject.query.all()
    return render_template('index.html', subjects=subjects)

@app.route('/subject/<int:subject_id>')
def subject(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    return render_template('subject.html', subject=subject)

@app.route('/add_subject', methods=['POST'])
def add_subject():
    name = request.form.get('name')
    new_subject = Subject(name=name)
    db.session.add(new_subject)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/add_flashcard/<int:subject_id>', methods=['GET', 'POST'])
def add_flashcard(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    if request.method == 'POST':
        question = request.form.get('question')
        answer = request.form.get('answer')
        new_flashcard = Flashcard(question=question, answer=answer, subject_id=subject.id)
        db.session.add(new_flashcard)
        db.session.commit()
        return redirect(url_for('subject', subject_id=subject.id))
    return render_template('add_flashcard.html', subject=subject)

@app.route('/review/<int:subject_id>')
def review(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    flashcards = [{'question': f.question, 'answer': f.answer} for f in subject.flashcards]
    print('Flashcards Data in Route:', flashcards) 
    return render_template('review.html', subject=subject, flashcards=flashcards)

@app.route('/delete_subject/<int:subject_id>', methods=['POST'])
def delete_subject(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    for flashcard in subject.flashcards:
        db.session.delete(flashcard)
    db.session.delete(subject)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/edit_flashcard/<int:flashcard_id>', methods=['GET', 'POST'])
def edit_flashcard(flashcard_id):
    flashcard = Flashcard.query.get_or_404(flashcard_id)
    if request.method == 'POST':
        flashcard.question = request.form.get('question')
        flashcard.answer = request.form.get('answer')
        db.session.commit()
        return redirect(url_for('subject', subject_id=flashcard.subject_id))
    return render_template('edit_flashcard.html', flashcard=flashcard)

@app.route('/delete_flashcard/<int:flashcard_id>', methods=['POST'])
def delete_flashcard(flashcard_id):
    flashcard = Flashcard.query.get_or_404(flashcard_id)
    db.session.delete(flashcard)
    db.session.commit()
    return redirect(url_for('subject', subject_id=flashcard.subject_id))

if __name__ == '__main__':
    app.run(debug=True)