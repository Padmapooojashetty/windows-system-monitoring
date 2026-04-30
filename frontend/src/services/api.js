const API = import.meta.env.VITE_API_URL || "http://localhost:8000";

// ✅ Generic fetch handler (better error handling)
const fetchData = async (endpoint) => {
  try {
    const res = await fetch(`${API}${endpoint}`);

    if (!res.ok) {
      throw new Error(`API Error: ${res.status}`);
    }

    return await res.json();
  } catch (err) {
    console.error(`Error fetching ${endpoint}:`, err);
    return null; // prevent UI crash
  }
};

// ✅ Fetch system stats
export const fetchStats = async () => {
  return await fetchData("/stats");
};

// ✅ Fetch services
export const fetchServices = async () => {
  return await fetchData("/services");
};