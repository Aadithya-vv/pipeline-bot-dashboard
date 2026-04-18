import { useEffect, useState } from "react";
import { getDetections, getStatus } from "../services/api";

export default function DetectionPanel() {
  const [images, setImages] = useState([]);
  const [status, setStatus] = useState("normal");

  useEffect(() => {
    const interval = setInterval(async () => {
      const res = await getDetections();
      const stat = await getStatus();

      setImages(res);
      setStatus(stat.status);
    }, 2000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div>
      <h3>🚨 System Status</h3>

      <p className={`status ${status}`}>
        {status === "alert"
          ? "🚨 LEAK DETECTED"
          : "✅ NORMAL"}
      </p>

      <h4>Snapshots</h4>

      {images.map((img, i) => (
        <img
          key={i}
          src={`http://localhost:5000/static/detections/${img}`}
          className="detect-img"
          alt="detection"
        />
      ))}
    </div>
  );
}