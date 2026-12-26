import React from 'react';
import './StudentCard.css';

export default function StudentCard({ name, age, profession, color, onDelete, onColorChange }) {
  return <article className="student-card" style={{ backgroundColor: color }}>
    <div className="avatar" aria-hidden="true">{name.charAt(0).toLocaleUpperCase()}</div>
    <h3>{name}</h3><p>{profession}</p><p className="muted">Age: {age}</p>
    <div className="card-tools"><label>Card color<input type="color" aria-label={`Card color for ${name}`} value={color} onChange={(event) => onColorChange(event.target.value)} /></label><button className="delete" onClick={onDelete} aria-label={`Delete ${name}`}>Delete</button></div>
  </article>;
}
