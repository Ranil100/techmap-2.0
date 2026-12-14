
import { useMemo } from 'react';
import L from 'leaflet';
import { Marker, Popup } from 'react-leaflet';
import CompanyPopup from './CompanyPopup';

function createMarkerIcon(count) {
    return L.divIcon({
        className: 'custom-marker',
        html: `
            <div style="
                width: 44px;
                height: 44px;
                border-radius: 50%;
                background: #4f46e5;
                border: 3px solid white;
                box-shadow: 0 2px 10px rgba(0,0,0,0.25);
                display: flex;
                align-items: center;
                justify-content: center;
                font-family: Inter, sans-serif;
                font-weight: 700;
                font-size: 15px;
                color: white;
                cursor: pointer;
            ">${count}</div>
        `,
        iconSize: [44, 44],
        iconAnchor: [22, 22],
        popupAnchor: [0, -22],
    });
}

export default function CompanyMarker({ area, companies, position }) {
    const icon = useMemo(
        () => createMarkerIcon(companies.length),
        [companies.length]
    );

    return (
        <Marker position={position} icon={icon}>
            <Popup maxWidth={360} minWidth={280}>
                <div style={{ maxHeight: '400px', overflowY: 'auto' }}>
                    <h3 style={{ margin: '5px 0 12px' }}>
                        {area} — {companies.length} companies
                    </h3>

                    {companies.map((company) => (
                        <div
                            key={company.id}
                            style={{
                                borderTop: '1px solid #ddd',
                                paddingTop: '10px',
                                marginTop: '10px',
                            }}
                        >
                            <CompanyPopup company={company} />
                        </div>
                    ))}
                </div>
            </Popup>
        </Marker>
    );
}
