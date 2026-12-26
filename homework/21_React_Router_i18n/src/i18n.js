import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
const resources = {
  "en": {
    "translation": {
      "home": "Home",
      "courses": "Courses",
      "brand": "OPEN CLASS",
      "eyebrow": "Learn at your pace",
      "headline": "Build something new.",
      "intro": "Explore practical courses in web development and design.",
      "browse": "Explore courses",
      "catalog": "Course catalog",
      "catalogIntro": "Three paths to your next skill. Choose a course to learn more.",
      "teacher": "Teacher",
      "details": "Course details",
      "back": "Back to courses",
      "notFound": "Page not found",
      "missing": "The page or course you requested does not exist.",
      "goHome": "Go home",
      "language": "Choose language",
      "about": "About this course",
      "duration": "Duration",
      "level": "Level"
    }
  },
  "hy": {
    "translation": {
      "home": "Գլխավոր",
      "courses": "Դասընթացներ",
      "brand": "ԲԱՑ ԴԱՍ",
      "eyebrow": "Սովորեք ձեր տեմպով",
      "headline": "Ստեղծեք նոր բան։",
      "intro": "Բացահայտեք վեբ ծրագրավորման և դիզայնի գործնական դասընթացները։",
      "browse": "Դիտել դասընթացները",
      "catalog": "Դասընթացների ցանկ",
      "catalogIntro": "Երեք ուղղություն՝ նոր հմտություններ ձեռք բերելու համար։",
      "teacher": "Դասավանդող",
      "details": "Մանրամասներ",
      "back": "Վերադառնալ դասընթացներին",
      "notFound": "Էջը չի գտնվել",
      "missing": "Պահանջված էջը կամ դասընթացը գոյություն չունի։",
      "goHome": "Գլխավոր էջ",
      "language": "Ընտրել լեզուն",
      "about": "Դասընթացի մասին",
      "duration": "Տևողություն",
      "level": "Մակարդակ"
    }
  }
};
i18n.use(initReactI18next).init({ resources, lng: 'hy', fallbackLng: 'en', interpolation: { escapeValue: false } });
document.documentElement.lang = 'hy';
i18n.on('languageChanged', (language) => { document.documentElement.lang = language; });
export default i18n;
