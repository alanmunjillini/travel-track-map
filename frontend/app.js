// Adjust this if backend runs on a different host/port
const API_BASE = "http://127.0.0.1:8000";

const map = L.map("map").setView([20, 0], 2);

L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
  maxZoom: 19,
  attribution: "&copy; OpenStreetMap contributors",
}).addTo(map);

async function fetchPlaces() {
  try {
    const res = await fetch(`${API_BASE}/places`);
    const data = await res.json();
    data.forEach(addMarkerForPlace);
  } catch (e) {
    console.error("Failed to load places", e);
  }
}

function addMarkerForPlace(place) {
  const marker = L.marker([place.lat, place.lng]).addTo(map);
  marker.bindPopup(
    `<strong>${place.city || "Unknown place"}</strong><br/>${place.note || ""}`,
  );
}

async function createPlace(lat, lng, city, note) {
  const payload = { lat, lng, city, note };
  const res = await fetch(`${API_BASE}/places`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    throw new Error(`Failed to save place: ${res.status}`);
  }
  return res.json();
}

map.on("click", async (e) => {
  const lat = e.latlng.lat;
  const lng = e.latlng.lng;

  const city = window.prompt("City name?", "");
  if (city === null) return;
  const note = window.prompt("Notes about this place?", "");
  if (note === null) return;

  try {
    const saved = await createPlace(lat, lng, city, note);
    addMarkerForPlace(saved);
  } catch (err) {
    console.error(err);
    window.alert("Failed to save place. See console for details.");
  }
});

fetchPlaces();

