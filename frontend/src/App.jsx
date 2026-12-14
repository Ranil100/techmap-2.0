
import { useState, useMemo, useEffect } from 'react';
import Navbar from './components/Navbar';
import SearchFilters from './components/SearchFilters';
import CompanyMap from './components/CompanyMap';
import CompanyGrid from './components/CompanyGrid';
import { MapPin } from 'lucide-react';
import './App.css';

const API_URL = 'https://techmap-2-0.onrender.com/companies/';

const DEFAULT_FILTERS = {
  search: '',
  category: 'All Types',
  industry: 'All Industries',
  area: 'All Areas',
};

function App() {
  const [companies, setCompanies] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const [search, setSearch] = useState(DEFAULT_FILTERS.search);
  const [category, setCategory] = useState(DEFAULT_FILTERS.category);
  const [industry, setIndustry] = useState(DEFAULT_FILTERS.industry);
  const [area, setArea] = useState(DEFAULT_FILTERS.area);
  const [view, setView] = useState('map');

  // Fetch company data from FastAPI
  useEffect(() => {
    const fetchCompanies = async () => {
      try {
        setLoading(true);
        setError('');

        const response = await fetch(API_URL);

        if (!response.ok) {
          throw new Error(`API Error: ${response.status}`);
        }

        const data = await response.json();

        if (!Array.isArray(data)) {
          throw new Error('Unexpected API response format.');
        }

        setCompanies(data);
      } catch (err) {
        console.error('Failed to fetch companies:', err);
        setError(err.message || 'Unable to load companies.');
      } finally {
        setLoading(false);
      }
    };

    fetchCompanies();
  }, []);

  // Search and filter companies
  const filteredCompanies = useMemo(() => {
    return companies.filter((c) => {
      const query = search.toLowerCase().trim();

      if (query) {
        const matchesSearch =
          (c.name || '').toLowerCase().includes(query) ||
          (c.industry || '').toLowerCase().includes(query) ||
          (c.description || '').toLowerCase().includes(query);

        if (!matchesSearch) return false;
      }

      if (category !== 'All Types' && c.category !== category) {
        return false;
      }

      if (industry !== 'All Industries' && c.industry !== industry) {
        return false;
      }

      if (area !== 'All Areas' && c.area !== area) {
        return false;
      }

      return true;
    });
  }, [companies, search, category, industry, area]);

  const handleReset = () => {
    setSearch(DEFAULT_FILTERS.search);
    setCategory(DEFAULT_FILTERS.category);
    setIndustry(DEFAULT_FILTERS.industry);
    setArea(DEFAULT_FILTERS.area);
  };

  return (
    <div className="app" id="app">
      <Navbar />

      <section className="hero" id="explore">
        <div className="hero__badge">
          <MapPin size={13} /> Chennai, India
        </div>

        <h1 className="hero__title">
          Discover Chennai&rsquo;s{' '}
          <span className="hero__title-accent">Tech Ecosystem</span>
        </h1>

        <p className="hero__subtitle">
          Explore startups, product companies and lesser-known MNCs across
          Chennai — then visit their official careers pages.
        </p>
      </section>

      <SearchFilters
        search={search}
        onSearchChange={setSearch}
        category={category}
        onCategoryChange={setCategory}
        industry={industry}
        onIndustryChange={setIndustry}
        area={area}
        onAreaChange={setArea}
        view={view}
        onViewChange={setView}
        onReset={handleReset}
        resultCount={filteredCompanies.length}
      />

      <main className="main-content">
        {loading ? (
          <p>Loading companies from Chennai TechMap API...</p>
        ) : error ? (
          <p className="error-message">
            Unable to load companies: {error}
          </p>
        ) : filteredCompanies.length === 0 ? (
          <p>No companies found.</p>
        ) : view === 'map' ? (
          <CompanyMap companies={filteredCompanies} />
        ) : (
          <CompanyGrid companies={filteredCompanies} />
        )}
      </main>

      <section className="about" id="about">
        <div className="about__inner">
          <h2 className="about__title">About Chennai TechMap</h2>
          <p className="about__text">
            Chennai TechMap is a visual discovery platform helping you explore
            the technology ecosystem of Chennai, India. Discover startups
            and MNCs and visit their official websites and careers pages.
          </p>
          <p className="about__disclaimer">
            Company details should be verified through official company
            websites. This platform does not guarantee current job vacancies.
          </p>
        </div>
      </section>

      <footer className="footer">
        Chennai TechMap &copy; {new Date().getFullYear()} — A company
        discovery tool, not a job portal.
      </footer>
    </div>
  );
}

export default App;


