import { ExternalLink, Briefcase } from 'lucide-react';
import { getCompanyColor, getInitials } from '../utils/helpers';
import './CompanyPopup.css';

export default function CompanyPopup({ company }) {
    const initials = getInitials(company.name);
    const color = getCompanyColor(company.id);
    const hasWebsite = !!company.website_url;
    const hasCareers = !!company.careers_url;

    return (
        <div className="company-popup" id={`popup-${company.id}`}>
            <div className="company-popup__header">
                <div className="company-popup__logo" style={{ background: color }}>
                    {initials}
                </div>
                <div className="company-popup__name">{company.name}</div>
            </div>

            <div className="company-popup__tags">
                <span className="company-popup__tag company-popup__tag--category">
                    {company.category}
                </span>
                <span className="company-popup__tag company-popup__tag--industry">
                    {company.industry}
                </span>
                <span className="company-popup__tag company-popup__tag--area">
                    {company.area}
                </span>
            </div>

            <p className="company-popup__desc">{company.description}</p>

            <div className="company-popup__actions">
                {hasWebsite ? (
                    <a
                        href={company.website_url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="company-popup__btn company-popup__btn--website"
                        id={`website-btn-${company.id}`}
                    >
                        <ExternalLink size={13} /> Website
                    </a>
                ) : (
                    <span className="company-popup__btn company-popup__btn--website company-popup__btn--disabled">
                        <ExternalLink size={13} /> Website
                    </span>
                )}

                {hasCareers ? (
                    <a
                        href={company.careers_url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="company-popup__btn company-popup__btn--careers"
                        id={`careers-btn-${company.id}`}
                    >
                        <Briefcase size={13} /> Careers
                    </a>
                ) : (
                    <span className="company-popup__btn company-popup__btn--careers company-popup__btn--disabled">
                        <Briefcase size={13} /> Careers
                    </span>
                )}
            </div>
        </div>
    );
}
