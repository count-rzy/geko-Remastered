import React from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
export default function NotFound() { const { t } = useTranslation(); return <section className="hero"><div className="error-code">404</div><h1>{t('notFound')}</h1><p>{t('missing')}</p><Link className="button" to="/">{t('goHome')}</Link></section>; }
