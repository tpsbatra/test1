# Publishing this project on GitHub Pages

This puts your page on the internet, free, at a web address you can share. You need a GitHub account. It takes about ten minutes the first time.

## Step 1: Create a public repository

1. Sign in at [github.com](https://github.com).
2. Click the **+** button at the top right, then **New repository**.
3. Under **Repository name**, type a short name with no spaces, such as `shipment-summary`.
4. Choose **Public**. GitHub Pages needs this on a free account.
5. Leave the tick boxes alone. Do not add a README here, because you already have one.
6. Click **Create repository**.

## Step 2: Upload the five files

1. On the new repository page, click **uploading an existing file** (or go to **Add file**, then **Upload files**).
2. Drag in all five files together:
   - `index.html`
   - `shipment_summary.py`
   - `orders.csv`
   - `README.md`
   - `PUBLISHING.md`
3. Check that the five names appear as a flat list, with no folder name in front of them. They must sit at the top level of the repository.
4. In the **Commit changes** box, type something like `Add shipment summary page`.
5. Click **Commit changes**.

## Step 3: Turn on GitHub Pages

1. Click **Settings** in the row of tabs along the top of the repository.
2. In the left-hand menu, click **Pages**.
3. Under **Source**, choose **Deploy from a branch**.
4. Under **Branch**, choose **main**.
5. In the folder box next to it, choose **/ (root)**.
6. Click **Save**.

## Step 4: Open your link

1. Stay on the **Pages** screen and wait a minute or two. Refresh the screen now and then.
2. A green box appears with your web address. It looks like this:

   `https://your-username.github.io/shipment-summary/`

3. Click **Visit site**, or copy the address and open it on your phone.
4. Wait for the page to say it is ready, then press **Run the summary**.

That address is yours to share. Each time you change a file in the repository, the page updates on its own after a minute or two.

## Troubleshooting

**The page says it cannot find a file**

- Open the repository and look at the file list. All five files must be listed on the front page of the repository, not inside a folder.
- Check the spelling of each name, including capital letters: `shipment_summary.py` and `orders.csv`. GitHub treats `Orders.csv` as a different file.
- If a file ended up in a folder, open it, click the pencil icon, and delete the folder name from the start of the file name box. Then commit the change.

**My changes do not appear yet**

- Wait two minutes. GitHub rebuilds the page after every change, and that takes a moment.
- Do a hard refresh in your browser: `Ctrl+Shift+R`, or `Cmd+Shift+R` on a Mac. Browsers like to hold on to the old version.
- Check that your change was actually committed. Open the file on GitHub and look at the contents.
- In **Settings**, then **Pages**, confirm it still says branch **main** and folder **/ (root)**.

**The page says Python could not load**

- Pyodide is downloaded from the internet the first time, so check your connection and refresh.
- On a slow connection the first load can take thirty seconds or more. Give it a little time before refreshing.

**The page works on GitHub but not when I open the file on my computer**

- That is expected. Browsers block pages that read files straight off the hard disk. See the "How to open it" section in `README.md` for the one-line command that starts a local server.
