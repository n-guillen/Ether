import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navigation from './components/Navigation/Navigation';

import Home from './pages/Home/Home';
import Chat from './pages/Chat/Chat';
import Tasks from './pages/Tasks/Tasks';
import Settings from './pages/Settings/Settings';


function App() {
  return (
    <Router>
      <div className="main-container">
        <Navigation/>

        <div className="main-content">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/chat" element={<Chat />} />
            <Route path="/tasks" element={<Tasks/>}/>
            <Route path="/settings" element={<Settings/>}/>
          </Routes>
        </div>
      </div>
    </Router>
  )
}

export default App