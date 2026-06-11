import { Link } from "react-router-dom";

function Sidebar() {
  return (
    <div
      style={{
        width: "250px",
        minHeight: "100vh",
        borderRight: "1px solid gray",
        padding: "20px",
      }}
    >
      <h2>AI Business Brain</h2>

      <ul style={{ listStyle: "none" }}>
        <li>
          <Link to="/dashboard">Dashboard</Link>
        </li>

        <li>
          <Link to="/forecast">Forecast</Link>
        </li>

        <li>
          <Link to="/demand">Demand</Link>
        </li>

        <li>
          <Link to="/anomaly">Anomaly</Link>
        </li>

        <li>
          <Link to="/history">History</Link>
        </li>

        <li>
          <Link to="/datasets">Datasets</Link>
        </li>

        <li>
          <Link to="/profile">Profile</Link>
        </li>
      </ul>
    </div>
  );
}

export default Sidebar;
