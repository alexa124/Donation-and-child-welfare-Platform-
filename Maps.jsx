// Maps: Leaflet + OpenStreetMap (no API key needed)
import { useEffect, useRef, useState } from 'react';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

// City centres only: the NGOs are sample data, not real addresses
const PLACES = {
  'ABC Foundation': [23.2599, 77.4126],
  'FoodCare India': [22.7196, 75.8577],
  'Bright Future NGO': [26.2183, 78.1828],
  'Care & Share': [23.1815, 79.9864],
};
const TRIP_SECONDS = 60;

const pin = (emoji) => L.divIcon({ className: 'pin', html: emoji, iconSize: [34, 34], iconAnchor: [17, 17] });

// Creates one map inside a div and removes it when the page changes
function useMap(setup) {
  const box = useRef(null);
  useEffect(() => {
    const map = L.map(box.current);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    }).addTo(map);
    const cleanup = setup(map);
    return () => { cleanup?.(); map.remove(); };
  }, []);
  return box;
}

export function NgoMap({ ngos, onProfile }) {
  const [selected, setSelected] = useState(null);
  const mapRef = useRef(null);
  const showAll = () => mapRef.current.fitBounds(Object.values(PLACES), { padding: [30, 30] });
  const zoomTo = (name) => {
    mapRef.current.setView(PLACES[name], 12);
    setSelected(ngos.find((g) => g[0] === name));
  };
  const box = useMap((map) => {
    mapRef.current = map;
    ngos.forEach((g) => {
      L.marker(PLACES[g[0]], { icon: pin('📍'), title: g[0] }).addTo(map).on('click', () => setSelected(g));
    });
    showAll();
  });
  return (
    <div className="card">
      <div className="row" style={{ margin: '0 0 12px' }}>
        <button className="btn" onClick={() => zoomTo('FoodCare India')}>Indore</button>
        <button className="btn" onClick={() => zoomTo('ABC Foundation')}>Bhopal</button>
        <button className="btn alt" onClick={() => { showAll(); setSelected(null); }}>All</button>
      </div>
      <div className="map" ref={box} />
      {selected ? (
        <>
          <p><b>{selected[0]}</b><br /><span className="muted">{selected[1]} · ★ {selected[2]}</span></p>
          <div className="row">
            <button className="btn" onClick={() => onProfile(selected[0])}>View Profile</button>
            <a className="btn alt" target="_blank" rel="noreferrer"
              href={`https://www.google.com/maps/dir/?api=1&destination=${PLACES[selected[0]].join(',')}`}>Directions</a>
          </div>
        </>
      ) : <p className="muted small">Select a marker to explore an NGO. Locations are approximate and use sample city-level data.</p>}
    </div>
  );
}

// DEMO ONLY: the rider moves on its own in a straight line. No real GPS.
export function RiderMap({ ngo }) {
  const [progress, setProgress] = useState(0);
  const [run, setRun] = useState(0);
  const rider = useRef(null);
  const from = PLACES[ngo] || PLACES['FoodCare India'];
  const to = [from[0] + 0.025, from[1] + 0.03];

  const box = useMap((map) => {
    L.marker(from, { icon: pin('🏫'), title: ngo }).addTo(map);
    L.marker(to, { icon: pin('🏠'), title: 'Pickup point' }).addTo(map);
    L.polyline([from, to], { color: '#7c3aed', dashArray: '6 8' }).addTo(map);
    rider.current = L.marker(from, { icon: pin('🛵'), title: 'Rider', zIndexOffset: 1000 }).addTo(map);
    map.fitBounds([from, to], { padding: [40, 40] });
  });

  useEffect(() => {
    const start = Date.now();
    const timer = setInterval(() => {
      const p = Math.min((Date.now() - start) / (TRIP_SECONDS * 1000), 1);
      setProgress(p);
      rider.current?.setLatLng([from[0] + (to[0] - from[0]) * p, from[1] + (to[1] - from[1]) * p]);
      if (p === 1) clearInterval(timer);
    }, 500);
    return () => clearInterval(timer);
  }, [run]);

  const left = Math.ceil((1 - progress) * TRIP_SECONDS);
  const status = progress === 1 ? 'Rider has arrived ✅' : progress > 0.1 ? 'Rider is on the way' : 'Rider assigned';
  return (
    <div className="card">
      <div className="map" ref={box} />
      <h3>{status}</h3>
      <div className="bar"><i style={{ width: `${progress * 100}%`, background: '#9b7bff' }} /></div>
      <p className="muted small">{progress < 1 ? `Demo time: ${left} sec` : 'Demo trip completed'}</p>
      <p className="muted small">Demo simulation: this is not a real rider or live location.</p>
      {progress === 1 && <div className="row"><button className="btn alt" onClick={() => { setProgress(0); setRun(run + 1); }}>Restart simulation</button></div>}
    </div>
  );
}
