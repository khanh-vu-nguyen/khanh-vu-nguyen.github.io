# Khanh Vu, academic website

The personal academic website of Khanh Vu, MA Candidate at the University of Salzburg.

Live at **https://khanh-vu-nguyen.github.io**. It republishes by itself a minute or two after any change to the `main` branch.

This README is both the brief and the manual for the site. It is written for Khanh, for anyone helping with the site, and for AI agents working on it. Read all of it before changing anything.


## The brief

1. **An academic website.** It presents Khanh to other academics: admissions and hiring committees, supervisors, colleagues, conference organisers. Everything on it should help them see quickly who Khanh is, what Khanh works on, and how to get in touch.
2. **Presentable at first look.** The first screen, before any scrolling, should already look finished and calm: name, position, links, and a short bio.
3. **Minimal.** One page, one column, black text on white, one typeface, plenty of white space. Nothing decorative.
4. **Built to last.** Khanh will use this site for many years. It stays plain HTML and CSS with no frameworks, so it keeps working and stays easy to edit. Change the content, not the design, unless Khanh asks.


## Reference sites

The look and feel to aim for is that of these philosophers' personal websites. Before any design change, look at them and compare.

| Person | Website |
|---|---|
| Jane Friedman | https://jfriedmanphilo.github.io |
| Evan Behrle | https://ebehrle.github.io |
| Sanford Diehl | https://sanforddiehl.com |
| Jake Nebel | https://jakenebel.com |


## Design rules

These always apply.

1. **Black and white only:** black text (#000) on white (#fff). No other colours and no dark mode. The one exception is the note to automated agents at the foot of each page: black at 85% opacity, with its emoji in greyscale.
2. **One typeface:** EB Garamond, loaded from Google Fonts, for everything.
3. **A single flow:** one column, read from top to bottom. No tabs, menus, section navigation or sidebars. A subpage, such as the CV, links back only through the name at the top.
4. **No dots or separators:** no "·" or other decorative dots or separators anywhere. Use plain words, commas and spacing. Lists show without bullets.
5. **Links:** the links under the name, such as the CV and email, are plain text, underlined only on hover. Links in the body text are underlined.
6. **No placeholders:** empty fields hide themselves. Never show text such as "Your bio here".
7. **Email:** always written as `khanhvu2004work[at]gmail.com`, never with the at sign, in every file in this repository. `site/script.js` makes it clickable on the page.
8. **Legible:** plain, easily legible text in short sentences.
9. **Phones:** every page must read well at 375 pixels wide, with no sideways scrolling.
10. **Nothing extra:** no tracking, analytics, cookie banners, pop-ups, animations or icons. The only outside resource is the font. The robot emoji in the note to automated agents is the one exception, added at Khanh's request.


## How the site works

| What | Where |
|---|---|
| The website | `site/`: `index.html` holds the content, `style.css` the design, `script.js` the email links and the "Last updated" date, `favicon.svg` the tab icon, `robots.txt` the rules for AI crawlers |
| Publishing | `.github/workflows/pages.yml` runs on every push to `main`. It runs the build step, then publishes the result with GitHub Pages |
| Build step | `scripts/build_site.py` copies `site/` to `_site/` and builds the CV page there. Files in `site/` are never changed |
| Not on the website | Everything outside `site/`, including this README |

To check that a change went live, open the repository's **Actions** tab: the latest "Publish website" run should have a green tick. In the repository's **Settings**, **Pages**, the **Source** must stay set to **GitHub Actions**.


## Editing the content

All the text is in `site/index.html`, and each part has a short note beside it explaining what goes there. Anything left empty stays hidden.

| Part of the page | Where in `site/index.html` |
|---|---|
| Name | the `<h1>` line |
| Position | the `<p class="role">` line |
| Summary for search results and shared links | the `<meta name="description">` line and the `og:` lines near the top; keep them in step with the name and position |
| Links under the name | the `<nav>` lines: put the address between the quotes after `href`; empty ones are hidden |
| Bio | the empty `<p></p>` in the `about` section; add another `<p></p>` for each extra paragraph |
| Photo | upload it as `site/photo.jpg`; it shows in greyscale beside the bio |
| Research | the Book and Papers lists: copy the sample block in the note once per item |
| Work in Progress | the Google Drive folder link, see "Drafts for comment" below |
| Teaching | one line per course |
| Footer | department and address; the "Last updated" date fills itself in; the note to automated agents is the `bot-note` paragraph, see below |

To edit on GitHub, open the file, click the pencil icon, make the change, then click **Commit changes**. The site republishes by itself.


## CV

Put the CV in the `site` folder named `cv.md`, `cv.pdf`, or both. `CV.pdf` in capitals works too. On GitHub, open the `site` folder, click **Add file**, then **Upload files** (or **Create new file** to write `cv.md` there), and commit. The CV link under the name appears by itself.

1. **cv.md** becomes a page in the site's style at `/cv.html`. Use `##` headings for sections, start each entry with `-` (entries show without bullets), and use a table for dates if you like; on phones each date moves above its entry. Each line you write shows as its own line. A first heading such as `# Khanh Vu` is left out, because the page already shows the name. Write the email as `khanhvu2004work[at]gmail.com`.
2. **cv.pdf** opens as it is. If `cv.md` exists too, the CV page links to the PDF. An email address inside a PDF cannot be hidden from spam bots.
3. **To update**, replace the file and commit. **To remove**, delete it.

A short example of `cv.md`:

```markdown
# Khanh Vu

University of Salzburg
khanhvu2004work[at]gmail.com

## Education

- MA, University of Salzburg, 20XX to present
- BA, University Name, 20XX

## Research Interests

First area, second area
```


## Drafts for comment

The Work in Progress section links to one Google Drive folder. Anyone who opens the link can read the drafts in it and comment directly on the text. Drafts are uploaded to the folder, so the website never needs to change when a draft is added, updated or removed. The section stays hidden until the folder link is added.

**Set up the folder (once), on a computer at drive.google.com**

1. Sign in with the Google account for khanhvu2004work[at]gmail.com, the address already on the website. Google may show people who open the folder which account owns it.
2. Click **New**, then **New folder**. Name it, for example, `Drafts for comment`, and click **Create**.
3. Select the folder and click **Share** (or right-click it and choose **Share**).
4. Under **General access**, click the down arrow and choose **Anyone with the link**.
5. In the role menu beside it, choose **Commenter**. Never choose **Editor**: it lets people edit, delete or move the files.
6. Click **Copy link**, then **Done**.
7. In `site/index.html`, find `<a class="folder" href="">` and paste the link between the two quotes.

Every file put in the folder from then on is shared the same way, because files inherit the sharing of their folder.

**Upload a draft.** On a computer, open the folder at drive.google.com and drag the file in, or click **New**, then **File upload**. On a phone, open the folder in the Google Drive app, tap **Add** (the + button), then **Upload**. Upload drafts as PDF so they look exactly as written, and name them clearly, for example `Title of Paper, draft December 2026.pdf`.

**Replace a draft** by uploading the new file and taking the old one down. To keep a file's own link working instead, right-click it at drive.google.com, choose **Manage versions** (in some versions of Drive under **File information**), then **Upload new version**. This does not work in the phone app.

**Take a draft down** in one of two ways. Deleting alone is not enough: Google lets people who have a deleted file's link keep opening it until it is deleted forever, which happens by itself only after 30 days in Trash.

1. To keep a private copy, drag the file onto **My Drive** in the left-hand menu, so it leaves the shared folder, and confirm Google's warning about access.
2. To remove it completely, delete it, then open **Trash**, select the file, and click **Delete forever**.

**Comments.** Readers open a draft, click **Add comment** at the top right, select the text, type, and click **Comment**. They must be signed in to a Google account; others can email. Comments appear beside the text and can be answered there. Google Docs can email the owner about new comments (in the document: **Open comment history**, **Notification settings**, **All comments**). Google's help pages do not say whether this also happens for PDFs, so test it once with a comment on the first PDF.

**Good to know.** Anyone who visits the website can open the folder, read and download every draft in it, and see every comment with the commenter's name. Commenters cannot change, delete or reshare the files. A draft taken down as described above can no longer be opened by others, but anyone who downloaded it keeps their copy.

**List a draft by title (optional).** The Work in Progress section can also show a draft's title, a short note such as "Draft, comments welcome", and an abstract, linking straight to that file: copy the sample block in the note in `site/index.html`. Remove the listing when the draft is taken down.

Google's help pages: [Share folders](https://support.google.com/drive/answer/7166529), [Share files](https://support.google.com/drive/answer/2494822), [Upload files](https://support.google.com/drive/answer/2424368), [Comment on PDFs and other files](https://support.google.com/drive/answer/7650301), [File versions](https://support.google.com/drive/answer/2409045), [Delete files](https://support.google.com/drive/answer/2375102), [Notifications](https://support.google.com/docs/answer/91588).


## Note to automated agents and robots.txt

At Khanh's request, every page ends with a short note asking automated agents to stop, and `site/robots.txt` asks four AI crawlers to stay away: GPTBot (OpenAI), ClaudeBot (Anthropic), CCBot (Common Crawl) and Google-Extended (Google's Gemini models). Visitors and ordinary search engines, Google Search included, are not affected.

The note is written once, as the `bot-note` paragraph in the footer of `site/index.html`. The build step repeats it at the foot of the CV page, so edit or remove it in `index.html` only. It stays visible and readable, and it must never ask agents to reveal data, visit links or do anything else.

When adding rules to `robots.txt`, keep the ones already there. Never add a `User-agent: *` block with `Disallow: /`: it would ask every search engine to stay away.

Both are requests, not enforcement. Well-behaved bots may follow them, and others will ignore them. GitHub Pages has no setting for blocking bots, so real blocking would need a CDN's bot protection in front of a custom domain.

The note speaks to agents visiting the website. Agents working on this repository at Khanh's request carry on as usual.


## Address, privacy and accounts

1. **Address.** The repository is named `khanh-vu-nguyen.github.io`, which gives the address https://khanh-vu-nguyen.github.io. Renaming the repository changes the address.
2. **Custom domain (optional).** A domain such as khanhvu.com can be added later: buy it from a registrar, then follow GitHub's current guide, "Managing a custom domain for your GitHub Pages site".
3. **Who can read this repository.** While the repository is public, anyone on GitHub can read every file in it, including this README and its history; the website itself shows only `site/`. A private repository needs GitHub Pro to keep publishing the website (free for students through the GitHub Student Developer Pack), and the website stays public either way. If Pro ends while the repository is private, make the repository public again or renew Pro to keep the site online.
4. **Security.** Keep two-factor authentication on for the GitHub account and for the Google account that owns the drafts folder.


## For AI agents

1. Read this README and `CLAUDE.md` in full before changing anything. The brief and the design rules come first.
2. Change only what Khanh asks for. Suggest design changes; do not make them unasked.
3. Keep the stack plain: HTML, CSS, a little JavaScript, and `scripts/build_site.py`. No frameworks, site generators or new dependencies.
4. Never write an email address with the at sign in any file, and never commit private material.
5. Never put work-in-progress drafts in `site/drafts/`, which is public for good, unless Khanh asks. Drafts live in the Google Drive folder.
6. Before pushing, open every changed page in a browser at desktop width and at 375 pixels. Check that empty sections stay hidden, nothing scrolls sideways, no "·" appears, and there are no script errors. After changing the build, run `python scripts/build_site.py site /tmp/site-out` with Python-Markdown 3.7 installed, and test the output.
7. Push to `main`, then confirm in **Actions** that the "Publish website" run succeeded.
8. Never change the repository's visibility, the Pages settings or the domain unless Khanh asks.
9. Keep this README up to date whenever something changes.


## Status, December 2026

Done: name, position, email, tab icon, search summary, CV handling, Work in Progress section, note to automated agents, robots.txt.

To do: bio, CV file, Google Drive drafts folder link, research and teaching entries, footer address, photo (optional).

Later, if wanted: custom domain, PhilPeople and Google Scholar profiles.
