import { Routes, Route } from 'react-router-dom';
import Layout from './components/layout/Layout';
import Home from './pages/Home';
import SelfDiscovery from './pages/SelfDiscovery';
import CognitiveMap from './pages/CognitiveMap';
import BiasFilter from './pages/BiasFilter';
import Careers from './pages/Careers';
import { Portfolio, EmotionMode, Insights } from './pages/OtherPages';

function App() {
  return (
    <Routes>
      <Route path="/" element={<Layout />}>
        <Route index element={<Home />} />
        <Route path="discovery" element={<SelfDiscovery />} />
        <Route path="map" element={<CognitiveMap />} />
        <Route path="bias" element={<BiasFilter />} />
        <Route path="careers" element={<Careers />} />
        <Route path="portfolio" element={<Portfolio />} />
        <Route path="emotion" element={<EmotionMode />} />
        <Route path="insights" element={<Insights />} />
      </Route>
    </Routes>
  );
}

export default App;
