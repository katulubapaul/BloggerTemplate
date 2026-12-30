# Installing INKORA on Blogger

This guide takes you from download to a finished setup. It takes about ten minutes.

## 1. Back up your current theme

Restoring a theme replaces the HTML of your current one. Your posts, pages, comments and settings are
not affected, but gadgets that do not exist in INKORA may be removed.

1. In [Blogger](https://www.blogger.com), open your blog and choose **Theme**.
2. Click the small arrow next to **Customize** and choose **Backup**.
3. Click **Download** and keep the file. You can restore it the same way if you change your mind.

## 2. Upload INKORA

1. Download [`inkora.xml`](../inkora.xml). On GitHub, open the file and use **Download raw file**.
   Do not copy it from the page preview: the file must stay exactly as it is.
2. In **Theme**, click the arrow next to **Customize** again and choose **Restore**.
3. Choose **Upload**, select `inkora.xml` and confirm.

If Blogger shows a message about widgets that will be deleted, those are gadgets from your old theme that
INKORA has no place for. You can add the ones you need again in **Layout**.

> **Mobile theme:** in **Theme**, open the arrow menu, choose **Mobile settings** and select
> **Desktop** (or make sure "Show desktop theme on mobile devices" is on). INKORA is responsive and is
> meant to be used on phones too.

## 3. Set up your blog in Layout

Open **Layout**. Each box is a gadget you can edit with its pencil icon.

| Section | Gadget | What to do |
| --- | --- | --- |
| Header: logo and title | Header | Your blog title and description (the description is shown next to the title on the homepage). To use a logo, upload an image and choose **Instead of title and description**. Keep the logo about 40 px tall, at least 80 px for sharp screens. |
| Main navigation | Pages | Choose which pages appear in the menu and add links, such as label pages (`/search/label/Technology`). |
| Homepage: featured article | Featured Post | Leave **Use most recent post** on, or pick a post to feature. |
| Main column | Blog Posts | Number of posts on the homepage is set in **Settings › Posts › Max posts shown on main page**. 6 or 8 suits the two-column grid. |
| Sidebar | About, Most read, Topics, Archive | Edit or remove them, and add any other gadget. |
| Homepage: topic sections | Link List "Topic sections" | One row per section. See below. |
| Footer: about text | HTML/JavaScript | A sentence or two about your blog. |
| Footer: link columns | Link Lists "Explore" and "Follow" | Footer links and social profiles. Rows whose URL is `#` are hidden. |

Click **Save** at the bottom of the Layout page when you are done.

### Topic sections

Each row of the **Topic sections** gadget becomes a block of four recent posts on the homepage.

- **Site name:** the heading, for example `Technology`.
- **Site URL:** the label page, for example `/search/label/Technology`.

The label in the URL must match a label you use on posts (it is case sensitive). A section with no posts is
hidden, so you can set sections up before writing.

### Social links

In the **Follow** gadget, replace `#` with your profile addresses. INKORA recognises Facebook, Instagram,
X/Twitter, LinkedIn, YouTube, GitHub, TikTok, Pinterest, Threads, Bluesky, Mastodon (any address
containing "mastodon"), Telegram, Reddit, WhatsApp, email (`mailto:`) and RSS links, and shows their icon.

## 4. Recommended Blogger settings

| Setting | Where | Recommendation |
| --- | --- | --- |
| Search description | **Settings › Meta tags** | Turn on and write one for the blog. On each post, the search description is also shown as the standfirst under the title. |
| Max posts on main page | **Settings › Posts** | 6 to 10. |
| Image lightbox | **Settings › Posts** | Your choice; both work. |
| Comment location | **Settings › Comments** | **Embedded** shows the form under the article. |
| Site feed | **Settings › Site feed** | Keep "Allow blog feed" on **Full** or **Until jump break**. Topic sections and related posts read the feed; with **None** they stay hidden. |
| HTTPS | **Settings › HTTPS** | Turn on HTTPS redirect. |
| Profile photo and "About me" | Your Blogger profile | Used in the byline, the author box and the About gadget. |
| Favicon | **Layout › Favicon** | Upload a square image. |

Use **labels** on every post: the first label (alphabetically) becomes the post's category in cards,
the breadcrumb and related posts. Insert a **jump break** in long posts to keep the homepage light.

## 5. Make it yours

Open **Theme › Customize › Advanced** to change colours, fonts, widths and the theme options. See the
[customization guide](customization.md).

## Updating to a new version

1. Back up your theme (step 1).
2. Note any changes you made in **Edit HTML** — they will be replaced.
3. Restore the new `inkora.xml`. Blogger keeps gadget content (menus, links, text) for gadgets with the same
   IDs, and INKORA keeps its IDs stable between versions.
4. Theme Designer values are reset to the new defaults; set your colours again if needed.

Read the [changelog](../CHANGELOG.md) before updating.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| Blogger refuses the file | Make sure you uploaded the raw `inkora.xml`, not an HTML page saved from GitHub. The file must start with `<?xml`. |
| Topic sections or related posts never appear | Check that the labels in the URLs exist and that the blog feed is not set to **None**. Private blogs have no public feed. |
| Dates show the wrong month name language | Translate the month names in the `ink-date` includable (see the customization guide). |
| The menu shows only "Home" | Edit the **Main navigation** gadget and add pages or links. |
| Old gadgets disappeared | They had no place in INKORA. Add them again in **Layout**. |
| Gadgets from my old theme appear in the sidebar | Blogger moves gadgets that INKORA has no place for into the sidebar. In **Layout**, delete the ones you don't need (INKORA already has search, an About box, labels, popular posts and an archive), or drag them to another section. |
