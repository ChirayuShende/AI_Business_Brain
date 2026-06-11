import { useState, useEffect } from "react";

import API from "../services/api";

import {
  LineChart,
  Line,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

import { useNavigate } from "react-router-dom";

function Dashboard() {
  const [file, setFile] = useState(null);

  const [insights, setInsights] = useState([]);

  const token = localStorage.getItem("token");

const [stats, setStats] = useState({
  total_revenue: 0,
  growth_rate: 0,
  forecast_average: 0,
  anomaly_count: 0,
});

  const [chartData, setChartData] = useState([]);

  const [uploading, setUploading] = useState(false);

  const [generatingInsights, setGeneratingInsights] = useState(false);

  const [monthlyRevenue, setMonthlyRevenue] = useState([]);

  const [topCategories, setTopCategories] = useState([]);

  const [bestProducts, setBestProducts] = useState([]);

  const [customerSegments, setCustomerSegments] = useState([]);

  const navigate = useNavigate();

  // -----------------------------------
  // Upload Dataset
  // -----------------------------------

  const handleUpload = async () => {
    if (!file) {
      alert("Please select CSV file");

      return;
    }

    try {
      setUploading(true);

      const formData = new FormData();

      formData.append("file", file);

const response = await API.post("/upload", formData, {
  headers: {
    Authorization: `Bearer ${token}`,
  },
});

if (response.data?.success === false) {
  alert(response.data?.message || "Upload failed");
  return;
}

alert(response.data?.message || "Dataset uploaded successfully");
      fetchDashboardStats();
      console.log("DASHBOARD RESPONSE:", response.data);
    } catch (error) {
      console.log(error);

      alert("Upload failed");
    } finally {
      setUploading(false);
    }
  };

  // -----------------------------------
  // Generate Insights
  // -----------------------------------

const generateInsights = async () => {
  try {
    setGeneratingInsights(true);

    const response = await API.get("/insights", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });

    const data = response?.data || {};

    if (data.success === false) {
      alert(data.message || "Failed to generate insights");
      setInsights([]);
      return;
    }

    const safeInsights = Array.isArray(data.insights) ? data.insights : [];

    setInsights(safeInsights);
  } catch (error) {
    console.log(error);

    setInsights([]);

    alert(error?.response?.data?.message || "Failed to generate insights");
  } finally {
    setGeneratingInsights(false);
  }
};

 const fetchDashboardStats = async () => {
  console.log("FETCH DASHBOARD STARTED");
   try {
     const response = await API.get("/dashboard-summary", {
       headers: {
         Authorization: `Bearer ${token}`,
       },
     });
      console.log("DASHBOARD SUMMARY RESPONSE:", response.data);

     const data = response?.data || {};

     setStats({
       total_revenue: data?.total_revenue || 0,

       growth_rate: data?.growth_rate || 0,

       forecast_average: data?.forecast_average || 0,

       anomaly_count: data?.anomaly_count || 0,
     });

     const forecastChart = data?.forecast_chart || [];

     setChartData(
       forecastChart.map((item, index) => ({
         day: index + 1,
         sales: item?.yhat || item?.sales || item || 0,
       })),
     );

     setMonthlyRevenue(data?.monthly_revenue_chart || []);

     setTopCategories(data?.top_categories || []);

     setBestProducts(data?.best_products || []);

     setCustomerSegments(data?.customer_segments || []);
   } catch (error) {
 console.log("DASHBOARD ERROR:", error);

 console.log("DASHBOARD ERROR RESPONSE:", error?.response?.data);
     setStats({
       total_revenue: 0,
       growth_rate: 0,
       forecast_average: 0,
       anomaly_count: 0,
     });

     setChartData([]);
     setMonthlyRevenue([]);
     setTopCategories([]);
     setBestProducts([]);
     setCustomerSegments([]);
   }
 };

 useEffect(() => {
   if (!token) {
     navigate("/");
     return;
   }

   fetchDashboardStats();
   
 }, []);
  const downloadReport = async () => {
    try {
      const response = await API.get("/download-report", {
        headers: {
          Authorization: `Bearer ${token}`,
        },
        responseType: "blob",
      });

      const url = window.URL.createObjectURL(new Blob([response.data]));

      const link = document.createElement("a");

      link.href = url;

      link.setAttribute("download", "business_report.pdf");

      document.body.appendChild(link);

      link.click();
    } catch (error) {
      console.log(error);
    }
  };
  return (
    <div className="min-h-screen flex bg-gray-100">
      {/* Sidebar */}

      <div className="w-[250px] bg-gray-900 text-white p-6">
        <h1 className="text-3xl font-bold mb-10">AI Business Brain</h1>

        <ul className="space-y-4">
          <li className="hover:text-blue-400 cursor-pointer">Dashboard</li>

          <li
            className="hover:text-blue-400 cursor-pointer"
            onClick={() => navigate("/forecast")}
          >
            Forecast
          </li>

          <li className="hover:text-blue-400 cursor-pointer">Analytics</li>
          <li
            className="hover:text-blue-400 cursor-pointer"
            onClick={() => navigate("/anomalies")}
          >
            Anomalies
          </li>

          <li className="hover:text-blue-400 cursor-pointer">Reports</li>
          <button
            onClick={downloadReport}
            className="
  bg-purple-600
  text-white
  px-6
  py-3
  rounded-lg
  hover:bg-purple-700
"
          >
            Download Report
          </button>
        </ul>
      </div>

      {/* Main Content */}

      <div className="flex-1 p-10">
        {/* Header */}
        <div className="flex justify-between items-center mb-10">
          <div>
            <h1 className="text-4xl font-bold">Business Dashboard</h1>

            <p className="text-gray-500">AI Powered Business Intelligence</p>
          </div>

          <button
            className="bg-red-500 text-white px-5 py-2 rounded-lg"
            onClick={() => {
              localStorage.removeItem("token");
              window.location.href = "/";
            }}
          >
            Logout
          </button>
        </div>
        {/* Analytics Cards */}
        {/* <div className="grid grid-cols-4 gap-6 mb-10">
          <div className="bg-white p-6 rounded-2xl shadow">
            <h2 className="text-gray-500">Total Revenue</h2>

            <h1 className="text-3xl font-bold mt-2">₹2.4M</h1>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow">
            <h2 className="text-gray-500">Growth Rate</h2>

            <h1 className="text-3xl font-bold mt-2">+18%</h1>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow">
            <h2 className="text-gray-500">Demand Forecast</h2>

            <h1 className="text-3xl font-bold mt-2">High</h1>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow">
            <h2 className="text-gray-500">Anomalies</h2>

            <h1 className="text-3xl font-bold mt-2">12</h1>
          </div>
        </div> */}
        <div className="grid grid-cols-4 gap-6 mb-10">
          <div className="bg-white p-6 rounded-2xl shadow">
            <h2 className="text-gray-500">Total Revenue</h2>

            <h1 className="text-3xl font-bold mt-2">
              ₹{(stats?.total_revenue || 0).toLocaleString()}{" "}
            </h1>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow">
            <h2 className="text-gray-500">Growth Rate</h2>

            <h1 className="text-3xl font-bold mt-2">{stats?.growth_rate || 0}%</h1>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow">
            <h2 className="text-gray-500">Forecast Average</h2>

            <h1 className="text-3xl font-bold mt-2">
              ₹{stats?.forecast_average || 0}
            </h1>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow">
            <h2 className="text-gray-500">Anomalies</h2>

            <h1 className="text-3xl font-bold mt-2">{stats?.anomaly_count || 0}</h1>
          </div>
          <div>
            <button
              onClick={downloadReport}
              className="
  bg-purple-600
  text-white
  px-6
  py-3
  rounded-lg
  hover:bg-purple-700
"
            >
              Download Report
            </button>
          </div>
        </div>
        <div className="bg-white p-8 rounded-2xl shadow mb-10">
          <h2 className="text-2xl font-bold mb-6">Sales Forecast Chart</h2>

          <ResponsiveContainer width="100%" height={400}>
            <LineChart data={chartData}>
              <XAxis dataKey="day" />

              <YAxis />

              <Tooltip />

              <Line
                type="monotone"
                dataKey="sales"
                stroke="#2563eb"
                strokeWidth={3}
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
        {/* Monthly Revenue Chart */}
        <div className="bg-white p-8 rounded-2xl shadow mb-10">
          <h2 className="text-2xl font-bold mb-6">Monthly Revenue Trend</h2>

          <ResponsiveContainer width="100%" height={350}>
            <BarChart data={monthlyRevenue}>
              <XAxis dataKey="month" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="sales_amount" fill="#2563eb" />
            </BarChart>
          </ResponsiveContainer>
        </div>
        {/* Top Categories Chart */}
        <div className="bg-white p-8 rounded-2xl shadow mb-10">
          <h2 className="text-2xl font-bold mb-6">Top Product Categories</h2>

          <ResponsiveContainer width="100%" height={350}>
            <BarChart data={topCategories}>
              <XAxis dataKey="category" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="revenue" fill="#16a34a" />
            </BarChart>
          </ResponsiveContainer>
        </div>
        {/* best Selling prododucts table */}
        <div className="bg-white p-8 rounded-2xl shadow mb-10">
          <h2 className="text-2xl font-bold mb-6">Best Selling Products</h2>

          <table className="w-full">
            <thead>
              <tr className="border-b">
                <th className="text-left py-3">Product</th>

                <th className="text-left py-3">Quantity Sold</th>
              </tr>
            </thead>

            <tbody>
              {(bestProducts || []).map((item, index) => (
                <tr key={index} className="border-b">
                  <td className="py-3">{item.product}</td>

                  <td className="py-3">{item.quantity}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* Upload Section */}
        {/* <div className="bg-white p-8 rounded-2xl shadow mb-10">
          <h2 className="text-2xl font-bold mb-6">Upload Business Dataset</h2>

          <input
            type="file"
            accept=".csv"
            onChange={(e) => setFile(e.target.files[0])}
            className="mb-4"
          />

          <br />

          <button
            onClick={handleUpload}
            className="bg-blue-600 text-white px-6 py-3 rounded-lg"
          >
            Upload Dataset
          </button>
        </div> */}
        <div className="bg-white p-8 rounded-2xl shadow mb-10">
          <h2 className="text-2xl font-bold mb-2">Upload Business Dataset</h2>

          <p className="text-gray-500 mb-6">
            Upload your CSV business data for AI analysis
          </p>

          <label
            className="
      border-2
      border-dashed
      border-blue-400
      rounded-2xl
      p-10
      flex
      flex-col
      items-center
      justify-center
      cursor-pointer
      hover:bg-blue-50
      transition
    "
          >
            <input
              type="file"
              accept=".csv"
              hidden
              onChange={(e) => setFile(e.target.files[0])}
            />

            <div className="text-5xl mb-4">📂</div>

            <h3 className="text-xl font-semibold">Click to Upload CSV</h3>

            <p className="text-gray-500 mt-2">
              {file ? file.name : "Select your dataset file"}
            </p>
          </label>

          <button
            onClick={handleUpload}
            disabled={uploading}
            className="
      mt-6
      bg-blue-600
      text-white
      px-6
      py-3
      rounded-xl
      hover:bg-blue-700
      disabled:bg-gray-400
      flex
      items-center
      gap-3
    "
          >
            {uploading ? (
              <>
                <div
                  className="
            w-5
            h-5
            border-2
            border-white
            border-t-transparent
            rounded-full
            animate-spin
          "
                ></div>
                Uploading...
              </>
            ) : (
              "Upload Dataset"
            )}
          </button>
        </div>
        {/* Insights Section */}
        <div className="bg-white p-8 rounded-2xl shadow">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-2xl font-bold">AI Business Insights</h2>

            {/* <button
              onClick={generateInsights}
              className="bg-green-600 text-white px-6 py-3 rounded-lg"
            >
              Generate Insights
            </button> */}
            <button
              onClick={generateInsights}
              disabled={generatingInsights}
              className="
    bg-green-600
    text-white
    px-6
    py-3
    rounded-lg
    hover:bg-green-700
    disabled:bg-gray-400
    flex
    items-center
    gap-3
  "
            >
              {generatingInsights ? (
                <>
                  <div
                    className="
          w-5
          h-5
          border-2
          border-white
          border-t-transparent
          rounded-full
          animate-spin
        "
                  ></div>
                  Generating...
                </>
              ) : (
                "Generate Insights"
              )}
            </button>
          </div>

          <div className="space-y-4">
            {(insights || []).map((item, index) => (
              <div key={index} className="p-4 bg-gray-100 rounded-lg">
                {item}
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
