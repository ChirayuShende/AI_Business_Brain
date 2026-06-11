import { useEffect, useState } from "react";
import API from "../services/api";

function History() {
  const [history, setHistory] = useState([]);

  useEffect(() => {
    loadHistory();
  }, []);

  const loadHistory = async () => {
    try {
      const res = await API.get("/prediction-history");

      setHistory(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div>
      <h1>Prediction History</h1>

      {history.map((record) => (
        <div
          key={record.id}
          style={{
            border: "1px solid gray",
            margin: "10px",
            padding: "10px",
          }}
        >
          <h3>Prediction #{record.id}</h3>

          <p>
            <strong>Forecast:</strong> {record.forecast_summary}
          </p>

          <p>
            <strong>Demand:</strong> {record.demand_summary}
          </p>

          <p>
            <strong>Anomaly:</strong> {record.anomaly_summary}
          </p>

          <p>
            <strong>Date:</strong> {record.created_at}
          </p>
        </div>
      ))}
    </div>
  );
}

export default History;
