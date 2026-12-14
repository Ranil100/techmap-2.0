import { ExternalLink, Briefcase, MapPin } from 'lucide-react';
import { getCompanyColor, getInitials } from '../utils/helpers';
import './CompanyCard.css';

export default function CompanyCard({ company }) {
    const initials = getInitials(company.name);
    const color = getCompanyColor(company.id);
    const hasWebsite = !!company.website_url;
    const hasCareers = !!company.careers_url;

    return (
        <div className="company-card" id={`card-${company.id}`}>
            <div className="company-card__header">
                <div className="company-card__logo" style={{ background: color }}>
                    {initials}
                </div>
                <div className="company-card__info">
                    <div className="company-card__name">{company.name}</div>
                    <div className="company-card__area">
                        <MapPin size={12} /> {company.area}
                    </div>
                </div>
            </div>

            <div className="company-card__tags">
                <span className="company-card__tag company-card__tag--category">
                    {company.category}
                </span>
                <span className="company-card__tag company-card__tag--industry">
                    {company.industry}
                </span>
            </div>

            <p className="company-card__desc">{company.description}</p>

            <div className="company-card__actions">
                {hasWebsite ? (
                    <a
                        href={company.website_url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="company-card__btn company-card__btn--website"
                    >
                        <ExternalLink size={13} /> Website
                    </a>
                ) : (
                    <span className="company-card__btn company-card__btn--website company-card__btn--disabled">
                        <ExternalLink size={13} /> Website
                    </span>
                )}

                {hasCareers ? (
                    <a
                        href={company.careers_url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="company-card__btn company-card__btn--careers"
                    >
                        <Briefcase size={13} /> Careers
                    </a>
                ) : (
                    <span className="company-card__btn company-card__btn--careers company-card__btn--disabled">
                        <Briefcase size={13} /> Careers
                    </span>
                )}
            </div>
        </div>
    );
}
