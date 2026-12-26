import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar.jsx';
import Home from './pages/Home.jsx';
import Movies from './pages/Movies.jsx';
import MovieDetails from './pages/MovieDetails.jsx';
import Favorites from './pages/Favorites.jsx';
import NotFound from './pages/NotFound.jsx';
export default function App() { return <div className="shell"><Navbar /><main><Routes><Route path="/" element={<Home />} /><Route path="/movies" element={<Movies />} /><Route path="/movies/:id" element={<MovieDetails />} /><Route path="/favorites" element={<Favorites />} /><Route path="*" element={<NotFound />} /></Routes></main></div>; }
