import { useEffect, useState } from "react";
import { getSensors } from "../services/api";

export default function SensorPanel() {
  const [data, setData] = useState({});

  useEffect(() => {
    const interval = setInterval(async () => {
      const res = await getSensors();
      setData(res);
    }, 1000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div>
      <h3>💧 Moisture Sensor</h3>

      <div className="sensor-box">
        Level: <b>{data.moisture}</b>
      </div>
    </div>
  );
}