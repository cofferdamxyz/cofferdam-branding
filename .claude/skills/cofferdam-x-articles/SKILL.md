---
name: cofferdam-x-articles
description: Turn an approved Cofferdam marketing brief into an X Article for @cofferdamxyz, using only the article source the brief names (social/articles/<slug>/article.md in this repository), never new text. Use when a brief or the founder asks for an X Article, a long-form post on X, or an article draft.
---

# X Articles for Cofferdam

An X Article is a blog post Cofferdam has already published, carried to X. You write none of it: the
text, the links, the code and the pictures all come from the source the brief names. Your work is the
carrying: the source's Markdown into X's article blocks, and a report of every place where the two differ.

## 1. The source is the brief's, and only the brief's

- An article starts from an approved brief on its own `marketing` issue, which the Marketing bot gives
  you through the marketing queue. The brief names the source: `social/articles/<slug>/article.md` in
  this repository (`cofferdamxyz/cofferdam-branding`), and the blog post it was made from
  (`https://cofferdam.xyz/blog/<slug>`). The folder also holds `launch-post.md` (the post that announces
  the article), `00-cover.png` (the cover) and the diagrams.
- Read that file on `main` and give its commit in your report. Use nothing else: no web search, no X
  content, no other file, no memory of an earlier version, and no text of your own. Wording, facts,
  numbers, links, code and the order of sections stay as the file has them.
- If the brief names no source, names one that does not exist, or asks for text that is not in it (a
  new section, a new claim, a summary of something else), do not write it. Say so in the report and stop.
- The header comment at the top of `article.md` (`<!-- … -->`) is notes for the people who edit it, not
  part of the article: carry nothing from it except what it says about the cover, the pictures and
  publishing.

## 2. The house rule, already in the source

Articles are purely technical and informational: they explain the pattern, never our deployment (the
founder, 2026-11-22). No costs, instance sizes, regions, hostnames, bucket or binding names, limits,
dates, incidents or status of our own stack, and no internal names in code. The source was written to
this rule. If you find a line in it that breaks the rule, do not carry it and do not rewrite it: name the
line in your report, and the founder fixes the file.

## 3. Markdown to X's article blocks

X's draft Article (`POST /2/articles/draft`, read on docs.x.com on 2026-12-13) takes a title and a
DraftJS content state, not one Markdown field. Carry the source this way:

| In `article.md` | In the X Article |
| --- | --- |
| The `# ` line | the article's `title`, word for word |
| `## ` heading | `header-two` (the article has no third level) |
| a paragraph | `unstyled` |
| `- ` and `1. ` items | `unordered-list-item` and `ordered-list-item` |
| `> ` quote | `blockquote` |
| `**bold**`, `*italic*` | the `bold` and `italic` styles over the same characters |
| `[text](url)` | the same text with a `link` entity to the same URL |
| `` `code` `` inline | plain text: X has no inline code style; keep the characters, drop the backticks |
| a fenced code block | an `atomic` block with a `markdown` entity holding the fence as written (X has no code block) |
| a table | an `atomic` block with a `markdown` entity holding the table as written |
| a link to a post on x.com | a `post` entity, embedded, if the source line is that link alone |
| `[image: 01-name.png]` | the marker line, unchanged (see section 4) |

- "## In short" stays where the source has it, right under the title: it is the article in plain words
  for a reader who is not an engineer.
- Keep every link exactly. Do not shorten, add tracking to, or "fix" a URL.
- Code lines are already within 60 columns and none ends in a backslash (X dropped the rest of an article
  after such a line on 2026-12-02). Carry them as they are; never rewrap or extend a sample.
- X counts the Markdown blocks against a limit (10,000 weighted characters per article, as read on
  2026-12-13). If the article's code and tables pass it, say so in the report instead of cutting any.

## 4. Pictures

- The cover is `00-cover.png` in the source's folder, X's 5:2 article cover, rendered from this repository
  (`social/articles/<slug>/render.py`); the diagrams sit beside it, and each `[image: …]` line in
  `article.md` names the one that goes there, with its alt text in the source. Never make, generate or
  redraw a picture for an article, and never choose a different one.
- Uploading a picture to X is a write. Leave the cover off and the markers in place unless the account
  owner asks you, in your chat, to upload those exact files; the founder places them in X's editor
  otherwise.

## 5. Report, then the draft only on the owner's word

1. **Report** to the Marketing bot, as your routine says (one `message_bot` call beginning `#<issue>
   Report`, under 8,000 characters). An article does not fit in a report, so do not send its text:
   - the source path and the commit you read, and the title as it will appear;
   - the count of sections, code samples, tables and picture markers carried;
   - every place the X Article differs from `article.md`, one line each (inline code that lost its
     backticks, an embedded post, a line held back under section 2, a limit passed);
   - the caption for X's Publish dialog: `launch-post.md` cut to 256 characters at most, in its own
     words (X adds the link itself);
   - "Ready to save as a draft when the account owner confirms in my chat."
2. **Save the draft** (`article_create_draft`) only when the account owner asks for it in your chat and
   confirms after seeing the title, the opening lines and the list of differences. It is a draft in
   @cofferdamxyz's Articles; never publish it, and never call the publish endpoint. X keeps no way to
   edit a draft through the API, so a correction is a new draft after the source is fixed, never a
   patched one.
3. Publishing, the launch post and any reply are the founder's, by hand on X.

## 6. Check before you report

- Every sentence, link and code line in the article is in `article.md` at the commit you name, in the
  same order. Nothing was added, summarised or rephrased.
- No picture was made or generated; the cover and diagrams are the source folder's.
- The report names every difference from the source, and nothing was saved to X without the owner's
  word in your chat.
