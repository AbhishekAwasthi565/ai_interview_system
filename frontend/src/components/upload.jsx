


import { useState } from "react";
import API from "../api";

function Upload({ setQuestion, setSessionId }) {

  const [file, setFile] = useState(null);
  const [role, setRole] = useState("AI/ML Engineer");
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {

    if (!file) {
      alert("Select resume");
      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();
      formData.append("file", file);
      formData.append("role", role);

      const res = await API.post("/upload", formData);

      console.log("UPLOAD RESPONSE:", res.data);

      if (res.data.success) {

        setQuestion(res.data.question);
        setSessionId(res.data.session_id);

      } else {

        alert(res.data.error || "Upload failed");
      }

    } catch (err) {

      console.error("UPLOAD ERROR:", err.response?.data || err);

      alert("Backend error during upload");

    } finally {

      setLoading(false);
    }
  };

  return (
    <div>

      <h2>Upload Resume</h2>

      <select
        value={role}
        onChange={(e) => setRole(e.target.value)}
      >
        <option>AI/ML Engineer</option>
        <option>Backend Engineer</option>
        <option>Frontend Engineer</option>
      </select>

      <br /><br />

      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <br /><br />

      <button onClick={handleUpload} disabled={loading}>
        {loading ? "Uploading..." : "Start Interview"}
      </button>

    </div>
  );
}

export default Upload;