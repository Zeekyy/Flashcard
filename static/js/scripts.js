document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM fully loaded and parsed');
    document.getElementById('show-answer').addEventListener('click', function() {
        const answerElement = document.getElementById('answer');
        const userAnswer = document.getElementById('user-answer').value;
        answerElement.style.display = 'block';
        answerElement.innerHTML = `<strong>Correct Answer:</strong> ${flashcards[currentFlashcardIndex].answer}<br><strong>Your Answer:</strong> ${userAnswer}`;
        console.log('Show Answer clicked');
    });
});

let currentFlashcardIndex = 0;
let flashcards = [];

function startReview(flashcardsData) {
    console.log('Flashcards Data:', flashcardsData); 
    flashcards = flashcardsData;
    currentFlashcardIndex = 0;
    displayFlashcard();
}

function nextFlashcard() {
    if (currentFlashcardIndex < flashcards.length - 1) {
        currentFlashcardIndex++;
        displayFlashcard();
    } else {
        alert('You have reviewed all flashcards.');
    }
    console.log('Next Flashcard clicked');
}

function displayFlashcard() {
    const flashcard = flashcards[currentFlashcardIndex];
    console.log('Displaying Flashcard:', flashcard);
    const questionElement = document.getElementById('question');
    const answerElement = document.getElementById('answer');
    const userAnswerElement = document.getElementById('user-answer');
    
    if (questionElement && answerElement && userAnswerElement) {
        questionElement.innerText = flashcard.question;
        answerElement.style.display = 'none';
        userAnswerElement.value = '';
        console.log('Flashcard displayed successfully');
    } else {
        console.error('One or more elements not found:', { questionElement, answerElement, userAnswerElement });
    }
}