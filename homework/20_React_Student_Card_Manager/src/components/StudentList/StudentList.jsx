import React from 'react';
import StudentCard from '../StudentCard/StudentCard.jsx';
import './StudentList.css';

export default function StudentList({ students, onDelete, onColorChange }) {
  return <div className="student-list">{students.map((student) => <StudentCard key={student.id} name={student.name} age={student.age} profession={student.profession} color={student.color} onDelete={() => onDelete(student.id)} onColorChange={(color) => onColorChange(student.id, color)} />)}</div>;
}
