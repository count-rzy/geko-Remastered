import React, { useState, useRef } from 'react';
import StudentForm from './components/StudentForm/StudentForm.jsx';
import StudentList from './components/StudentList/StudentList.jsx';

const colors = ['#ffd8d8', '#d8e9ff', '#dcefcf', '#ffe3bd', '#e9dcff'];

export default function App() {
  const [students, setStudents] = useState([]);
  const [search, setSearch] = useState('');
  const nextId = useRef(1);

  function addStudent(student) {
    const entry = { ...student, id: nextId.current++, color: colors[Math.floor(Math.random() * colors.length)] };
    setStudents((previous) => [...previous, entry]);
  }
  function deleteStudent(id) {
    setStudents((previous) => previous.filter((student) => student.id !== id));
  }
  function changeColor(id, color) {
    setStudents((previous) => previous.map((student) => student.id === id ? { ...student, color } : student));
  }

  const visible = students.filter((student) => student.name.toLocaleLowerCase().includes(search.trim().toLocaleLowerCase()));
  return <main className="shell">
    <p className="eyebrow">CLASSROOM / STUDENT MANAGER</p>
    <h1>A place for every student.</h1>
    <p className="muted">Add a student, personalize their card, and keep your class organized.</p>
    <div className="workspace">
      <StudentForm onAdd={addStudent} />
      <section aria-label="Student list">
        <div className="list-heading"><h2>Students <span className="badge">{students.length}</span></h2><label>Search by name<input type="search" value={search} onChange={(event) => setSearch(event.target.value)} placeholder="Find a student" /></label></div>
        {visible.length ? <StudentList students={visible} onDelete={deleteStudent} onColorChange={changeColor} /> : <p className="empty">{students.length ? 'No students match your search.' : 'Your class is empty. Add your first student.'}</p>}
      </section>
    </div>
  </main>;
}
