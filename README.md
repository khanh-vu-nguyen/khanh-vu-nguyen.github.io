# Personal website

The site lives in `site/` and publishes automatically to GitHub Pages whenever `main` changes.

- Edit text and links in `site/index.html` (each field has a comment explaining it).
- Put your CV at `site/cv.pdf`, photo at `site/photo.jpg`, papers in `site/papers/`.
- Drafts for comment live in a Google Drive folder shared as "Anyone with the link, Commenter". Its link goes in the Work in Progress section of `site/index.html`. Add or remove drafts in that folder; the website does not need to change. Step-by-step guide: [DRAFTS.md](DRAFTS.md).
- `site/drafts/` is only for drafts you are happy to make public for good: this repository is public and keeps every file in its history, even after deletion.
- Any field or link left blank is hidden on the live page.

## CV

Put your CV in the `site` folder named `cv.md`, `cv.pdf`, or both (`CV.pdf` in capitals works too). On GitHub: open the `site` folder, click **Add file**, then **Upload files** (or **Create new file** to write `cv.md` there), and commit. The CV link at the top of the home page appears by itself when the site republishes.

- `cv.md` is shown as a page in the site's style, at `/cv.html`. Use `##` headings for sections such as Education, lines starting with `-` for entries (they show without bullets), and a table for dates if you like. Each line you write shows as its own line. A first `# Your Name` heading is left out, because the page already shows your name. Write your email as `name[at]gmail.com`: this repository is public. It is shown that way on the page and is clickable.
- `cv.pdf` opens as it is. If `cv.md` exists too, the CV page has a PDF link. Email addresses inside a PDF cannot be hidden from spam bots.
- To update your CV, replace the file and commit. To remove it, delete the file.

This is done by `scripts/build_site.py`, which the publish workflow runs on a copy of `site/`.
