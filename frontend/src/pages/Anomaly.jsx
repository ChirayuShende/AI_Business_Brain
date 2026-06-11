import { useEffect, useState } from "react";
import API from "../services/api";

function Anomaly() {
  const [data, setData] = useState([]);

  const token = localStorage.getItem("token");

  useEffect(() => {
    fetchAnomalies();
  }, []);

  const fetchAnomalies = async () => {
    const response = await API.get("/anomalies", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });

    setData(response.data.anomalies);
  };

  return (
    <div className="p-10">
      <h1 className="text-4xl font-bold mb-10">Detected Anomalies</h1>

      <table className="w-full bg-white shadow rounded-xl">
        <thead>
          <tr>
            <th>Date</th>
            <th>Sales</th>
            <th>Quantity</th>
            <th>Discount</th>
          </tr>
        </thead>

        <tbody>
          {data.map((row, index) => (
            <tr key={index}>
              <td>{row.transaction_date}</td>
              <td>{row.sales_amount}</td>
              <td>{row.quantity}</td>
              <td>{row.discount_pct}%</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Anomaly;
