
import { useState } from 'react'
import './App.css'
const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'


function App() {
  const [studentName, setStudentName] = useState('')
  const [debugLanguage, setDebugLanguage] = useState("Python");
const [debugCode, setDebugCode] = useState("");
const [debugError, setDebugError] = useState("");
const [debugResponse, setDebugResponse] = useState("");
const [debugLoading, setDebugLoading] = useState(false);
  const [questions, setQuestions] = useState([])
  const [answers, setAnswers] = useState({})
  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(false)
  const [topicResults, setTopicResults] = useState({})
  const [mentorOpen, setMentorOpen] = useState(false)
  const [mentorQuestion, setMentorQuestion] = useState('')
const [mentorResponse, setMentorResponse] = useState('')
const [mentorTopic, setMentorTopic] = useState('Python Basics')

  async function startAssessment() {
    if (!studentName.trim()) {
      setMessage('Please enter your name first.')
      return
    }

    setLoading(true)
    setMessage('')

    try {
      const response = await fetch(`${API_URL}/questions`)

      if (!response.ok) {
        throw new Error('Could not load questions.')
      }

      const data = await response.json()
      setQuestions(data.questions)
      setAnswers({})
    } catch {
      setMessage('Could not connect to the backend. Make sure it is running.')
    } finally {
      setLoading(false)
    }
  }

  

async function submitAssessment() {
  try {
    const response = await fetch(
      `${API_URL}/submit-assessment`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ answers }),
      }
      
    );

    if (!response.ok) {
      throw new Error("Assessment submission failed");
    }

    const data = await response.json();

    setTopicResults(data.topic_results);
    setMessage(
      `${studentName}, your score is ${data.score} out of ${data.total}.`
    );
  } catch (error) {
    setMessage("Unable to submit assessment. Please try again.");
  }
}


async function debugMyCode() {
  if (!debugCode.trim()) {
    setDebugResponse("Please enter your code first.");
    return;
  }

  setDebugLoading(true);
  setDebugResponse("🤖 AI is reviewing your code...");

  try {
    const response = await fetch(
      `${API_URL}/debug-code`,

      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          language: debugLanguage,
          code: debugCode,
          error_message: debugError,
        }),
      }
    );

    if (!response.ok) {
      throw new Error("Debug request failed");
    }

    const data = await response.json();
    setDebugResponse(data.answer);
  } catch (error) {
    setDebugResponse(
      "Unable to connect to the debugger. Please check that the backend and Ollama are running."
    );
  } finally {
    setDebugLoading(false);
  }
}



  return (
    <div className="app">
      <nav className="navbar">
        <h2>🚀 SkillBridge </h2>
        <span>Learn • Practice • Improve</span>
      </nav>

      <main className="hero">
        <p className="tagline">YOUR AI-POWERED LEARNING PARTNER</p>

        <h1>
          Build Your Skills.
          <br />
          <span>Bridge Your Future.</span>
        </h1>

        <p className="description">
          Assess your coding skills, discover your weak areas,
          and get personalized practice recommendations.
        </p>

        <div className="welcome-card">
          <h2>Welcome to SkillBridge AI!</h2>
          <p>Enter your name to start your coding assessment.</p>

          <input
            type="text"
            placeholder="Enter your name"
            value={studentName}
            onChange={(event) => setStudentName(event.target.value)}
          />

          <button onClick={startAssessment} disabled={loading}>
            {loading ? 'Loading...' : 'Start Assessment →'}
          </button>

          {message && <p role="status">{message}</p>}
        </div>

        {questions.length > 0 && (
          <section className="assessment">
            <h2>Coding Assessment</h2>
            <p>Select one answer for each question.</p>

            {questions.map((question, index) => (
              <div className="feature-card question-card" key={question.id}>
                <h3>
                  Question {index + 1}: {question.topic}
                </h3>
                <p>{question.question}</p>
                <p>Difficulty: {question.difficulty}</p>

                {question.options.map((option) => (
                  <label className="option" key={option}>
                    <input
                      type="radio"
                      name={`question-${question.id}`}
                      checked={answers[question.id] === option}
                      onChange={() =>
                        setAnswers({
                          ...answers,
                          [question.id]: option,
                        })
                      }
                    />
                    {option}
                  </label>
                ))}
              </div>
            ))}

            <button onClick={submitAssessment}>
              Submit Assessment
            </button>
          </section>
        )}


{Object.keys(topicResults).length > 0 && (
  <section className="assessment">
    <h2>📊 Your Topic-wise Performance</h2>

    {Object.entries(topicResults).map(([topic, result]) => (
      <div className="question-card" key={topic}>
        <h3>{topic}</h3>

        <p>
          Correct Answers: {result.correct} / {result.total}
        </p>

        <p>Accuracy: {result.accuracy}%</p>

        <div className="progress-bar">
          <div
            className="progress-fill"
            style={{ width: `${result.accuracy}%` }}
          />
        </div>

        <p>
          {result.accuracy >= 75
            ? "Strong topic! Keep practising."
            : "Needs improvement. Practise more questions."}
        </p>
      </div>
    ))}
  </section>
)}

{Object.keys(topicResults).length > 0 && (
  <section className="assessment">
    <h2>🎯 Personalized Practice Recommendations</h2>

    {Object.entries(topicResults)
      .filter(([topic, result]) => result.accuracy < 75)
      .map(([topic, result]) => (
        <div className="question-card" key={topic}>
          <h3>📚 Practise {topic}</h3>

          <p>
            Your current accuracy is {result.accuracy}%.
          </p>

          <p>
            Recommended action: Revise {topic} concepts
            and practise more questions.
          </p>
        </div>
      ))}

    {Object.values(topicResults).every(
      (result) => result.accuracy >= 75
    ) && (
      <p>
        Excellent work! All topics are above 75% accuracy.
        Keep practising to maintain your skills.
      </p>
    )}
  </section>
)}



        <div className="features">
          <div className="feature-card">
            <h3>📝 Coding Assessments</h3>
            <p>Test your programming knowledge.</p>
          </div>

          <div className="feature-card">
            <h3>📊 Skill Analysis</h3>
            <p>Identify your strengths and weak topics.</p>
          </div>

<div className="feature-card">
  <h3>🤖 AI Mentor</h3>
  <p>Get hints and personalized guidance.</p>

  <button onClick={() => setMentorOpen(!mentorOpen)}>
    {mentorOpen ? "Close Mentor" : "Open AI Mentor"}
  </button>

  {mentorOpen && (
    <div className="mentor-panel">
      <h4>Ask your programming mentor</h4>

      <p>Select a topic to get started with learning guidance.</p>

      <select
  id="mentor-topic"
  value={mentorTopic}
  onChange={(e) => setMentorTopic(e.target.value)}
>
        <option>Python Basics</option>
        <option>Data Structures</option>
        <option>Algorithms</option>
        <option>OOP</option>
        <option>DBMS</option>
        <option>SQL</option>
        <option>Operating Systems</option>
        <option>Computer Networks</option>
        <option>Machine Learning</option>
      </select>

      
<textarea
  id="mentor-question"
  value={mentorQuestion}
  onChange={(e) => setMentorQuestion(e.target.value)}
  placeholder="Ask a programming question..."
  rows="4"
/>


<button
  
onClick={async () => {
  if (!mentorQuestion.trim()) {
    setMentorResponse("Please enter a programming question first.");
    return;
  }

  setMentorResponse("🤖 AI Mentor is thinking...");

  try {
    const response = await fetch(
      `${API_URL}/ai-mentor`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          topic: mentorTopic,
          question: mentorQuestion,
        }),
      }
    );

    if (!response.ok) {
      throw new Error("AI request failed");
    }

    const data = await response.json();
    setMentorResponse(data.answer);
  } catch (error) {
    setMentorResponse(
      "Unable to connect to AI Mentor. Please check whether the backend and Ollama are running."
    );
  }
}}

>
  Ask Mentor
</button>


{mentorResponse && (
  <p className="mentor-response">{mentorResponse}</p>
)}


      
    </div>
  )}
</div>


          
        </div>
        {/* AI Code Debugger */}
        
<section className="assessment">
  <h2>🐞 AI Code Debugger</h2>
  <p>Paste your code and let SkillBridge  help you find and fix errors.</p>

  <label htmlFor="debug-language">Programming Language</label>
  <select
    id="debug-language"
    value={debugLanguage}
    onChange={(e) => setDebugLanguage(e.target.value)}
  >
    <option>Python</option>
    <option>JavaScript</option>
    <option>Java</option>
    <option>C</option>
    <option>C++</option>
  </select>

  <label htmlFor="debug-code">Your Code</label>
  <textarea
    id="debug-code"
    value={debugCode}
    onChange={(e) => setDebugCode(e.target.value)}
    placeholder="Paste your code here..."
    rows={10}
  />

  <label htmlFor="debug-error">Error Message (optional)</label>
  <textarea
    id="debug-error"
    value={debugError}
    onChange={(e) => setDebugError(e.target.value)}
    placeholder="Paste the error message here..."
    rows={3}
  />

  <button onClick={debugMyCode} disabled={debugLoading}>
    {debugLoading ? "Debugging..." : "🐞 Debug My Code"}
  </button>

  {debugResponse && (
    <div className="question-card">
      <h3>🤖 AI Debugging Results</h3>
      <pre style={{ whiteSpace: "pre-wrap", overflowWrap: "anywhere" }}>
        {debugResponse}
      </pre>
    </div>
  )}
</section>


      </main>
    </div>
  )
}

export default App
