import React from 'react';
import { Link } from 'react-router-dom';
export default function NotFound() { return <section className="hero"><div className="error-code">404</div><h1>Page not found</h1><p className="muted">This movie or page does not exist.</p><Link className="button" to="/">Go home</Link></section>; }
