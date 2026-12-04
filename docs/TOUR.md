# Tour: Context Graph TACITUS upgrade

## Docs that should open without broken links

- `docs/docs/intro.md`
- `docs/docs/tutorials/first-context-graph-app.md`
- `docs/docs/tutorials/customizing-domain-ontology.md`

Relative tutorial links use the `.md` suffix so they resolve both in GitHub and in the Docusaurus source tree. Keep them that way.

## Verified local commands

From the repository root (no package publish):

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest -q tests/test_cli.py tests/test_config.py tests/test_ontology.py
nexus-conflict-graph --help
python3 scripts/check_docs_links.py
```

`scripts/check_docs_links.py` is a credential-free smoke check for the tutorial entry points and relative markdown links under `docs/docs/`.

## Local docs site (optional)

When Node deps are installed for the Docusaurus tree:

```sh
cd docs && npm install && npm run build
```

Prefer the install path already recorded in this repository (`npm` under `docs/`). Do not invent alternate package managers for the docs site. Do not publish the Python or npm packages from this historical fork.

This repository is a TACITUS-oriented upgrade/research surface around context graphs. Treat generated apps as reviewable scaffolds, not approved domain conclusions.
