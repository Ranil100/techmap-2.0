import { Grid3x3, Map, RotateCcw, Search } from 'lucide-react';
import './SearchFilters.css';

const CATEGORIES = ['All Types', 'Startup', 'Product Company', 'MNC'];
const INDUSTRIES = [
    'All Industries',
    'Cloud & DevOps',
    'Robotics & AI',
    'Analytics & Data',
    'FinTech',
    'Enterprise Software',
    'HealthTech',
    'EdTech',
    'Hardware & Semiconductors',
];
const AREAS = [
    'All Areas',
    'OMR',
    'Guindy',
    'T. Nagar',
    'Adyar',
    'Sholinganallur',
    'Velachery',
    'Tambaram',
    'Porur',
];

export default function SearchFilters({
    search,
    onSearchChange,
    category,
    onCategoryChange,
    industry,
    onIndustryChange,
    area,
    onAreaChange,
    view,
    onViewChange,
    onReset,
    resultCount,
}) {
    return (
        <div className="search-filters" id="search-filters">
            {/* Search */}
            <div className="search-filters__input-wrapper">
                <Search size={16} className="search-filters__input-icon" />
                <input
                    id="search-input"
                    className="search-filters__input"
                    type="text"
                    placeholder="Search startups, companies, industries…"
                    value={search}
                    onChange={(e) => onSearchChange(e.target.value)}
                />
            </div>

            {/* Category */}
            <select
                id="filter-category"
                className="search-filters__select"
                value={category}
                onChange={(e) => onCategoryChange(e.target.value)}
            >
                {CATEGORIES.map((c) => (
                    <option key={c} value={c}>{c}</option>
                ))}
            </select>

            {/* Industry */}
            <select
                id="filter-industry"
                className="search-filters__select"
                value={industry}
                onChange={(e) => onIndustryChange(e.target.value)}
            >
                {INDUSTRIES.map((i) => (
                    <option key={i} value={i}>{i}</option>
                ))}
            </select>

            {/* Area */}
            <select
                id="filter-area"
                className="search-filters__select"
                value={area}
                onChange={(e) => onAreaChange(e.target.value)}
            >
                {AREAS.map((a) => (
                    <option key={a} value={a}>{a}</option>
                ))}
            </select>

            {/* View Toggle */}
            <div className="search-filters__toggle">
                <button
                    id="toggle-map"
                    className={`search-filters__toggle-btn ${view === 'map' ? 'search-filters__toggle-btn--active' : ''}`}
                    onClick={() => onViewChange('map')}
                    title="Map view"
                >
                    <Map size={15} /> Map
                </button>
                <button
                    id="toggle-grid"
                    className={`search-filters__toggle-btn ${view === 'grid' ? 'search-filters__toggle-btn--active' : ''}`}
                    onClick={() => onViewChange('grid')}
                    title="Grid view"
                >
                    <Grid3x3 size={15} /> Grid
                </button>
            </div>

            {/* Reset */}
            <button id="reset-filters" className="search-filters__reset" onClick={onReset}>
                <RotateCcw size={14} /> Reset
            </button>

            {/* Result Count */}
            <div className="search-filters__count">
                <strong>{resultCount}</strong> {resultCount === 1 ? 'result' : 'results'}
            </div>
        </div>
    );
}
