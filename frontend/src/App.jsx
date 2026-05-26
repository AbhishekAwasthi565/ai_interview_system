


import { useState } from "react";
import Upload from "./components/Upload";
import Chat from "./components/Chat";
import "./App.css";

function App() {

  const [question, setQuestion] = useState("");
  const [sessionId, setSessionId] = useState("");

  return (
    <div style={{ padding: "30px", fontFamily: "Arial" }}>
      <h1>🧠 AI Interview System</h1>

      {!question ? (
        <Upload
          setQuestion={setQuestion}
          setSessionId={setSessionId}
        />
      ) : (
        <Chat
          question={question}
          sessionId={sessionId}
          setQuestion={setQuestion}
        />
      )}
    </div>
  );
}

export default App;