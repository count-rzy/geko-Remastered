import React, { useState } from 'react';
import './StudentForm.css';

export default function StudentForm({ onAdd }) {
  const [name, setName] = useState('');
  const [age, setAge] = useState('');
  const [profession, setProfession] = useState('Frontend');
  const [error, setError] = useState('');

  function submit(event) {
    event.preventDefault();
    if (!name.trim() || !Number.isInteger(Number(age)) || Number(age) < 1 || Number(age) > 120) {
      setError('Enter a name and a whole-number age from 1 to 120.');
      return;
    }
    onAdd({ name: name.trim(), age: Number(age), profession });
    setName(''); setAge(''); setProfession('Frontend'); setError('');
  }

  return <form className="student-form panel" onSubmit={submit}>
    <h2>New student</h2>
    <label>Name<input required maxLength={80} value={name} onChange={(event) => setName(event.target.value)} placeholder="Student name" /></label>
    <label>Age<input type="number" min="1" max="120" step="1" required value={age} onChange={(event) => setAge(event.target.value)} /></label>
    <label>Profession<select value={profession} onChange={(event) => setProfession(event.target.value)}><option>Frontend</option><option>Backend</option><option>Design</option><option>Data Science</option></select></label>
    {error && <p role="alert">{error}</p>}
    <button className="button" type="submit">Add Student</button>
  </form>;
}
