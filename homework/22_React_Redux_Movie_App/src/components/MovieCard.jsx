import React from 'react';
import { Link } from 'react-router-dom';
import FavoriteButton from './FavoriteButton.jsx';
export default function MovieCard({ id, title, image, year }) { return <article className="movie-card"><img src={image} alt={`${title} poster`} width="420" height="600" /><h2>{title}</h2><p className="muted">{year}</p><div className="actions"><Link className="button" to={`/movies/${id}`}>Details</Link><FavoriteButton id={id} title={title} /></div></article>; }
