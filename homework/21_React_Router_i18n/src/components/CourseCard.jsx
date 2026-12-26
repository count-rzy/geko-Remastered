import React from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
export default function CourseCard({ title, teacher, id }) {
  const { t } = useTranslation();
  return <article className="panel course-card"><div className="course-art" aria-hidden="true">{id === 'html-css' ? '</>' : id === 'javascript' ? 'JS' : '⚛'}</div><h2>{title}</h2><p className="muted">{t('teacher')}: {teacher}</p><Link className="button" to={`/courses/${id}`}>{t('details')}</Link></article>;
}
