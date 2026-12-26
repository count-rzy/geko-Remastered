import React from 'react';
import { Link, useParams } from 'react-router-dom';
import { movies } from '../data/movies.js';
import FavoriteButton from '../components/FavoriteButton.jsx';
import NotFound from './NotFound.jsx';
export default function MovieDetails() { const { id } = useParams(); const movie = movies.find((entry) => entry.id === id); if (!movie) return <NotFound />; return <article><Link to="/movies">← Back to movies</Link><div className="movie-details"><img src={movie.image} alt={`${movie.title} poster`} width="420" height="600" /><div><p className="eyebrow">FICTIONAL FILM</p><h1>{movie.title}</h1><div className="actions"><span className="badge">Year: {movie.year}</span><span className="badge">Rating: {movie.rating} / 10</span></div><p>{movie.description}</p><FavoriteButton id={movie.id} title={movie.title} /></div></div></article>; }
