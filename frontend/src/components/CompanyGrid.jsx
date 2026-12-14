import { SearchX } from 'lucide-react';
import CompanyCard from './CompanyCard';
import './CompanyGrid.css';

export default function CompanyGrid({ companies }) {
    if (companies.length === 0) {
        return (
            <div className="company-grid">
                <div className="company-grid__empty" id="grid-empty">
                    <SearchX size={48} className="company-grid__empty-icon" />
                    <h3>No companies found</h3>
                    <p>Try adjusting your search or filters</p>
                </div>
            </div>
        );
    }

    return (
        <div className="company-grid" id="company-grid">
            {companies.map((company) => (
                <CompanyCard key={company.id} company={company} />
            ))}
        </div>
    );
}
