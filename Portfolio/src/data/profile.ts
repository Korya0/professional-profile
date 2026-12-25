// Single source of truth for the portfolio content.
// Keep this in sync with PROFILE.md at the repo root.

export interface ProfileLink {
  label: string;
  url: string;
}

export const profile = {
  name: 'Mahmoud Mohamed',
  title: 'Flutter Developer',
  tagline: 'Flutter Developer building production apps for Android and iOS.',
  about:
    'Flutter Developer with 2 apps on Google Play and 3 freelance projects, focused on real-time features and offline-first sync.',
  cv: 'cv/Mahmoud_Mohamed_Flutter_CV.pdf',
  location: 'Tanta, Egypt (Open to Relocation)',
  email: 'mahmoud.korya1@gmail.com',
  phone: '+20 106 517 1195',
  links: {
    portfolio: 'https://github.com/Korya0/professional-profile',
    linkedin: 'https://www.linkedin.com/in/mahmoudk25',
    github: 'https://github.com/Korya0',
  },
};

export interface Project {
  name: string;
  description: string;
  stack: string[];
  links: ProfileLink[];
}

export const projects: Project[] = [];

export interface Stat {
  value: number;
  suffix?: string;
  label: string;
  target?: string;
}

export const stats: Stat[] = [
  { value: 1, suffix: '+', label: 'Year Experience' },
  { value: 2, label: 'Apps Published', target: '#projects' },
  { value: 3, label: 'Freelance Projects', target: '#projects' },
];
