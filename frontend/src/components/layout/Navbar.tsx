import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Brain, LayoutDashboard, Compass, Activity, Briefcase, FolderGit2, Smile, LineChart, Sun, Moon } from 'lucide-react';
import { motion } from 'framer-motion';

interface NavbarProps {
    isDark: boolean;
    toggleTheme: () => void;
}

const Navbar: React.FC<NavbarProps> = ({ isDark, toggleTheme }) => {
    const location = useLocation();

    const links = [
        { to: '/', label: 'Home', icon: LayoutDashboard },
        { to: '/discovery', label: 'Self-Discovery', icon: Compass },
        { to: '/map', label: 'Cognitive Map', icon: Brain },
        { to: '/bias', label: 'Bias Filter', icon: Activity },
        { to: '/careers', label: 'Careers', icon: Briefcase },
        { to: '/portfolio', label: 'Portfolio', icon: FolderGit2 },
        { to: '/emotion', label: 'Emotion Mode', icon: Smile },
        { to: '/insights', label: 'Insights', icon: LineChart },
    ];

    return (
        <header className="sticky top-0 z-50 backdrop-blur-md bg-white/70 dark:bg-slate-900/70 border-b border-slate-200 dark:border-slate-800 transition-colors duration-300">
            <div className="container mx-auto px-4">
                <div className="flex items-center justify-between h-16">
                    <Link to="/" className="flex items-center space-x-2 font-bold text-xl text-indigo-600 dark:text-indigo-400">
                        <Brain className="w-8 h-8" />
                        <span>NeuraPath</span>
                    </Link>

                    <nav className="hidden md:flex space-x-1 items-center">
                        {links.map((link) => {
                            const isActive = location.pathname === link.to;
                            const Icon = link.icon;
                            return (
                                <Link
                                    key={link.to}
                                    to={link.to}
                                    className={`relative px-3 py-2 rounded-md text-sm font-medium transition-colors ${isActive
                                        ? 'text-indigo-600 dark:text-indigo-400'
                                        : 'text-slate-600 dark:text-slate-300 hover:text-indigo-500 dark:hover:text-indigo-300 hover:bg-slate-50 dark:hover:bg-slate-800'
                                        }`}
                                >
                                    <div className="flex items-center space-x-1">
                                        <Icon className="w-4 h-4" />
                                        <span>{link.label}</span>
                                    </div>
                                    {isActive && (
                                        <motion.div
                                            layoutId="navbar-indicator"
                                            className="absolute bottom-0 left-0 right-0 h-0.5 bg-indigo-600 dark:bg-indigo-400"
                                            initial={false}
                                            transition={{ type: "spring", stiffness: 500, damping: 30 }}
                                        />
                                    )}
                                </Link>
                            );
                        })}

                        <div className="ml-4 pl-4 border-l border-slate-200 dark:border-slate-700">
                            <button
                                onClick={toggleTheme}
                                className="p-2 rounded-full text-slate-500 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
                                aria-label="Toggle Dark Mode"
                            >
                                {isDark ? <Sun className="w-5 h-5" /> : <Moon className="w-5 h-5" />}
                            </button>
                        </div>
                    </nav>

                    {/* Mobile menu button (placeholder) */}
                    <div className="md:hidden flex items-center space-x-4">
                        <button
                            onClick={toggleTheme}
                            className="p-2 rounded-full text-slate-500 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
                        >
                            {isDark ? <Sun className="w-5 h-5" /> : <Moon className="w-5 h-5" />}
                        </button>
                        <button className="text-slate-500 dark:text-slate-400 hover:text-indigo-600 dark:hover:text-indigo-400">
                            <span className="sr-only">Open menu</span>
                            <svg className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
                            </svg>
                        </button>
                    </div>
                </div>
            </div>
        </header>
    );
};

export default Navbar;
