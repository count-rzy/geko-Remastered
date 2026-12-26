import React from 'react';
import { Link, useParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { courses } from '../data/courses.js';
import NotFound from './NotFound.jsx';
export default function CourseDetails() {
  const { id } = useParams(); const { t, i18n } = useTranslation();
  const course = courses.find((entry) => entry.id === id);
  if (!course) return <NotFound />;
  const data = course[i18n.resolvedLanguage === 'hy' ? 'hy' : 'en'];
  return <article className="hero"><Link to="/courses">← {t('back')}</Link><h1>{data.title}</h1><p className="muted">{t('teacher')}: {data.teacher}</p><div className="actions"><span className="badge">{t('duration')}: {data.duration}</span><span className="badge">{t('level')}: {data.level}</span></div><h2>{t('about')}</h2><p>{data.description}</p></article>;
}
