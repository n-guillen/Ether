import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navigation from './components/Navigation';

import Home from './pages/Home';
import Tasks from './pages/Tasks';
import Settings from './pages/Settings';


function App() {
  return (
    <Router>
      <div className="main-container">
        <Navigation/>

        <div className="content">
          <Routes>
            <Route path="/" element={<Home/>}/>
            <Route path="/tasks" element={<Tasks/>}/>
            <Route path="/settings" element={<Settings/>}/>
          </Routes>
        </div>
      </div>
    </Router>
  )
}

export default App