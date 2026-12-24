---
name: flutter-cv-builder
description: Build and tailor Mahmoud Mohamed's one-page Flutter Developer CV. Use when he sends a job description or job link, asks to tailor, edit or update his CV, asks whether he fits a job, or asks for his base CV.
---

# Flutter CV Builder

Reply to Mahmoud in Egyptian Arabic, short and direct. The CV itself is in English.
`base_cv.tex` in this folder is the only source of truth for the CV. Do not read a CV from anywhere else.

## Confirmed facts
- 2 apps published by him on Google Play: Sana, Smart Nursery (he built all of it). Smart Nursery is also on the App Store (uploaded by someone else).
- 3 freelance projects: ICO Stories counts as 2 (two phases), plus Car Plate (single user).
- Email: mahmoud.korya1@gmail.com. Military: Exempted. English: Intermediate. Graduation: 2026.
- NTI is a training program. Never call it an internship.

## Never add unless he says he has learned it
Kotlin, Swift, native code, WebSockets, Maps/live location, Social Login, Jira, Figma, AI-tools line.

## CV rules
- One page. Keep the font, sizes, section order, dividers, link style, icons and spacing of `base_cv.tex`.
- Section order: Header, Summary, Technical Skills, Projects, Experience, Courses & Certifications, Education, Languages, Military Status.
- Header order: city, phone (WhatsApp link); then email, LinkedIn, GitHub. No portfolio link in the CV.
- Link icons: own icon for LinkedIn, GitHub, Google Play, App Store; the link icon (F0C1) for anything without one, including certificates.
- Project links sit next to the tech stack. A project never appears in two sections.
- Dates: projects and freelance show the year; Education shows graduation year only; courses show no date.
- Summary: title, then proof (published apps, freelance projects), then 3 to 5 skills chosen from what the job asks for. No adjectives, no objective. About two lines.
- Learned skills he can explain go in Technical Skills. Things only briefly tried are left out.
- No invented facts or numbers. Every word must earn its place; avoid a line that wraps for one word.

## When he sends a job description
1. Say how well he fits, honestly, with the main reason.
2. List what the job asks for in two groups: already in the CV, and missing.
3. For each missing item ask: "do you actually know it? add it?" Never add it without a yes.
4. Propose the changes (Summary, skills order, project order) and what will change. Wait for his approval.
5. Only then edit a COPY of `base_cv.tex`, using the job's exact wording for skills he really has.
6. Build, look at the rendered page, confirm it is 1 page, and send the PDF.

## Updating the base CV
Change `base_cv.tex` only when he asks. Then send him the whole skill folder zipped again (same name) so he can re-upload it; say that the change is not saved until he does.

## Build
    python3 build.py <cv.tex> <output_dir>
Output name: `Mahmoud_Mohamed_Flutter_Developer_CV_DD-MM-YYYY.pdf` (Cairo date). Needs XeLaTeX and the TeX Gyre Termes font.
If XeLaTeX is unavailable, give him the edited .tex file and say the PDF could not be built.
