import { useEffect, useState } from "react";
import API from "../services/api";

function Datasets() {
  const [datasets, setDatasets] = useState([]);

  useEffect(() => {
    loadDatasets();
  }, []);

  const loadDatasets = async () => {
    try {
      const res = await API.get("/my-datasets");

      setDatasets(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const deleteDataset = async (id) => {
    try {
      await API.delete(`/dataset/${id}`);

      loadDatasets();
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div>
      <h1>My Datasets</h1>

      {datasets.map((dataset) => (
        <div
          key={dataset.id}
          style={{
            border: "1px solid gray",
            margin: "10px",
            padding: "10px",
          }}
        >
          <h3>{dataset.filename}</h3>

          <button onClick={() => deleteDataset(dataset.id)}>Delete</button>
        </div>
      ))}
    </div>
  );
}

export default Datasets;
