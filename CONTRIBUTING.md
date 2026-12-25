# Contributing

Help users replace paid workflows with genuinely open-source software. Quality is more important than list size.

1. Search `catalog.json` for duplicates and select an appropriate category.
2. Confirm the official source repository or upstream project, and verify the exact software license from a current upstream license file, official documentation or repository license metadata. If the repo is archived, source-available only, or the license is unclear, do not list it without clarification from maintainers.
3. Identify a realistic paid workflow, supported platform, and practical limitation. Distinguish software from cloud hosting, APIs, content rights, enterprise modules or model-weight licenses. For mixed-license projects, label `open-core` and identify the open edition explicitly. Never suggest bypassing payment, DRM, credentials, or website protections.
4. Add or update the entry in `catalog.json`, retaining all ten fields and the verification date (`YYYY-MM-DD`). Use official HTTPS links, no affiliate URLs. Write descriptions in your own words. The directory is not a product review or security audit.
5. Run `python scripts/catalog.py build` then `python scripts/catalog.py check`. Include changed JSON, generated CSV, and README in the same PR. Python 3.10+; no extra packages.
6. In your pull request describe what you verified, which URLs and license sections you checked, and any uncertainties. If AI helped you, review the evidence and disclose substantive AI assistance. Don't mass-submit unreviewed alternatives.

## Maintenance

Review links that move, license changes, archived upstream projects, and launch/installation claims. Remove entries when their open edition disappears or their license becomes incompatible; do not substitute an old vulnerable version simply because it used an open license. Report cost or feature claims that have changed.

By submitting original catalog text and helper code, you agree to the repository's MIT license. Upstream software, names, and marks keep their own terms.

## Developer resource hub

The application catalog remains distinct from hosted services and APIs. For the
resource hub, edit the appropriate CSV under `resources/` and regenerate
`resources/README.md` using `python scripts/resources.py build`. Run both
`python scripts/catalog.py check` and `python scripts/resources.py check`.
For provider-confirmed free plans link the provider's own current pricing page;
otherwise mark the resource upstream-listed. Do not claim an API is free,
working, or keyless based solely on the snapshot. Respect upstream licenses and
record individual auth corrections with provider evidence, original value and check date in resources/api-auth-checks.json, and keep the attribution and pinned commit in `resources/THIRD_PARTY_NOTICES.md`.
Do not automatically probe all APIs, submit sensitive data, or run any tools
linked in the directory. A working API response is not a license or permission
to use its data.
