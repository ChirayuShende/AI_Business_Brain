import { useEffect, useState } from "react";
import API from "../services/api";

import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

function Forecast() {
  const [forecast, setForecast] = useState([]);

  const token = localStorage.getItem("token");

  useEffect(() => {
    fetchForecast();
  }, []);

  const fetchForecast = async () => {
    const response = await API.get("/forecast", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });

    setForecast(response.data.forecast);
  };

  return (
    <div className="p-10">
      <h1 className="text-4xl font-bold mb-10">Sales Forecast</h1>

      <div className="bg-white p-8 rounded-xl shadow">
        <ResponsiveContainer width="100%" height={500}>
          <LineChart data={forecast}>
            <XAxis dataKey="ds" />

            <YAxis />

            <Tooltip />

            <Line dataKey="yhat" stroke="#2563eb" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

export default Forecast;
