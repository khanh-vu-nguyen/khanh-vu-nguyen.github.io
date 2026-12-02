# Instructions for agents

Read `README.md` in full before changing anything. It is the brief and the manual for this website, and the single source of truth.

The rules that matter most, in short:

- Keep the style minimal: black and white, EB Garamond, one column, a single flow with no tabs or menu sections.
- Do not use "·" or other decorative dots/separators anywhere on the site. Use plain, easily legible text (commas, words, or spacing).
- Write the email only as khanhvu2004work[at]gmail.com, never with the at sign, in any file.
- Drafts for comment are kept in the owner's Google Drive folder, linked from the Work in Progress section. Do not put work-in-progress drafts in `site/drafts/` (public for good) unless asked.
- CV: `site/cv.md` and/or `site/cv.pdf`. At publish time `scripts/build_site.py` builds `cv.html` from `cv.md` (on a copy, `_site/`) and points the empty home page CV link at it, or at `cv.pdf`.
- Test changed pages in a browser at desktop width and at 375 pixels before pushing, and confirm the "Publish website" run succeeded afterwards.
