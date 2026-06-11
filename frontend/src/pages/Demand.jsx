import { useEffect, useState } from "react";
import API from "../services/api";

function Demand() {
  const [data, setData] = useState(null);

  useEffect(() => {
    loadDemand();
  }, []);

  const loadDemand = async () => {
    try {
      const res = await API.get("/demand");

      setData(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div>
      <h1>Demand Prediction</h1>

      {data && (
        <>
          <h3>MAE: {data.mean_absolute_error}</h3>

          <table border="1">
            <thead>
              <tr>
                <th>Actual</th>
                <th>Predicted</th>
              </tr>
            </thead>

            <tbody>
              {data.predictions?.slice(0, 20).map((item, index) => (
                <tr key={index}>
                  <td>{item.actual}</td>
                  <td>{item.predicted}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </>
      )}
    </div>
  );
}

export default Demand;
