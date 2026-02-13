import React from 'react';
import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { Compass, Brain, Activity, Briefcase, ChevronRight, Play } from 'lucide-react';

const Home: React.FC = () => {
    // Mock progress data (will be fetched from backend later)
    const progress = {
        discovery: 30,
        map: 15,
        career: 0,
    };

    const modules = [
        {
            title: "Self-Discovery Module",
            description: "Uncover your cognitive strengths, personality, and emotional intelligence.",
            icon: Compass,
            link: "/discovery",
            color: "bg-blue-500",
            textColor: "text-blue-500",
            bgLight: "bg-blue-50"
        },
        {
            title: "Cognitive Map",
            description: "Explore your 3D neural network of traits and skills.",
            icon: Brain,
            link: "/map",
            color: "bg-purple-500",
            textColor: "text-purple-500",
            bgLight: "bg-purple-50"
        },
        {
            title: "Bias Filter Engine",
            description: "Identify and remove external pressures to find your authentic self.",
            icon: Activity,
            link: "/bias",
            color: "bg-pink-500",
            textColor: "text-pink-500",
            bgLight: "bg-pink-50"
        },
        {
            title: "Career Alignment",
            description: "Get AI-driven career recommendations matched to your true profile.",
            icon: Briefcase,
            link: "/careers",
            color: "bg-indigo-500",
            textColor: "text-indigo-500",
            bgLight: "bg-indigo-50"
        },
    ];

    return (
        <div className="space-y-12">
            {/* Hero Section */}
            <section className="text-center space-y-6 pt-10">
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.6 }}
                >
                    <h1 className="text-5xl md:text-7xl font-extrabold tracking-tight text-slate-900 dark:text-white mb-4">
                        Discover Your <br />
                        <span className="bg-clip-text text-transparent bg-gradient-to-r from-indigo-600 to-purple-600 dark:from-indigo-400 dark:to-purple-400">
                            Authentic Path
                        </span>
                    </h1>
                    <p className="text-xl text-slate-600 dark:text-slate-300 max-w-2xl mx-auto">
                        NeuraPath combines neuroscience and AI to help you find a career matches who you truly are, not who you're told to be.
                    </p>
                </motion.div>

                <motion.div
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: 0.2, duration: 0.4 }}
                    className="flex flex-col sm:flex-row justify-center gap-4"
                >
                    <Link
                        to="/discovery"
                        className="group inline-flex items-center justify-center px-8 py-4 text-lg font-semibold text-white bg-indigo-600 rounded-full hover:bg-indigo-700 transition-all shadow-lg hover:shadow-xl dark:shadow-indigo-900/20"
                    >
                        Start Your Journey
                        <Play className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" fill="currentColor" />
                    </Link>
                    <Link
                        to="/map"
                        className="inline-flex items-center justify-center px-8 py-4 text-lg font-semibold text-slate-700 dark:text-slate-200 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-full hover:bg-slate-50 dark:hover:bg-slate-700 transition-all shadow-sm hover:shadow-md"
                    >
                        Explore Map
                    </Link>
                </motion.div>
            </section>

            {/* Progress Overview */}
            <section className="max-w-4xl mx-auto">
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    whileInView={{ opacity: 1, y: 0 }}
                    viewport={{ once: true }}
                    className="bg-white dark:bg-slate-800 rounded-2xl shadow-sm dark:shadow-slate-900/10 border border-slate-100 dark:border-slate-700 p-8"
                >
                    <h2 className="text-2xl font-bold text-slate-800 dark:text-white mb-6">Your Progress</h2>
                    <div className="space-y-6">
                        <div>
                            <div className="flex justify-between mb-2">
                                <span className="font-medium text-slate-600 dark:text-slate-300">Cognitive Profile</span>
                                <span className="font-bold text-indigo-600 dark:text-indigo-400">{progress.discovery}%</span>
                            </div>
                            <div className="h-3 bg-slate-100 dark:bg-slate-700 rounded-full overflow-hidden">
                                <motion.div
                                    initial={{ width: 0 }}
                                    whileInView={{ width: `${progress.discovery}%` }}
                                    transition={{ duration: 1, delay: 0.2 }}
                                    className="h-full bg-indigo-500 rounded-full"
                                />
                            </div>
                        </div>
                        <div>
                            <div className="flex justify-between mb-2">
                                <span className="font-medium text-slate-600 dark:text-slate-300">Authentication Bias Check</span>
                                <span className="font-bold text-purple-600 dark:text-purple-400">{progress.map}%</span>
                            </div>
                            <div className="h-3 bg-slate-100 dark:bg-slate-700 rounded-full overflow-hidden">
                                <motion.div
                                    initial={{ width: 0 }}
                                    whileInView={{ width: `${progress.map}%` }}
                                    transition={{ duration: 1, delay: 0.4 }}
                                    className="h-full bg-purple-500 rounded-full"
                                />
                            </div>
                        </div>
                    </div>
                </motion.div>
            </section>

            {/* Modules Grid */}
            <section className="max-w-6xl mx-auto pb-20">
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    {modules.map((module, index) => {
                        const Icon = module.icon;
                        return (
                            <Link to={module.link} key={index}>
                                <motion.div
                                    whileHover={{ y: -5 }}
                                    className="h-full bg-white dark:bg-slate-800 p-8 rounded-2xl shadow-sm dark:shadow-slate-900/10 hover:shadow-lg border border-slate-100 dark:border-slate-700 transition-all group"
                                >
                                    <div className={`w-14 h-14 rounded-xl ${module.bgLight} dark:bg-opacity-10 ${module.textColor} flex items-center justify-center mb-6 group-hover:scale-110 transition-transform`}>
                                        <Icon className="w-8 h-8" />
                                    </div>
                                    <h3 className="text-2xl font-bold text-slate-800 dark:text-white mb-3 group-hover:text-indigo-600 dark:group-hover:text-indigo-400 transition-colors">
                                        {module.title}
                                    </h3>
                                    <p className="text-slate-600 dark:text-slate-300 mb-6 leading-relaxed">
                                        {module.description}
                                    </p>
                                    <div className={`inline-flex items-center font-semibold ${module.textColor}`}>
                                        Explore Module <ChevronRight className="w-4 h-4 ml-1" />
                                    </div>
                                </motion.div>
                            </Link>
                        );
                    })}
                </div>
            </section>
        </div>
    );
};

export default Home;
