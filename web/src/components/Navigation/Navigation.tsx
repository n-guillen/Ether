import { Link } from 'react-router-dom';
import { Settings, MessageSquareText, Boxes, Box } from 'lucide-react';
import './Navigation.css'

function Navigation() {
    return (
        <div className="navigation">
            <div className="logo">
                <Link to="/"></Link>
            </div>

            <div className="links">
                <Link to="/tasks">
                    <Box size={20} strokeWidth={1} />
                </Link>
                <Link to="/chat">
                    <MessageSquareText size={20} strokeWidth={1} />
                </Link>
            </div>
            
            <div className="profile">
                <Link to="/settings">
                    <Settings size={20} strokeWidth={1} />
                </Link>
            </div>
        </div>
    );
}

export default Navigation;
