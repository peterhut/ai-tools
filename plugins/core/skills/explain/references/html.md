# HTML explanations

Make a page when the reader has to operate, filter or compare something, or when the picture is too dense for a diagram. Otherwise stay with text.

- Write one self-contained file. Put styles, scripts and images inline, so it opens from disk and inside a restricted viewer without network access.
- Put the explanation in the HTML itself. Scripts may rearrange, filter or step through it, but the main point, the evidence and every branch must be readable with scripts off. Use `<details>` where plain disclosure is enough.
- Name what is explained, the repository and the full commit in visible text. Link evidence to that commit.
- Use real names and values. Insert supplied text as text, never as markup.
- Make it work at phone width, by keyboard and in light and dark. Never let colour carry meaning alone.
- Mark inferences and simplifications next to the claims they affect.

Save it in a temporary directory unless the reader asks for a repository file. Open it in a browser with scripts on and off when one is available and look at the result. Otherwise say it is unviewed. A page that renders correctly shows nothing about whether the explanation is right or was understood.

To attach it to a PR, follow Core's `pr-context` and repeat its conclusion in the description.
