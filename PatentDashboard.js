import React, { useState } from 'react';

function PatentDashboard() {

  const [idea, setIdea] = useState('');

  return (
    <div style={{ padding: "20px" }}>
      <h1>AI Patent Analysis & Strategy Tool</h1>

      <input
        type="text"
        placeholder="Enter invention idea"
        value={idea}
        onChange={(e) => setIdea(e.target.value)}
      />

      <button onClick={() => alert(`Analyzing ${idea}`)}>
        Analyze Patent
      </button>
    </div>
  );
}

export default PatentDashboard;