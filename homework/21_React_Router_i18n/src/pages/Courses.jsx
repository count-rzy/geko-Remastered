import React from 'react';
import { useTranslation } from 'react-i18next';
import { courses } from '../data/courses.js';
import CourseCard from '../components/CourseCard.jsx';
export default function Courses() { const { t, i18n } = useTranslation(); const language = i18n.resolvedLanguage === 'hy' ? 'hy' : 'en'; return <section><h1>{t('catalog')}</h1><p className="muted">{t('catalogIntro')}</p><div className="grid">{courses.map((course) => <CourseCard key={course.id} id={course.id} title={course[language].title} teacher={course[language].teacher} />)}</div></section>; }
