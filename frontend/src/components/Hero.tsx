import type { Profile } from '../api/types';
import { useI18n } from '../i18n/I18nProvider';
import { scrollToSection } from '../lib/sections';
import { BoardIllustration } from './BoardIllustration';
import { PlusRow } from './PlusRow';

export function Hero({ profile }: { profile: Profile }) {
  const { lang, t, tr } = useI18n();

  return (
    <section className="hero container" aria-labelledby="hero-title">
      <div className="hero__frame">
        <span className="corner corner--tl" aria-hidden="true" />
        <span className="corner corner--tr" aria-hidden="true" />
        <span className="corner corner--bl" aria-hidden="true" />
        <span className="corner corner--br" aria-hidden="true" />

        <p className="hero__unit label">UNIT / DEV-01 — {tr(profile.name)}</p>
        <BoardIllustration className="hero__art" />
        <h1 id="hero-title" className="hero__title" aria-label="Software Engineer">
          <span aria-hidden="true">SOFTWARE</span>
          <span aria-hidden="true" className="hero__title-right">
            ENGINEER
          </span>
        </h1>
        <p className="hero__fig label">FIG. 01 — SBC HOST / EXPLODED VIEW · NTS</p>
      </div>

      <PlusRow />

      <div className="hero__bottom">
        <p className="hero__about">{tr(profile.about)}</p>
        <div className="hero__cta">
          <p className="hero__cta-title">{t('hero.ctaTitle')}</p>
          <div className="btn-row">
            <button type="button" className="btn btn--ink" onClick={() => scrollToSection('projects')}>
              {t('hero.ctaProjects')} →
            </button>
            <a className="btn" href={profile.resumeUrl[lang]} download>
              {t('hero.ctaResume')} ↓
            </a>
          </div>
        </div>
      </div>
    </section>
  );
}
