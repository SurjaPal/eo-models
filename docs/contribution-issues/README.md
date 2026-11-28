# Independent contribution issue drafts

These 15 Markdown files are complete reviewable issue bodies. manifest.json records stable
identity markers, titles, assigned directories, labels and thematic milestones. published.json
records actual remotely verified issue numbers/URLs after publication. No URL is guessed.

`python scripts/publish_contribution_issues.py` validates drafts and displays a dry-run plan.
`python scripts/publish_contribution_issues.py --publish` verifies authentication/repository
access/issues, reads existing issues/labels/milestones, creates only missing objects, and
verifies each published issue. Stable identity marker/title/directory detection prevents
repeated publication; rerunning records existing issues instead of creating duplicates.
No contributors are assigned and no issues are closed. Existing ambiguous duplicates or
active legacy scopes require maintainer review rather than automatic closure.
