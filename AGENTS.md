# Release versioning

For each user-facing website release, increment the visible semantic version in #site-build-version in the affected entry HTML (index.html or boekhouding/index.html) and update its date/time (Europe/Amsterdam). Bump the version also for external JS/CSS changes. Routine data-only updates do not need an application version bump; use data freshness indicators separately. The automatic inline-code fingerprint is supplemental. Keep the release version embedded in the delivered page, not fetched from the latest branch.
