import React, { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [data, setData] = useState({
    cpu: 0,
    ram: 0,
    disk: 0,
    battery: { percent: 0 }
  });

  const [services, setServices] = useState([]);

  const thresholds = {
    cpu: 50,
    ram: 50,
    disk: 50,
    battery: 20
  };

  useEffect(() => {
    const fetchData = async () => {
      try {
        const stats = await fetch(`${process.env.REACT_APP_API_URL}/stats`)
          .then(r => r.json());

        const serv = await fetch(`${process.env.REACT_APP_API_URL}/services`)
          .then(r => r.json());

        const safeServices = Array.isArray(serv) ? serv : [serv];

        setData(stats);
        setServices(safeServices);

      } catch (err) {
        console.error("Fetch Error:", err);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 2000);
    return () => clearInterval(interval);
  }, []);

  // 🔥 GROUPING LOGIC
  const pm2Services = services.filter(s =>
    s.name?.toLowerCase().includes("1880") ||
    s.name?.toLowerCase().includes("1881") ||
    s.name?.toLowerCase().includes("1882") ||
    s.name?.toLowerCase().includes("1885")
  );

  const nssmServices = services.filter(s =>
    s.name?.toLowerCase().includes("1883") ||
    s.name?.toLowerCase().includes("1884") ||
    s.name?.toLowerCase().includes("1887")
  );

  const systemServices = services.filter(s =>
    s.name?.toLowerCase().includes("mongo")
  );

  return (
    <div className="container">

      <h2>
        Windows Monitoring <span>System</span>
        <span className="live">LIVE</span>
      </h2>

      {/* 🔹 SYSTEM METRICS */}
      <div className="card">
        <Metric label="CPU" value={data.cpu} thresholds={thresholds} />
        <Metric label="Memory" value={data.ram} thresholds={thresholds} />
        <Metric label="Disk" value={data.disk} thresholds={thresholds} />

        {/* 🔋 BATTERY */}
        <div className="metric">
          <div className="metric-header">
            <span>
              Battery {
                typeof data.battery?.percent === "number"
                  ? data.battery.percent + "%"
                  : "N/A"
              }
            </span>
          </div>

          <div className="bar">
            <div
              className="fill"
              style={{
                width: `${data.battery?.percent || 0}%`,
                background:
                  data.battery?.percent < thresholds.battery
                    ? "#ef4444"
                    : "#22c55e"
              }}
            ></div>
          </div>

          <p style={{
            color:
              data.battery?.percent < thresholds.battery
                ? "#ef4444"
                : "#22c55e"
          }}>
            {data.battery?.percent < thresholds.battery
              ? "Charge battery"
              : "Battery good"}
          </p>
        </div>
      </div>

      {/* 🔥 SYSTEM SERVICES (TOP) */}
      <h3>System Services</h3>
      <div className="service-container">
        {systemServices.map((service, index) => (
          <ServiceCard service={service} key={index} />
        ))}
      </div>

      {/* 🔥 PM2 SERVICES */}
      <h3>PM2 Services</h3>
      <div className="service-container">
        {pm2Services.map((service, index) => (
          <ServiceCard service={service} key={index} />
        ))}
      </div>

      {/* 🔥 NSSM SERVICES */}
      <h3>NSSM Services</h3>
      <div className="service-container">
        {nssmServices.map((service, index) => (
          <ServiceCard service={service} key={index} />
        ))}
      </div>

    </div>
  );
}

// 🔥 SERVICE CARD
const ServiceCard = ({ service }) => (
  <div
    className="service-card"
    style={{
      borderLeft: service.status === "Running"
        ? "5px solid #22c55e"
        : "5px solid #ef4444"
    }}
  >
    <div className="service-title">
      <span>{service.name}</span>
      <span className={service.status === "Running" ? "green" : "red"}>
        ● {service.status?.toUpperCase()}
      </span>
    </div>

    <div className="service-stats">
      <span>CPU: {service.cpu || 0}%</span>
      <span>MEM: {service.memory || 0}%</span>
    </div>
  </div>
);

// 🔥 METRIC COMPONENT
const Metric = ({ label, value, thresholds }) => {
  let color = "#22c55e";
  let suggestion = "Normal";

  if (label === "CPU" && value > thresholds.cpu) {
    color = "#ef4444";
    suggestion = "Reduce running tasks";
  }

  if (label === "Memory" && value > thresholds.ram) {
    color = "#ef4444";
    suggestion = "Close unused apps";
  }

  if (label === "Disk" && value > thresholds.disk) {
    color = "#ef4444";
    suggestion = "Clear storage";
  }

  return (
    <div className="metric">
      <div className="metric-header">
        <span>{label} {value || 0}%</span>
      </div>

      <div className="bar">
        <div
          className="fill"
          style={{
            width: `${value || 0}%`,
            background: color
          }}
        ></div>
      </div>

      <p style={{ color }}>{suggestion}</p>
    </div>
  );
};

export default App;