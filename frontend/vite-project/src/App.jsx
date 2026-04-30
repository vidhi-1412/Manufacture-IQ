import { Route, Routes, Navigate } from "react-router-dom";
import AppNavbar from "./components/AppNavbar.jsx";
import UserDashboard from "./pages/UserDashboard.jsx";
import OrdersPage from "./pages/OrdersPage.jsx";
import InventoryPage from "./pages/InventoryPage.jsx";
import AdminDashboard from "./pages/AdminDashboard.jsx";

// ── URL where Streamlit runs (change port if needed) ──
const STREAMLIT_URL = "http://localhost:8501";

export default function App() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-50 to-white">
      <div className="max-w-6xl mx-auto p-4 md:p-6 fade-in">

        {/* ── HEADER ── */}
        <header className="flex flex-col md:flex-row md:items-center md:justify-between gap-3">
          <div>
            <h1 className="text-3xl font-extrabold tracking-tight">
              Manufacturing Dashboard
            </h1>
            <p className="text-slate-500 text-sm mt-0.5">
              Flask API · React UI · Orders &amp; Inventory
            </p>
          </div>

          {/* ── AI Assistant Button ── */}
          <a
            href={STREAMLIT_URL}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-2 px-5 py-2.5 rounded-2xl
                       bg-gradient-to-r from-emerald-600 to-green-500
                       text-white font-semibold text-sm shadow-md
                       hover:shadow-lg hover:-translate-y-0.5 transition-all duration-200
                       border border-green-400/30"
          >
            {/* robot icon (inline svg, no extra dep) */}
            <svg
              xmlns="http://www.w3.org/2000/svg"
              width="18" height="18"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
            >
              <rect x="3" y="11" width="18" height="10" rx="2"/>
              <circle cx="12" cy="5" r="2"/>
              <line x1="12" y1="7" x2="12" y2="11"/>
              <line x1="8"  y1="16" x2="8"  y2="16"/>
              <line x1="16" y1="16" x2="16" y2="16"/>
            </svg>
            Open AI Assistant
            <span className="text-[10px] bg-white/20 px-1.5 py-0.5 rounded-full">
              NEW
            </span>
          </a>
        </header>

        <AppNavbar />

        <main className="mt-5">
          <Routes>
            <Route path="/"          element={<UserDashboard />} />
            <Route path="/orders"    element={<OrdersPage />} />
            <Route path="/inventory" element={<InventoryPage />} />
            <Route path="/admin"     element={<AdminDashboard />} />
            <Route path="*"          element={<Navigate to="/" replace />} />
          </Routes>
        </main>

      </div>
    </div>
  );
}
