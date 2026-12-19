# Zenodo: one record per note

`zenodo_deposit.py` and the workflow `.github/workflows/zenodo.yml` put each note of this repository on Zenodo as its own record, with its own DOI and its own versions. The built-in GitHub integration of Zenodo makes one record for the whole repository, so releases of different notes would become versions of each other; that integration is therefore switched off for this repository.

How it works:

1. A note lives in `<archive>/<class>/<slug>/` and has a file `zenodo.json` there with its Zenodo metadata (title, creators with ORCID, description, keywords, licence).
2. A GitHub release with the tag `<archive>-<class>-<slug>-v<version>` starts the workflow. It zips that folder at the tag and sends the zip, and `note.pdf` if there is one, to Zenodo.
3. If the note has no record yet, a new one is made. Otherwise a new version of the note's record is made. The record is recognised by the keyword `wp-id:<archive>-<class>-<slug>`, or by the field `"record"` in `zenodo.json` for records that existed before.
4. The deposit is left as a **draft** on Zenodo. Open the link in the workflow summary, check it, and press Publish. Publishing cannot be undone. To publish automatically on every release, set the repository variable `ZENODO_AUTOPUBLISH` to `true`.

The workflow can also be started by hand (Actions → Zenodo deposit → Run workflow) for an existing tag.

Needs the repository secret `ZENODO_TOKEN`, a Zenodo personal access token with the scopes `deposit:write` and `deposit:actions`.

Local check without contacting Zenodo: `python3 tools/zenodo_deposit.py --tag <tag> --dry-run`.
