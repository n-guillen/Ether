import { Link } from 'react-router-dom';

function Navigation() {
    return (
        <div className="navigation">
            <div className="logo">
                
            </div>

            <div className="links">
                <Link to="/">Home</Link>
                <Link to="/tasks">Tasks</Link>
            </div>
            
            <div className="profile">
                <Link to="/settings">Settings</Link>
            </div>
        </div>
    );
}

export default Navigation;
