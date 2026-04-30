const ServiceCard = ({ service }) => {
  const cpu = Number(service.cpu) || 0;
  const memory = Number(service.memory) || 0;

  return (
    <div
      className="service-card"
      style={{
        borderLeft:
          service.status === "Running"
            ? "5px solid #22c55e"
            : "5px solid #ef4444"
      }}
    >
      <div className="service-title">
        <span>{service.name}</span>
        <span className={service.status === "Running" ? "green" : "red"}>
          ● {service.status}
        </span>
      </div>

      <div className="service-stats">
        <span>CPU: {cpu.toFixed(2)}%</span>
        <span>MEM: {memory.toFixed(2)}%</span>
      </div>
    </div>
  );
};

export default ServiceCard;