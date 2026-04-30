const Metric = ({ label, value, thresholds }) => {
  const val = Number(value) || 0;

  let color = "#22c55e";
  let suggestion = "Normal";

  if (label === "CPU" && val > thresholds.cpu) {
    color = "#ef4444";
    suggestion = "Reduce running tasks";
  }

  if (label === "Memory" && val > thresholds.ram) {
    color = "#ef4444";
    suggestion = "Close unused apps";
  }

  if (label === "Disk" && val > thresholds.disk) {
    color = "#ef4444";
    suggestion = "Clear storage";
  }

  return (
    <div className="metric">

      {/* 🔥 NEW CIRCLE (ADDED ONLY) */}
      <div
        className="circle"
        style={{
          background: `conic-gradient(${color} ${val}%, #334155 ${val}%)`
        }}
      >
        <div className="inner-circle">
          <span>{val}%</span>
        </div>
      </div>

      {/* 🔥 OLD TEXT (UNCHANGED) */}
      <div className="metric-header">
        {label}
      </div>

      <p style={{ color }}>{suggestion}</p>

    </div>
  );
};

export default Metric;