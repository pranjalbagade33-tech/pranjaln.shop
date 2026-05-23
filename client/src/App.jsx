import { AnimatePresence, motion } from 'framer-motion';
import { useLocation } from 'react-router-dom';
import AppRoutes from './routes/AppRoutes';
import './styles/globals.css';

function App() {
  const location = useLocation();

  return (
    <div className="min-h-screen bg-hero-gradient text-slate-100">
      <AnimatePresence mode="wait">
        <motion.div
          key={location.pathname}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -20 }}
          transition={{ duration: 0.45, ease: 'easeOut' }}
          className="relative overflow-hidden"
        >
          <AppRoutes />
        </motion.div>
      </AnimatePresence>
    </div>
  );
}

export default App;
