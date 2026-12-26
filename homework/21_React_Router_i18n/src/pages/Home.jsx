import React from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
export default function Home() { const { t } = useTranslation(); return <section className="hero"><p className="eyebrow">{t('eyebrow')}</p><h1>{t('headline')}</h1><p className="muted">{t('intro')}</p><Link className="button" to="/courses">{t('browse')}</Link></section>; }
