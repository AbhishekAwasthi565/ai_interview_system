




import { useState } from "react";
import API from "../api";

function Chat({ question, sessionId, setQuestion }) {

  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const submitAnswer = async () => {

    if (!answer) {
      alert("Write answer first");
      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();

      formData.append("session_id", sessionId);
      formData.append("answer", answer);

      const res = await API.post("/next", formData);

      console.log("NEXT RESPONSE:", res.data);

      if (res.data.completed) {

        alert("Interview Completed 🎉");

        setQuestion("");

        return;
      }

      setQuestion(res.data.question);

      setAnswer("");

    } catch (err) {

      console.error("ANSWER ERROR:", err.response?.data || err);

      alert("Error submitting answer");

    } finally {

      setLoading(false);
    }
  };

  return (
    <div>

      <h2>Interview Question</h2>

      <p>
        <b>{question}</b>
      </p>

      <textarea
        rows="6"
        cols="60"
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
      />

      <br /><br />

      <button onClick={submitAnswer} disabled={loading}>
        {loading ? "Submitting..." : "Submit"}
      </button>

    </div>
  );
}

export default Chat;