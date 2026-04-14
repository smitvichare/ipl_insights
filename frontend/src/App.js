import React, { useEffect, useState } from "react";
import axios from "axios";
import { BarChart, Bar, XAxis, YAxis, Tooltip } from "recharts";

function App() {
  const [data, setData] = useState([]);

  useEffect(() => {
    axios.get("http://127.0.0.1:5000/top-batsmen")
      .then(res => {
        const formatted = res.data.map(item => ({
          name: item[0],
          runs: item[1]
        }));
        setData(formatted);
      });
  }, []);

  return (
    <div style={{ textAlign: "center" }}>
      <h1>IPL Analytics Dashboard</h1>

      <BarChart width={800} height={400} data={data}>
        <XAxis dataKey="name" />
        <YAxis />
        <Tooltip />
        <Bar dataKey="runs" />
      </BarChart>
    </div>
  );
}

export default App;
