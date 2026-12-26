import React from 'react';
import { Link } from 'react-router-dom';
import { useSelector } from 'react-redux';
import { movies } from '../data/movies.js';
import MovieCard from '../components/MovieCard.jsx';
export default function Favorites() { const ids = useSelector((state) => state.favorites.ids); const favorites = movies.filter((movie) => ids.includes(movie.id)); return <section><h1>Favorites</h1>{favorites.length ? <div className="grid">{favorites.map((movie) => <MovieCard key={movie.id} {...movie} />)}</div> : <div className="empty"><p>No favorite movies</p><Link className="button" to="/movies">Browse movies</Link></div>}</section>; }
