import React from 'react';
import { useTranslation } from 'react-i18next';
export default function LanguageSwitcher() {
  const { t, i18n } = useTranslation();
  return <div className="language-switcher" role="group" aria-label={t('language')}>{['hy', 'en'].map((language) => <button key={language} type="button" aria-pressed={i18n.resolvedLanguage === language} onClick={() => i18n.changeLanguage(language)}>{language.toUpperCase()}</button>)}</div>;
}
