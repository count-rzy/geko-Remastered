import React from 'react';
import { movies } from '../data/movies.js';
import MovieCard from '../components/MovieCard.jsx';
export default function Movies() { return <section><p className="eyebrow">THE COLLECTION</p><h1>Movies</h1><p className="muted">Fictional films and ratings created for this exercise.</p><div className="grid">{movies.map((movie) => <MovieCard key={movie.id} {...movie} />)}</div></section>; }
