import React from 'react';
import { Link, NavLink } from 'react-router-dom';
import { useSelector } from 'react-redux';
export default function Navbar() { const count = useSelector((state) => state.favorites.ids.length); return <header className="topbar"><Link className="brand" to="/">FRAME / FILMS</Link><nav className="nav"><NavLink to="/" end>Home</NavLink><NavLink to="/movies">Movies</NavLink><NavLink to="/favorites">Favorites ({count})</NavLink></nav></header>; }
