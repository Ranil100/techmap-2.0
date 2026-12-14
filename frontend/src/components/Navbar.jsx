import { Compass, Info, MapPin } from 'lucide-react';
import './Navbar.css';

export default function Navbar() {
    return (
        <nav className="navbar" id="navbar">
            <div className="navbar__brand">
                <div className="navbar__logo-icon">
                    <MapPin size={20} />
                </div>
                <span>Chennai TechMap</span>
            </div>
            <div className="navbar__links">
                <a href="#explore" className="navbar__link navbar__link--active" id="nav-explore">
                    <Compass size={16} />
                    Explore
                </a>
                <a href="#about" className="navbar__link" id="nav-about">
                    <Info size={16} />
                    About
                </a>
            </div>
        </nav>
    );
}
