def get_home_page() -> str:
    return """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Fraud Detection Dashboard</title>
  <style>
    :root {
      --bg-1: #07111f;
      --bg-2: #0f1d35;
      --panel: rgba(13, 23, 40, 0.78);
      --panel-border: rgba(148, 163, 184, 0.18);
      --text: #e5eefb;
      --muted: #9fb2cf;
      --accent: #38bdf8;
      --accent-2: #22c55e;
      --danger: #fb7185;
      --warning: #f59e0b;
      --shadow: 0 24px 80px rgba(0, 0, 0, 0.35);
      --radius: 24px;
    }

    * { box-sizing: border-box; }

    body {
      margin: 0;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      color: var(--text);
      background:
        radial-gradient(circle at top left, rgba(56, 189, 248, 0.18), transparent 28%),
        radial-gradient(circle at 80% 20%, rgba(34, 197, 94, 0.12), transparent 22%),
        linear-gradient(160deg, var(--bg-1), var(--bg-2));
      min-height: 100vh;
      padding: 32px 18px;
    }

    .shell {
      width: min(1480px, 100%);
      margin: 0 auto;
    }

    .hero {
      display: grid;
      gap: 18px;
      grid-template-columns: 1.3fr 0.7fr;
      align-items: stretch;
      margin-bottom: 22px;
    }

    .card {
      background: var(--panel);
      border: 1px solid var(--panel-border);
      border-radius: var(--radius);
      box-shadow: var(--shadow);
      backdrop-filter: blur(14px);
    }

    .hero-main {
      padding: 30px;
    }

    .eyebrow {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-size: 0.85rem;
      color: var(--accent);
      text-transform: uppercase;
      letter-spacing: 0.16em;
      margin-bottom: 14px;
    }

    .title {
      margin: 0;
      font-size: clamp(2rem, 4vw, 4rem);
      line-height: 1.02;
    }

    .subtitle {
      margin: 16px 0 0;
      max-width: 62ch;
      color: var(--muted);
      font-size: 1.02rem;
      line-height: 1.7;
    }

    .hero-aside {
      padding: 24px;
      display: grid;
      gap: 12px;
    }

    .metric {
      padding: 18px;
      border-radius: 18px;
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.08);
    }

    .metric-label {
      color: var(--muted);
      font-size: 0.9rem;
      margin-bottom: 8px;
    }

    .metric-value {
      font-size: 1.2rem;
      font-weight: 700;
    }

    .layout {
      display: grid;
      grid-template-columns: 1.05fr 0.95fr;
      gap: 18px;
      align-items: start;
    }

    .panel {
      padding: 24px;
    }

    .section-title {
      margin: 0 0 6px;
      font-size: 1.25rem;
    }

    .section-subtitle {
      margin: 0 0 20px;
      color: var(--muted);
      font-size: 0.95rem;
      line-height: 1.6;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 14px;
    }

    .field {
      display: grid;
      gap: 8px;
    }

    .field label {
      font-size: 0.9rem;
      color: #cbd5e1;
    }

    .field input {
      width: 100%;
      padding: 13px 14px;
      border-radius: 14px;
      border: 1px solid rgba(148, 163, 184, 0.25);
      background: rgba(2, 6, 23, 0.45);
      color: var(--text);
      outline: none;
      transition: border-color 0.2s ease, transform 0.2s ease;
    }

    .field input:focus {
      border-color: rgba(56, 189, 248, 0.8);
      transform: translateY(-1px);
    }

    .actions {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      margin-top: 18px;
    }

    button {
      border: none;
      border-radius: 999px;
      padding: 12px 18px;
      cursor: pointer;
      font-weight: 700;
      letter-spacing: 0.01em;
      transition: transform 0.2s ease, opacity 0.2s ease, box-shadow 0.2s ease;
    }

    button:hover { transform: translateY(-1px); }

    .primary {
      background: linear-gradient(135deg, var(--accent), #8b5cf6);
      color: white;
      box-shadow: 0 12px 30px rgba(56, 189, 248, 0.22);
    }

    .secondary {
      background: rgba(255, 255, 255, 0.07);
      color: var(--text);
      border: 1px solid rgba(255, 255, 255, 0.12);
    }

    .result {
      display: grid;
      gap: 14px;
    }

    .result-box {
      padding: 20px;
      border-radius: 20px;
      background: linear-gradient(180deg, rgba(2, 6, 23, 0.6), rgba(15, 23, 42, 0.85));
      border: 1px solid rgba(148, 163, 184, 0.18);
    }

    .status {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 12px;
      border-radius: 999px;
      font-weight: 700;
      margin-bottom: 12px;
    }

    .status.fraud { background: rgba(251, 113, 133, 0.15); color: #fecdd3; }
    .status.safe { background: rgba(34, 197, 94, 0.14); color: #bbf7d0; }
    .status.idle { background: rgba(148, 163, 184, 0.12); color: #cbd5e1; }

    .score {
      font-size: clamp(2rem, 6vw, 4rem);
      font-weight: 800;
      margin: 8px 0;
      letter-spacing: -0.04em;
    }

    .small {
      color: var(--muted);
      line-height: 1.6;
    }

    .examples {
      display: grid;
      gap: 10px;
      margin-top: 16px;
    }

    .example-row {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }

    .pill {
      background: rgba(255, 255, 255, 0.07);
      color: #dbeafe;
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 999px;
      padding: 9px 12px;
      cursor: pointer;
    }

    .footer-note {
      margin-top: 16px;
      color: var(--muted);
      font-size: 0.92rem;
    }

    @media (max-width: 920px) {
      .hero, .layout { grid-template-columns: 1fr; }
      .grid { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <div class="shell">
    <section class="hero">
      <div class="card hero-main">
        <div class="eyebrow">Fraud Detection API</div>
        <h1 class="title">Transaction risk checker with ML + FastAPI + Docker</h1>
        <p class="subtitle">
          This demo analyzes a transaction amount, time, location change, device change, and failed attempts
          to estimate whether the transaction looks fraudulent. It is designed as a clean B.Tech project demo
          with an API, a UI, and DevOps workflow support.
        </p>
      </div>
      <div class="card hero-aside">
        <div class="metric">
          <div class="metric-label">Backend</div>
          <div class="metric-value">FastAPI</div>
        </div>
        <div class="metric">
          <div class="metric-label">Model</div>
          <div class="metric-value">Random Forest</div>
        </div>
        <div class="metric">
          <div class="metric-label">DevOps</div>
          <div class="metric-value">Docker + GitHub Actions</div>
        </div>
      </div>
    </section>

    <section class="layout">
      <div class="card panel">
        <h2 class="section-title">Enter transaction details</h2>
        <p class="section-subtitle">Use the sample buttons or type your own values, then click Predict Risk.</p>
        <div class="grid">
          <div class="field">
            <label for="amount">Amount</label>
            <input id="amount" type="number" step="0.01" value="7000" />
          </div>
          <div class="field">
            <label for="transaction_time">Transaction Time (0-23)</label>
            <input id="transaction_time" type="number" min="0" max="23" value="2" />
          </div>
          <div class="field">
            <label for="location_change">Location Change (0 or 1)</label>
            <input id="location_change" type="number" min="0" max="1" value="1" />
          </div>
          <div class="field">
            <label for="device_change">Device Change (0 or 1)</label>
            <input id="device_change" type="number" min="0" max="1" value="1" />
          </div>
          <div class="field" style="grid-column: 1 / -1;">
            <label for="failed_attempts">Failed Attempts</label>
            <input id="failed_attempts" type="number" min="0" value="4" />
          </div>
        </div>
        <div class="actions">
          <button class="primary" onclick="predictFraud()">Predict Risk</button>
          <button class="secondary" onclick="fillFraudSample()">Fraud Sample</button>
          <button class="secondary" onclick="fillSafeSample()">Safe Sample</button>
        </div>
        <div class="examples">
          <div class="small">Sample payload for API docs:</div>
          <div class="example-row">
            <button class="pill" onclick="fillFraudSample()">High-risk example</button>
            <button class="pill" onclick="fillSafeSample()">Low-risk example</button>
          </div>
        </div>
      </div>

      <div class="card panel result">
        <h2 class="section-title">Prediction result</h2>
        <p class="section-subtitle">The result updates instantly after the API responds.</p>
        <div class="result-box">
          <div id="status" class="status idle">Waiting for input</div>
          <div id="prediction" class="score">-</div>
          <div id="probability" class="small">Fraud probability will appear here.</div>
          <div id="message" class="footer-note">
            The API endpoint used here is <code>/predict</code>, so you can also test the same logic from Swagger.
          </div>
        </div>
      </div>
    </section>
  </div>

  <script>
    function setResult(statusText, statusClass, predictionText, probabilityText) {
      const status = document.getElementById("status");
      const prediction = document.getElementById("prediction");
      const probability = document.getElementById("probability");

      status.className = `status ${statusClass}`;
      status.textContent = statusText;
      prediction.textContent = predictionText;
      probability.textContent = probabilityText;
    }

    function getPayload() {
      return {
        amount: parseFloat(document.getElementById("amount").value),
        transaction_time: parseInt(document.getElementById("transaction_time").value, 10),
        location_change: parseInt(document.getElementById("location_change").value, 10),
        device_change: parseInt(document.getElementById("device_change").value, 10),
        failed_attempts: parseInt(document.getElementById("failed_attempts").value, 10)
      };
    }

    function fillFraudSample() {
      document.getElementById("amount").value = 7000;
      document.getElementById("transaction_time").value = 2;
      document.getElementById("location_change").value = 1;
      document.getElementById("device_change").value = 1;
      document.getElementById("failed_attempts").value = 4;
      setResult("High-risk sample loaded", "idle", "Fraud / Not Fraud", "Click Predict Risk to evaluate this sample.");
    }

    function fillSafeSample() {
      document.getElementById("amount").value = 200;
      document.getElementById("transaction_time").value = 14;
      document.getElementById("location_change").value = 0;
      document.getElementById("device_change").value = 0;
      document.getElementById("failed_attempts").value = 0;
      setResult("Low-risk sample loaded", "idle", "Fraud / Not Fraud", "Click Predict Risk to evaluate this sample.");
    }

    async function predictFraud() {
      const payload = getPayload();
      setResult("Evaluating transaction...", "idle", "Working", "Calling ML model through FastAPI.");

      try {
        const response = await fetch("/predict", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload)
        });

        if (!response.ok) {
          throw new Error(`Request failed with status ${response.status}`);
        }

        const data = await response.json();
        const isFraud = data.prediction === "Fraud";
        setResult(
          isFraud ? "Fraud detected" : "Transaction looks normal",
          isFraud ? "fraud" : "safe",
          data.prediction,
          `Fraud probability: ${(data.fraud_probability * 100).toFixed(2)}%`
        );
      } catch (error) {
        setResult("Prediction failed", "idle", "Error", error.message);
      }
    }
  </script>
</body>
</html>
"""

