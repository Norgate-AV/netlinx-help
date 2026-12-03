# NetLinx Help

A web-based version of the NetLinx Language Help reference.

## Run locally

Install [uv](https://docs.astral.sh/uv/), then run:

```sh
uv sync --locked
uv run mkdocs serve
```

Open the address printed by MkDocs. To check the site without publishing:

```sh
uv run mkdocs build --strict
```

The local NetLinx Pygments lexer is installed by `uv sync`. Use `netlinx` as
the language on NetLinx code fences to enable syntax highlighting.

The navigation follows the table of contents in `assets/NetLinx-Keywords.chm`.
The original help reference identifies its last update as 25 October 2016.
`assets/Standard_NetLinx_API.chm` is a separate reference and is not included in
this site.

## LICENSE

[MIT](./LICENSE)
