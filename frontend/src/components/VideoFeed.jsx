export default function VideoFeed() {
  return (
    <div>
      <h3>🎥 Live Feed</h3>

      <div className="video-container">
        <div className="video-frame">
          <img src="http://localhost:5000/video" alt="live" />
        </div>
      </div>
    </div>
  );
}