import VideoFeed from "../components/VideoFeed";
import SensorPanel from "../components/SensorPanel";
import DetectionPanel from "../components/DetectionPanel";

export default function Dashboard() {
  return (
    <div className="dashboard">
      <h1>🚀 Smart Pipeline Bot Dashboard</h1>

      <div className="main-layout">

        {/* LEFT SIDE */}
        <div className="left-panel">
          <div className="card">
            <VideoFeed />
          </div>

          <div className="card">
            <SensorPanel />
          </div>
        </div>

        {/* RIGHT SIDE */}
        <div className="right-panel">
          <div className="card">
            <DetectionPanel />
          </div>
        </div>

      </div>
    </div>
  );
}