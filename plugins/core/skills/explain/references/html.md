# HTML explanations

Make a page when changing inputs, trying alternatives or navigating complexity materially helps answer the question. A static page can also carry a picture too dense for the conversation. Otherwise stay with text.

- Write one self-contained file. Put styles, scripts and images inline, so it opens from disk and inside a restricted viewer without network access.
- Put the explanation in the HTML itself. Scripts may rearrange, filter or step through it, but the main point, the evidence and every branch must be readable with scripts off. Use `<details>` where plain disclosure is enough.
- Name what is explained in visible text. For repository material add the repository and full commit, and link evidence to that commit.
- Use real names and values. Insert supplied text as text, never as markup.
- Make it work at phone width, by keyboard and in light and dark. Never let colour carry meaning alone.
- Mark inferences and simplifications next to the claims they affect.

Save it in a temporary directory unless the reader asks for a repository file. Open it in a browser with scripts on and off when one is available and look at the result. Otherwise say it is unviewed. A page that renders correctly shows nothing about whether the explanation is right or was understood.

To attach it to a PR, follow Core's `pr-context` and repeat its conclusion in the description.
