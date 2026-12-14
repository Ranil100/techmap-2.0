
import { MapContainer, TileLayer } from 'react-leaflet';
import { MapPinOff } from 'lucide-react';
import CompanyMarker from './CompanyMarker';
import 'leaflet/dist/leaflet.css';
import './CompanyMap.css';

const CHENNAI_CENTER = [13.0827, 80.2707];
const DEFAULT_ZOOM = 11;

// Approximate coordinates for Chennai areas.
// These are area-level locations, NOT verified company office coordinates.
const AREA_COORDINATES = {
    'Anna Salai': [13.0569, 80.2503],
    'Avadi': [13.1067, 80.0969],
    'Egmore': [13.0732, 80.2609],
    'Guindy': [13.0067, 80.2206],
    'Karapakkam': [12.9152, 80.2302],
    'Kelambakkam': [12.7870, 80.2206],
    'Kotturpuram': [13.0169, 80.2425],
    'Medavakkam': [12.9172, 80.1920],
    'Nungambakkam': [13.0569, 80.2425],
    'OMR': [12.9560, 80.2420],
    'Pallavaram': [12.9675, 80.1491],
    'Perungudi': [12.9600, 80.2440],
    'Porur': [13.0358, 80.1588],
    'Saidapet': [13.0213, 80.2231],
    'St. Thomas Mount': [13.0033, 80.1968],
    'Tambaram': [12.9249, 80.1000],
    'Taramani': [12.9865, 80.2480],
    'Thiruvanmiyur': [12.9830, 80.2594],
    'Thoraipakkam': [12.9416, 80.2362],
    'Valasaravakkam': [13.0410, 80.1760],
    'Velachery': [12.9750, 80.2210],
    'West Mambalam': [13.0380, 80.2200],
};

export default function CompanyMap({ companies }) {
    if (companies.length === 0) {
        return (
            <div className="company-map__empty" id="map-empty">
                <MapPinOff size={48} className="company-map__empty-icon" />
                <h3>No companies found</h3>
                <p>Try adjusting your search or filters</p>
            </div>
        );
    }

    // Group companies by their known area.
    const groupedCompanies = companies.reduce((groups, company) => {
        if (!company.area || !AREA_COORDINATES[company.area]) {
            return groups;
        }

        if (!groups[company.area]) {
            groups[company.area] = [];
        }

        groups[company.area].push(company);
        return groups;
    }, {});

    const areas = Object.keys(groupedCompanies);

    return (
        <div>
            <div className="company-map" id="company-map">
                <MapContainer
                    center={CHENNAI_CENTER}
                    zoom={DEFAULT_ZOOM}
                    scrollWheelZoom={true}
                    style={{ height: '100%', width: '100%' }}
                >
                    <TileLayer
                        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                    />

                    {areas.map((area) => (
                        <CompanyMarker
                            key={area}
                            area={area}
                            companies={groupedCompanies[area]}
                            position={AREA_COORDINATES[area]}
                        />
                    ))}
                </MapContainer>
            </div>

            <p style={{ textAlign: 'center', padding: '12px', color: '#777' }}>
                Showing {areas.length} Chennai areas.
                Map pins indicate approximate area locations, not exact company offices.
                {companies.length - Object.values(groupedCompanies).flat().length > 0 &&
                    ` ${companies.length - Object.values(groupedCompanies).flat().length} companies have no mapped area yet.`}
            </p>
        </div>
    );
}
