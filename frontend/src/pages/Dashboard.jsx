import { useEffect, useState } from "react";
import Metric from "../components/Metric";
import ServiceCard from "../components/ServiceCard";
import { fetchStats, fetchServices } from "../services/api";
import "../App.css";

const Dashboard = () => {
  const [data, setData] = useState({
    cpu: 0,
    ram: 0,
    disk: 0,
    battery: { percent: 0 }
  });

  const [services, setServices] = useState([]);
  const [loading, setLoading] = useState(true);

  const thresholds = {
    cpu: 50,
    ram: 50,
    disk: 50,
    battery: 20
  };

  useEffect(() => {
    let isMounted = true;

    const loadData = async () => {
      try {
        const [stats, serv] = await Promise.all([
          fetchStats(),
          fetchServices()
        ]);

        if (!isMounted) return;

        // ✅ Update stats
        if (stats) {
          setData({
            cpu: Number(stats.cpu) || 0,
            ram: Number(stats.ram) || 0,
            disk: Number(stats.disk) || 0,
            battery: stats.battery || { percent: 0 }
          });
        }

        // ✅ Update services
        if (Array.isArray(serv)) {
          setServices(serv.map(s => ({ ...s })));
          setLoading(false);
        }

      } catch (err) {
        console.error("Error:", err);
      }
    };

    loadData();
    const interval = setInterval(loadData, 1000);

    return () => {
      isMounted = false;
      clearInterval(interval);
    };
  }, []);

  // 🔥 GROUP SERVICES
  const systemServices = services.filter(s => s.type === "system");
  const pm2Services = services.filter(s => s.type === "pm2");
  const nssmServices = services.filter(s => s.type === "nssm");

  return (
    <div className="container">

      <h2 className="title">
        Windows Monitoring <span>System</span>
        <span className="live"> LIVE</span>
      </h2>

      {/* 🔥 METRICS (UPDATED) */}
      <div className="metrics-grid">
        <Metric label="CPU" value={data.cpu} thresholds={thresholds} />
        <Metric label="Disk" value={data.disk} thresholds={thresholds} />
        <Metric label="Memory" value={data.ram} thresholds={thresholds} />

        {/* BATTERY */}
        <div className="metric">
          <div className="metric-header">
            Battery {data.battery?.percent || 0}%
          </div>

          <div className="bar">
            <div
              className="fill"
              style={{
                width: `${data.battery?.percent || 0}%`,
                background:
                  (data.battery?.percent || 0) < thresholds.battery
                    ? "#ef4444"
                    : "#22c55e"
              }}
            />
          </div>
        </div>
      </div>

      {/* SERVICES */}
      {loading ? (
        <p>Loading services...</p>
      ) : (
        <>
          {/* SYSTEM */}
          <h3>System Services</h3>
          <div className="service-container">
            {systemServices.map(s => (
              <ServiceCard key={s.name + s.status} service={s} />
            ))}
          </div>

          {/* PM2 */}
          <h3>PM2 Services</h3>
          <div className="service-container">
            {pm2Services.map(s => (
              <ServiceCard key={s.name + s.status} service={s} />
            ))}
          </div>

          {/* NSSM */}
          <h3>NSSM Services</h3>
          <div className="service-container">
            {nssmServices.map(s => (
              <ServiceCard key={s.name + s.status} service={s} />
            ))}
          </div>
        </>
      )}

    </div>
  );
};

export default Dashboard;