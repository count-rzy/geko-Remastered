import React from 'react';
import { Link, NavLink, Routes, Route } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import LanguageSwitcher from './components/LanguageSwitcher.jsx';
import Home from './pages/Home.jsx';
import Courses from './pages/Courses.jsx';
import CourseDetails from './pages/CourseDetails.jsx';
import NotFound from './pages/NotFound.jsx';
export default function App() { const { t } = useTranslation(); return <div className="shell"><header className="topbar"><Link className="brand" to="/">{t('brand')}</Link><nav className="nav"><NavLink to="/" end>{t('home')}</NavLink><NavLink to="/courses">{t('courses')}</NavLink></nav><LanguageSwitcher /></header><main><Routes><Route path="/" element={<Home />} /><Route path="/courses" element={<Courses />} /><Route path="/courses/:id" element={<CourseDetails />} /><Route path="*" element={<NotFound />} /></Routes></main></div>; }
