import { useState } from "react";
import { parseRule } from "./api";

function App() {
  const [input, setInput] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setLoading(true);
    const res = await parseRule(input);
    setResult(res);
    setLoading(false);
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>🧠 Cognitive Parser</h1>

      <input
        type="text"
        placeholder="Enter rule..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
        style={{ width: "400px", padding: "10px" }}
      />

      <br /><br />

      <button onClick={handleSubmit}>
        {loading ? "Processing..." : "Parse Rule"}
      </button>

      <br /><br />

      {result && (
        <pre style={{ background: "#eee", padding: "20px" }}>
          {JSON.stringify(result, null, 2)}
        </pre>
      )}
    </div>
  );
}

export default App;
