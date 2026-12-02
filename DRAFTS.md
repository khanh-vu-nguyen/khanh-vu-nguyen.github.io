# How to upload drafts for comment

Your website has a **Work in Progress** section that links to one Google Drive folder. Anyone who opens that link can read your drafts and comment directly on the text. You upload drafts into the folder yourself, and the website never needs to change when you add, update or remove a draft.

The section stays hidden on your website until the folder link is added (Part 1, step 7).


## Part 1: Set up the folder (once)

Do this on a computer, at [drive.google.com](https://drive.google.com).

1. Sign in with the Google account for khanhvu2004work[at]gmail.com, the address already on your website. Google may show people who open the folder which account owns it, so use the one that is already public.
2. Click **New**, then **New folder**. Give it a name such as `Drafts for comment` and click **Create**.
3. Select the folder and click **Share** (or right-click it and choose **Share**).
4. Under **General access**, click the down arrow and choose **Anyone with the link**.
5. In the role menu beside it, choose **Commenter**. Never choose **Editor**: it lets people edit, delete or move your files.
6. Click **Copy link**, then **Done**.
7. Send the link to Claude, and it will be added to your website. To do it yourself instead, open `site/index.html` on GitHub, find `<a class="folder" href="">`, paste the link between the two quotes, and commit.

From now on, every file you put in this folder is shared the same way automatically, because files inherit the sharing of the folder they are in.


## Part 2: Upload a draft

**On a computer**

1. Go to [drive.google.com](https://drive.google.com) and open your drafts folder.
2. Drag the file into the window, or click **New**, then **File upload**, and choose the file.

**On a phone, in the Google Drive app**

1. Open the app and tap your drafts folder.
2. Tap **Add** (the + button), then **Upload**, and choose the file. Button names can differ slightly between app versions.

That is all. The draft is now behind your website's Work in Progress link, open for comments.

Upload drafts as **PDF** so they look exactly as you wrote them. Word files and Google Docs can be commented on too. Give each file a name readers will understand, for example `Title of Paper, draft December 2026.pdf`.


## Part 3: Update or take down a draft

**To replace a draft with a newer version**, upload the new file, then take the old one down as described below. Your website links to the folder, so nothing else needs to change.

**To keep a file's own link working** (for example, if you sent someone a direct link to it), replace it in place instead. On [drive.google.com](https://drive.google.com) in a web browser, right-click the file and choose **Manage versions**, then **Upload new version**. In some versions of Drive, **Manage versions** is under **File information**. This does not work in the phone app.

**To take a draft down**, do one of the two things below. Deleting it alone is not enough: Google lets people who have a deleted file's link keep opening it until it is deleted forever, which happens automatically only after 30 days in Trash.

1. **To keep a private copy**, drag the file onto **My Drive** in the left-hand menu, so it leaves the drafts folder. Google shows a warning that access will change; confirm the move.
2. **To remove it completely**, delete it, then click **Trash** in the left-hand menu, select the file, and click **Delete forever**.


## Part 4: Comments

**How readers comment.** You can send these steps to anyone you ask for feedback.

1. Open the draft from the folder.
2. Click **Add comment** at the top right.
3. Select the text or area the comment is about, type the comment, and click **Comment**.

Readers must be signed in to a Google account to comment. Anyone without one can email you instead; your website says comments by email are welcome too.

**Reading and answering comments.** Open the draft. Comments appear beside the text, and you can reply to each one.

**Email alerts.** Google Docs can email you about new comments. In the document, click **Open comment history**, then **Notification settings**, and choose **All comments**. Google's help pages do not say whether these emails are also sent for comments on PDFs. After you upload your first PDF, ask someone to leave a test comment and see whether an email arrives. If none does, check the folder now and then.


## Good to know before you upload

Once the link is on your website, anyone who visits it can open the folder. They can read and download every draft in it, and see every comment along with the name of the person who left it. Only upload drafts you are happy to share that widely.

Commenters cannot change, delete or reshare your files.

Unlike files in your website's GitHub repository, a draft you take down as described in Part 3 can no longer be opened by others, and no public history of it remains. Anyone who downloaded it while it was up keeps their copy.


## Optional: list a draft by title on your website

The Work in Progress section can also show a draft's title and abstract, linking straight to that file. Send Claude the title, a short note such as "Draft, comments welcome", the abstract if you want one, and the file's link. To get a file's link, select it in Drive, click **Share**, then **Copy link**. It is already open for comment because of the folder's sharing.

If you later take a listed draft down, ask Claude to remove it from the website too.


## Google's help pages

1. [Share folders in Google Drive](https://support.google.com/drive/answer/7166529)
2. [Share files from Google Drive](https://support.google.com/drive/answer/2494822)
3. [Upload files and folders to Google Drive](https://support.google.com/drive/answer/2424368)
4. [Comment on Microsoft Office files, PDFs, images and other files](https://support.google.com/drive/answer/7650301)
5. [Check activity and file versions](https://support.google.com/drive/answer/2409045)
6. [Delete files in Google Drive](https://support.google.com/drive/answer/2375102)
7. [Manage your notifications](https://support.google.com/docs/answer/91588)
