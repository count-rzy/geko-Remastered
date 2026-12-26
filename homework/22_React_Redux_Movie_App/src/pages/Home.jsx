import React from 'react';
import { Link } from 'react-router-dom';
export default function Home() { return <section className="hero"><p className="eyebrow">YOUR NEXT STORY</p><h1>A small collection.<br />A world of imagination.</h1><p className="muted">Explore a fictional film catalog and save the stories you want to watch.</p><Link className="button" to="/movies">Browse movies</Link></section>; }
