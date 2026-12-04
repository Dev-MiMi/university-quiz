const sampleTopics = [
  { id: "recall", name: "Active Recall", icon: "target", tone: "" },
  { id: "planning", name: "Study Planning", icon: "notebook", tone: "tone-lilac" },
  { id: "exams", name: "Exam Prep", icon: "list", tone: "tone-peach" },
];

const sampleQuestions = [
  {
    id: "recall-1", topic: "recall",
    prompt: "Which activity is an example of active recall?",
    choices: [
      "Highlighting the key ideas in a chapter",
      "Closing your notes and explaining the topic from memory",
      "Reading the chapter again before bed",
      "Copying a definition into your notebook",
    ],
    correct: 1,
    explanation: "Active recall means retrieving an idea from memory. Close your notes first, then use them to check what you remembered.",
  },
  {
    id: "recall-2", topic: "recall",
    prompt: "How should you use a flashcard to practice retrieval?",
    choices: [
      "Read both sides together",
      "Sort the cards by how long their answers are",
      "Try to answer the prompt before flipping the card",
      "Look at the answer first and then read the prompt",
    ],
    correct: 2,
    explanation: "Making an attempt before you see the answer gives you practice retrieving it. Flipping the card provides feedback.",
  },
  {
    id: "planning-1", topic: "planning",
    prompt: "Which plan uses spaced practice?",
    choices: [
      "Study for three hours the night before the exam",
      "Review the topic in short sessions on several different days",
      "Read the entire chapter twice in one sitting",
      "Skip the topic until the next lecture",
    ],
    correct: 1,
    explanation: "Spaced practice spreads your study sessions across time, giving you opportunities to retrieve the material again after a gap.",
  },
  {
    id: "planning-2", topic: "planning",
    prompt: "Which study goal is easiest to check off at the end of a session?",
    choices: [
      "Finish five practice problems and check each answer",
      "Get better at the course",
      "Understand everything in the chapter",
      "Feel more prepared for the exam",
    ],
    correct: 0,
    explanation: "A specific task with a clear finish makes it easy to see what you completed and plan what to do next.",
  },
  {
    id: "exams-1", topic: "exams",
    prompt: "After scoring a practice test, what should you do with a missed question?",
    choices: [
      "Record the score and move on",
      "Memorize the letter of the right answer",
      "Review only the questions you answered correctly",
      "Work out where your reasoning went wrong, then try it again",
    ],
    correct: 3,
    explanation: "Finding the step where you went wrong gives you something specific to practice before you retry the question.",
  },
  {
    id: "exams-2", topic: "exams",
    prompt: "What can a timed practice quiz help you assess?",
    choices: [
      "How long your lecturer spent preparing the exam",
      "Which exact questions will appear on the exam",
      "Whether your pace leaves time to finish and review",
      "Which grade the rest of the class will receive",
    ],
    correct: 2,
    explanation: "A timed quiz helps you see how quickly you can answer questions and whether you need to adjust your pace.",
  },
];
