const BASE_URL = "http://localhost:5000";

export const getSensors = async () => {
  const res = await fetch(`${BASE_URL}/sensor`);
  return res.json();
};

export const getDetections = async () => {
  const res = await fetch(`${BASE_URL}/detections`);
  return res.json();
};

export const getStatus = async () => {
  const res = await fetch(`${BASE_URL}/status`);
  return res.json();
};
