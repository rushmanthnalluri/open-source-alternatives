# Open Source Alternatives

### Own your tools. Spend less. Keep your options open.

**132 alternatives across 17 domains** • Community editions and upstream software • License evidence per entry

A community-maintained starting point for replacing expensive software and subscriptions with open-source tools. This directory maps **jobs you need to do**, not promises of identical features. It does not contain cracked apps, license keys, pirated content, or subscription bypasses.

[Search live catalog](https://rushmanthnalluri.github.io/open-source-alternatives/) · [Browse apps](#browse-by-domain) · [Developer resource hub](resources/README.md) · [JSON](catalog.json) · [CSV](catalog.csv) · [Contribute](CONTRIBUTING.md)

## Developer resource hub

The application catalog is only one part of this project. Browse the [expanded resource hub](resources/README.md) for free-tier developer services, an attributed public API snapshot with authentication/HTTPS/CORS metadata, and curated references for open datasets, learning, self-hosting and agent integrations.

- [Free services](resources/free-services.csv): hosted developer plans may be proprietary; check current terms and costs.
- [Public APIs](resources/public-apis.csv): source-reported metadata with [selected provider auth checks](resources/api-auth-checks.json); not verified live or guaranteed free.
- [Other directories](resources/directories.csv) and [upstream license notes](resources/THIRD_PARTY_NOTICES.md).
- [Search the catalog in your browser](https://rushmanthnalluri.github.io/open-source-alternatives/) (no sign-in).
- Unified offline search: `python scripts/resources.py search open-meteo --kind api --category weather --no-auth`.

## Start here: five practical switches

- Microsoft Office → **LibreOffice** for local documents and spreadsheets.
- Adobe Photoshop → **GIMP** or **Krita** for image editing or illustration.
- ChatGPT/Claude-style chat → **LibreChat**, connected to a compatible local model or an API; the model is a separate cost and license.
- Google Drive-style self-hosted file sync → **Nextcloud**; storage and backups need planning.
- 1Password-style local vault → **KeePassXC**; secure vault backups and sync are your responsibility.

## What the labels mean

- **Project:** a repository or documented project with an identified open-source software license. Dependencies, branding, binaries and hosted services may have other terms.
- **Open core:** only the explicitly open-source edition or components are included. Commercial extensions, managed service, and enterprise features may be separate.
- **License evidence:** click the displayed license to inspect upstream repository metadata, a license file, or official licensing documentation. Review the exact version and distribution before commercial use. The catalog is not legal advice.
- **Cost:** open source does not guarantee free hosting, compute, model weights, content, storage, support or optional mobile apps. Back up your data before migrating.
- **Verification:** initial evidence checked on 2026-12-25 using GitHub public repository metadata and official project sources. Software was not installed or benchmarked; platforms are indicative. GitHub-detected license IDs are shorthand, not full SPDX license expressions for all files. This is a growing list, not an exhaustive inventory.

## Browse by domain

- [Accessibility & input](#accessibility--input) (5)
- [AI & LLMs](#ai--llms) (8)
- [Cloud & storage](#cloud--storage) (8)
- [Communication](#communication) (6)
- [Data & analytics](#data--analytics) (8)
- [Design & graphics](#design--graphics) (10)
- [Developer tools](#developer-tools) (13)
- [Education & science](#education--science) (7)
- [Media & reading](#media--reading) (7)
- [Mobile & desktop utilities](#mobile--desktop-utilities) (1)
- [Office & notes](#office--notes) (10)
- [Operating systems & browsers](#operating-systems--browsers) (2)
- [Personal & utilities](#personal--utilities) (11)
- [Project & business](#project--business) (11)
- [Security & privacy](#security--privacy) (8)
- [Video & audio](#video--audio) (10)
- [Web publishing](#web-publishing) (7)

## Accessibility & input

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Paid text-to-speech engine | [eSpeak NG](https://github.com/espeak-ng/espeak-ng) | [GPL-3.0](https://github.com/espeak-ng/espeak-ng) · project | Desktop / CLI | Synthetic voices; not equivalent to all commercial voices. |
| Paid screen reader | [NVDA](https://github.com/nvaccess/nvda) | [GPL-2.0-or-later (modified)](https://github.com/nvaccess/nvda) · project | Windows | Windows only; app accessibility and voices vary. |
| Paid screen reader | [Orca](https://github.com/GNOME/orca) | [LGPL-2.1](https://github.com/GNOME/orca) · project | Linux | Linux desktop screen reader; assistive support varies by app. |
| Paid offline speech recognition | [Vosk API](https://github.com/alphacep/vosk-api) | [Apache-2.0](https://github.com/alphacep/vosk-api) · project | SDK / local | Model licensing and language support vary; not a complete assistant. |
| Paid dictation software | [Whisper](https://github.com/openai/whisper) | [MIT](https://github.com/openai/whisper) · project | CLI / local | Model execution requires compute; not a complete dictation app. |

## AI & LLMs

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| GitHub Copilot / Cursor agent | [Aider](https://github.com/Aider-AI/aider) | [Apache-2.0](https://github.com/Aider-AI/aider) · project | CLI | Needs a supported local or paid model; review all changes. |
| AI document search | [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | [MIT](https://github.com/Mintplex-Labs/anything-llm) · project | Desktop / self-host | Embedding and inference costs depend on chosen provider. |
| GitHub Copilot / Cursor agent | [Cline](https://github.com/cline/cline) | [Apache-2.0](https://github.com/cline/cline) · project | VS Code | Model API and compute costs separate; tool permissions matter. |
| Paid generation API | [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | [GPL-3.0](https://github.com/Comfy-Org/ComfyUI) · project | Desktop / self-host | Model licenses and GPU requirements are separate. |
| GitHub Copilot / Cursor agent | [Continue](https://github.com/continuedev/continue) | [Apache-2.0](https://github.com/continuedev/continue) · project | VS Code / JetBrains | Local or external model required; not identical to Copilot. |
| ChatGPT / Claude chat | [LibreChat](https://github.com/LibreChat-AI/LibreChat) | [MIT](https://github.com/LibreChat-AI/LibreChat) · project | Self-host / browser | Hosted model APIs may cost money; local models require hardware. |
| Paid local inference API | [llama.cpp](https://github.com/ggml-org/llama.cpp) | [MIT](https://github.com/ggml-org/llama.cpp) · project | Windows / macOS / Linux | Model weights are separate; quality depends on model and quantization. |
| LM Studio local model runner | [Ollama](https://github.com/ollama/ollama) | [MIT](https://github.com/ollama/ollama) · project | Windows / macOS / Linux | Model weights have separate licenses; RAM and GPU affect speed. |

## Cloud & storage

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Paid backup software | [BorgBackup](https://github.com/borgbackup/borg) | [BSD-3-Clause](https://github.com/borgbackup/borg/blob/master/README.rst) · project | CLI | Backup repository storage separate; verify platform support. |
| Google Photos / iCloud Photos | [Immich](https://github.com/immich-app/immich) | [AGPL-3.0](https://github.com/immich-app/immich) · project | Self-host / mobile | Storage, electricity and independent backups still cost; optional paid project support may be available. |
| Google Drive / Dropbox | [Nextcloud Server](https://github.com/nextcloud/server) | [AGPL-3.0](https://github.com/nextcloud/server) · project | Self-host / web / apps | Storage, backups and admin time still cost. |
| Google Photos | [PhotoPrism](https://github.com/photoprism/photoprism) | [AGPL-3.0 (community)](https://www.photoprism.app/editions/) · open-core | Self-host / browser | Community and commercial features differ; storage separate. |
| Paid digital asset library | [Piwigo](https://github.com/Piwigo/Piwigo) | [GPL-2.0](https://github.com/Piwigo/Piwigo) · project | Self-host / browser | Storage and web hosting required. |
| Paid cloud file transfer | [rclone](https://github.com/rclone/rclone) | [MIT](https://github.com/rclone/rclone) · project | CLI | Requires a destination; provider charges still apply. |
| Paid backup software | [restic](https://github.com/restic/restic) | [BSD-2-Clause](https://github.com/restic/restic) · project | CLI | Choose a separate backup destination and test restores. |
| Google Drive / Dropbox | [Syncthing](https://github.com/syncthing/syncthing) | [MPL-2.0](https://github.com/syncthing/syncthing) · project | Desktop / server | Peer sync is not cloud backup by itself. |

## Communication

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Zoom / virtual classroom | [BigBlueButton](https://github.com/bigbluebutton/bigbluebutton) | [LGPL-3.0](https://github.com/bigbluebutton/bigbluebutton) · project | Self-host / browser | Server sizing and administration required. |
| Slack / Discord messaging | [Element Web](https://github.com/element-hq/element-web) | [AGPL-3.0](https://github.com/element-hq/element-web) · project | Browser / apps | Matrix server required; check server policies. |
| Zoom / Google Meet | [Jitsi Meet](https://github.com/jitsi/jitsi-meet) | [Apache-2.0](https://github.com/jitsi/jitsi-meet) · project | Self-host / browser | Bandwidth, server capacity and hosting costs remain. |
| Paid newsletter platform | [listmonk](https://github.com/knadh/listmonk) | [AGPL-3.0](https://github.com/knadh/listmonk) · project | Self-host / browser | SMTP delivery and compliance are separate. |
| Slack / Teams | [Mattermost Team Edition](https://github.com/mattermost/mattermost) | [MIT (official Team Edition binaries)](https://github.com/mattermost/mattermost/blob/master/docs/main/product-overview/editions-and-offerings.mdx) · open-core | Self-host / browser / apps | Official Team Edition binary uses MIT; source terms vary by component, including AGPL and commercial. Check source license before rebuilding. |
| Slack / Teams | [Zulip](https://github.com/zulip/zulip) | [Apache-2.0](https://github.com/zulip/zulip) · project | Self-host / browser / apps | Hosting and admin; threading differs from Slack. |

## Data & analytics

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Tableau / Power BI dashboards | [Apache Superset](https://github.com/apache/superset) | [Apache-2.0](https://github.com/apache/superset) · project | Self-host / browser | Data sources and server administration separate. |
| MATLAB numerical computing | [GNU Octave](https://github.com/gnu-octave/octave) | [GPL-3.0](https://github.com/gnu-octave/octave) · project | Desktop / CLI | MATLAB toolboxes and scripts may need porting. |
| Datadog dashboards | [Grafana OSS](https://github.com/grafana/grafana) | [AGPL-3.0](https://github.com/grafana/grafana) · open-core | Self-host / browser | Data collection and infrastructure cost separately. |
| Google Analytics | [Matomo](https://github.com/matomo-org/matomo) | [GPL-3.0](https://github.com/matomo-org/matomo) · project | Self-host / browser | Hosting and premium plugins separate. |
| Tableau / Power BI dashboards | [Metabase](https://github.com/metabase/metabase) | [AGPL-3.0 (community)](https://github.com/metabase/metabase/blob/master/LICENSE.txt) · open-core | Self-host / browser | Community analytics; commercial embedding and features separate. |
| Excel data cleaning | [OpenRefine](https://github.com/OpenRefine/OpenRefine) | [BSD-3-Clause](https://github.com/OpenRefine/OpenRefine) · project | Desktop / browser | Not a full spreadsheet application. |
| Datadog metrics | [Prometheus](https://github.com/prometheus/prometheus) | [Apache-2.0](https://github.com/prometheus/prometheus) · project | Self-host | Storage retention and operation remain costs. |
| Google Analytics / paid web analytics | [Umami](https://github.com/umami-software/umami) | [MIT](https://github.com/umami-software/umami) · project | Self-host / browser | Does not reproduce all Google Analytics features; server required. |

## Design & graphics

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Autodesk Maya / Cinema 4D | [Blender](https://projects.blender.org/blender/blender) | [GPL-2.0-or-later](https://www.blender.org/about/license/) · project | Desktop | Different rendering and plugin ecosystem. |
| Adobe Lightroom | [Darktable](https://github.com/darktable-org/darktable) | [GPL-3.0](https://github.com/darktable-org/darktable) · project | Desktop | RAW workflows and supported cameras may differ. |
| AutoCAD / Fusion 360 | [FreeCAD](https://github.com/FreeCAD/FreeCAD) | [LGPL-2.1](https://github.com/FreeCAD/FreeCAD) · project | Desktop | Complex CAD interchange and CAM workflows differ. |
| Adobe Photoshop | [GIMP](https://gitlab.gnome.org/GNOME/gimp) | [GPL-3.0](https://docs.gimp.org/3.0/en/introduction.html) · project | Desktop | Photoshop plugins and complex PSD features may differ. |
| Adobe Illustrator | [Inkscape](https://gitlab.com/inkscape/inkscape) | [GPL (see source)](https://inkscape.org/develop/getting-started/) · project | Desktop | Advanced Illustrator-specific effects may not transfer. |
| Adobe Photoshop painting | [Krita](https://github.com/KDE/krita) | [GPL-3.0](https://github.com/KDE/krita) · project | Desktop | Painting-oriented, not identical photo editing workflow. |
| AutoCAD 2D | [LibreCAD](https://github.com/LibreCAD/LibreCAD) | [GPL-2.0](https://docs.librecad.org/en/latest/appx/licenses.html) · project | Desktop | 2D drafting; not a full 3D CAD replacement. |
| Figma | [Penpot](https://github.com/penpot/penpot) | [MPL-2.0](https://github.com/penpot/penpot) · project | Self-host / browser | Migrating design libraries and collaboration may require work. |
| Adobe Lightroom | [RawTherapee](https://github.com/RawTherapee/RawTherapee) | [GPL-3.0](https://github.com/RawTherapee/RawTherapee) · project | Desktop | Photo development, not cloud collection management. |
| Adobe InDesign | [Scribus](https://github.com/scribusproject/scribus) | [GPL-2.0-or-later](https://github.com/scribusproject/scribus/blob/master/COPYING) · project | Desktop | Fonts and complex print layouts need checking. |

## Developer tools

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Postman | [Bruno](https://github.com/usebruno/bruno) | [MIT](https://github.com/usebruno/bruno) · open-core | Desktop | Paid editions have extra features; local collection workflow differs. |
| GitHub Codespaces | [code-server](https://github.com/coder/code-server) | [MIT](https://github.com/coder/code-server) · project | Self-host / browser | Hosting and secure remote access are your responsibility. |
| Heroku / Vercel deployment | [Coolify](https://github.com/coollabsio/coolify) | [Apache-2.0](https://github.com/coollabsio/coolify) · project | Self-host | Pay for infrastructure; not equivalent to global CDN. |
| TablePlus / DataGrip | [DBeaver Community](https://github.com/dbeaver/dbeaver) | [Apache-2.0](https://github.com/dbeaver/dbeaver) · open-core | Desktop | Enterprise database support and features differ. |
| GitHub / Bitbucket hosting | [Forgejo](https://codeberg.org/forgejo/forgejo) | [GPL-3.0-or-later](https://forgejo.org/faq/) · project | Self-host | Self-hosting, backups and CI runners require infrastructure and maintenance. |
| GitKraken | [Git Cola](https://github.com/git-cola/git-cola) | [GPL-2.0](https://github.com/git-cola/git-cola) · project | Desktop | Different GUI and integrations. |
| GitHub / Bitbucket hosting | [Gitea](https://github.com/go-gitea/gitea) | [MIT](https://github.com/go-gitea/gitea) · project | Self-host | Own hosting and CI runners required. |
| Postman | [Hoppscotch](https://github.com/hoppscotch/hoppscotch) | [MIT](https://github.com/hoppscotch/hoppscotch) · open-core | Browser / self-host | Enterprise or cloud collaboration may be paid. |
| Docker Desktop | [Podman](https://github.com/podman-container-tools/podman) | [Apache-2.0](https://github.com/podman-container-tools/podman) · project | CLI / desktop | VM or compatibility setup may be needed on non-Linux systems. |
| Docker Desktop GUI | [Podman Desktop](https://github.com/podman-desktop/podman-desktop) | [Apache-2.0](https://github.com/podman-desktop/podman-desktop) · project | Desktop | Docker-specific workflows may need adjustment. |
| Paid IDE / editor | [VSCodium](https://github.com/VSCodium/vscodium) | [MIT](https://github.com/VSCodium/vscodium) · project | Desktop | Some Microsoft's marketplace extensions are unavailable. |
| GitHub Actions / hosted CI | [Woodpecker CI](https://github.com/woodpecker-ci/woodpecker) | [Apache-2.0](https://github.com/woodpecker-ci/woodpecker) · project | Self-host | Requires a server and worker agents. |
| Paid IDE / editor | [Zed](https://github.com/zed-industries/zed) | [GPL-3.0 (editor source)](https://zed.dev/software-overview) · open-core | Desktop | GPL editor source; official binary and AI services have separate terms. |

## Education & science

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Quizlet flashcards | [Anki](https://github.com/ankitects/anki) | [AGPL-3.0-or-later](https://github.com/ankitects/anki/blob/main/LICENSE) · project | Desktop | The computer edition is free; AnkiMobile for iOS is paid, and AnkiDroid is a separate Android project. |
| Quizlet flashcards | [AnkiDroid](https://github.com/ankidroid/Anki-Android) | [GPL-3.0](https://github.com/ankidroid/Anki-Android/blob/main/README.md) · project | Android | Separate Android port; some sync and deck services have their own terms. |
| MATLAB notebooks / hosted notebooks | [JupyterLab](https://github.com/jupyterlab/jupyterlab) | [BSD-3-Clause](https://github.com/jupyterlab/jupyterlab) · project | Browser / local | Requires own compute and kernel environment. |
| Paid circuit simulation | [KiCad](https://github.com/KiCad/kicad-source-mirror) | [GPL-3.0](https://github.com/KiCad/kicad-source-mirror) · project | Desktop | PCB design and schematic workflows differ; source mirror. |
| Paid LMS | [Moodle](https://github.com/moodle/moodle) | [GPL-3.0](https://github.com/moodle/moodle) · project | Self-host / browser | Hosting and setup required; enterprise support separate. |
| ArcGIS | [QGIS](https://github.com/qgis/QGIS) | [GPL-2.0](https://github.com/qgis/QGIS) · project | Desktop | GIS data licensing and proprietary workflows differ. |
| EndNote | [Zotero](https://github.com/zotero/zotero) | [AGPL-3.0](https://github.com/zotero/zotero-docs/blob/main/content/licensing.md) · project | Desktop / browser connector | Optional file sync storage may be paid. |

## Media & reading

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Paid podcast manager | [AntennaPod](https://github.com/AntennaPod/AntennaPod) | [GPL-3.0](https://github.com/AntennaPod/AntennaPod) · project | Android | Open podcast feeds; paid feeds require valid access. |
| Audible audiobook library management | [Audiobookshelf](https://github.com/audiobookshelf/audiobookshelf) | [GPL-3.0](https://github.com/audiobookshelf/audiobookshelf) · project | Self-host / apps | Requires legally owned audiobook files; no paid catalog included. |
| Paid e-book manager | [Calibre](https://github.com/kovidgoyal/calibre) | [GPL-3.0](https://github.com/kovidgoyal/calibre) · project | Desktop | Manage authorized files; no content subscription or DRM circumvention. |
| Feedly | [FreshRSS](https://github.com/FreshRSS/FreshRSS) | [AGPL-3.0](https://github.com/FreshRSS/FreshRSS) · project | Self-host / browser | Needs RSS feeds and hosting; no restricted content bypass. |
| Plex media server paid features | [Jellyfin](https://github.com/jellyfin/jellyfin) | [GPL-2.0](https://github.com/jellyfin/jellyfin) · project | Self-host / apps | Personal media only; no Netflix/Spotify catalog or rights included. |
| Spotify personal music player | [Navidrome](https://github.com/navidrome/navidrome) | [GPL-3.0](https://github.com/navidrome/navidrome) · project | Self-host / browser | Requires your own licensed media; no streaming catalog access. |
| Pocket / paid read-it-later | [Wallabag](https://github.com/wallabag/wallabag) | [MIT](https://github.com/wallabag/wallabag) · project | Self-host / apps | Server required; respects access to source articles. |

## Mobile & desktop utilities

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Paid file manager | [Files](https://github.com/files-community/Files) | [MIT](https://github.com/files-community/Files) · project | Windows | Store build may offer paid support; source code available. |

## Office & notes

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Notion | [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | [AGPL-3.0](https://github.com/AppFlowy-IO/AppFlowy) · open-core | Desktop / mobile / self-host | Community and cloud features differ. |
| Microsoft Visio / Lucidchart | [draw.io](https://github.com/jgraph/drawio) | [Apache-2.0](https://github.com/jgraph/drawio) · project | Browser / desktop | Integrations and collaborative workflows differ. |
| Miro whiteboards | [Excalidraw](https://github.com/excalidraw/excalidraw) | [MIT](https://github.com/excalidraw/excalidraw) · project | Browser / self-host | Hosted collaboration may be separate. |
| Notion / Evernote | [Joplin](https://github.com/laurent22/joplin) | [AGPL-3.0](https://joplinapp.org/news/20221221-agpl/) · project | Desktop / mobile | Sync storage or hosting may cost; different collaboration features. |
| Microsoft Office | [LibreOffice](https://github.com/LibreOffice/core) | [GPL-3.0](https://github.com/LibreOffice/core) · project | Desktop | Complex Office files and macros may differ; source mirror. |
| Notion / Evernote | [Logseq](https://github.com/logseq/logseq) | [AGPL-3.0](https://github.com/logseq/logseq) · project | Desktop / mobile | Outline-based workflow rather than full Notion parity. |
| Paid PDF reader and annotator | [Okular](https://invent.kde.org/graphics/okular) | [GPL-2.0-or-later](https://apps.kde.org/okular/) · project | Desktop | Not a full Acrobat Pro form or editing replacement. |
| Microsoft Office online | [ONLYOFFICE Docs Community](https://github.com/ONLYOFFICE/DocumentServer) | [AGPL-3.0](https://github.com/ONLYOFFICE/DocumentServer) · open-core | Self-host / browser | Community edition has product limits; enterprise features separate. |
| Adobe Acrobat PDF utilities | [Stirling PDF](https://github.com/Stirling-Tools/Stirling-PDF) | [MIT (community core)](https://github.com/Stirling-Tools/Stirling-PDF/blob/main/LICENSE) · open-core | Self-host / browser | MIT community core only; some editor, engine and SaaS folders have separate proprietary terms. |
| Paid Markdown editor | [Zettlr](https://github.com/Zettlr/Zettlr) | [GPL-3.0](https://github.com/Zettlr/Zettlr) · project | Desktop | Markdown-centric; not a word processor with identical layout. |

## Operating systems & browsers

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Commercial desktop OS | [Linux (kernel; choose a distribution)](https://github.com/torvalds/linux) | [GPL-2.0-only WITH Linux-syscall-note](https://docs.kernel.org/process/license-rules.html) · project | Linux | Kernel alone is not a desktop OS. Choose a distribution and verify device drivers and app compatibility. |
| Commercial browser-based remote workspace | [Xpra](https://github.com/Xpra-org/xpra) | [GPL-2.0](https://github.com/Xpra-org/xpra) · project | Desktop / server | Remote app streaming; own network and host required. |

## Personal & utilities

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| YNAB / personal budgeting | [Actual Budget](https://github.com/actualbudget/actual) | [MIT](https://github.com/actualbudget/actual) · project | Self-host / browser | Bank sync may have service charges; not investment advice. |
| Paid remote desktop gateway | [Apache Guacamole](https://github.com/apache/guacamole-client) | [Apache-2.0](https://github.com/apache/guacamole-client) · project | Self-host / browser | Requires a server and secure setup; not automatic remote access rights. |
| Paid clipboard manager | [CopyQ](https://github.com/hluk/CopyQ) | [GPL-3.0](https://github.com/hluk/CopyQ) · project | Desktop | Be cautious with sensitive clipboard content. |
| Mint / finance tracking | [Firefly III](https://github.com/firefly-iii/firefly-iii) | [AGPL-3.0](https://github.com/firefly-iii/firefly-iii) · project | Self-host / browser | Import and hosting required; no automatic guaranteed bank coverage. |
| Paid screenshot tool | [Flameshot](https://github.com/flameshot-org/flameshot) | [GPL-3.0](https://github.com/flameshot-org/flameshot) · project | Desktop | Basic annotation; no hosted collaboration included. |
| Paid inventory / home recipe app | [Grocy](https://github.com/grocy/grocy) | [MIT](https://github.com/grocy/grocy) · project | Self-host / browser | Manual inventory maintenance and hosting. |
| Paid smart home hub software | [Home Assistant Core](https://github.com/home-assistant/core) | [Apache-2.0](https://github.com/home-assistant/core) · project | Self-host | Devices, electricity, network and optional cloud subscription separate. |
| Paid recipe manager | [Mealie](https://github.com/mealie-recipes/mealie) | [AGPL-3.0](https://github.com/mealie-recipes/mealie) · project | Self-host / browser | Hosting; import sites may differ. |
| WinZip / WinRAR archive utility | [PeaZip](https://github.com/peazip/PeaZip) | [LGPL-3.0](https://github.com/peazip/PeaZip) · project | Desktop | Format support varies; not all proprietary features. |
| TeamViewer / AnyDesk | [RustDesk](https://github.com/rustdesk/rustdesk) | [AGPL-3.0](https://github.com/rustdesk/rustdesk) · project | Desktop / mobile / self-host | Server or relay costs; use only with authorized devices. |
| Paid screenshot and workflow tool | [ShareX](https://github.com/ShareX/ShareX) | [GPL-3.0](https://github.com/ShareX/ShareX) · project | Windows | Uploaded files use separately configured services. |

## Project & business

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Zapier / Make | [Activepieces](https://github.com/activepieces/activepieces) | [MIT (community)](https://github.com/activepieces/activepieces/blob/main/docs/about/license.mdx) · open-core | Self-host / browser | Open-source community core only; paid enterprise and connector APIs separate. |
| Airtable | [Baserow](https://github.com/baserow/baserow) | [MIT (community)](https://github.com/baserow/baserow/blob/develop/LICENSE) · open-core | Self-host / browser | Community edition; hosted/advanced features may be paid. |
| Zendesk / Intercom | [Chatwoot](https://github.com/chatwoot/chatwoot) | [MIT (community)](https://github.com/chatwoot/chatwoot/blob/develop/LICENSE) · open-core | Self-host / browser | Hosting and commercial features may cost; community code only. |
| DocuSign | [Documenso](https://github.com/documenso/documenso) | [AGPL-3.0](https://github.com/documenso/documenso) · project | Self-host / browser | Signing workflow and applicable legal requirements must be evaluated. |
| SAP / NetSuite | [ERPNext](https://github.com/frappe/erpnext) | [GPL-3.0](https://github.com/frappe/erpnext) · project | Self-host / browser | Deployment, implementation and support can cost. |
| Salesforce CRM | [EspoCRM](https://github.com/espocrm/espocrm) | [AGPL-3.0](https://github.com/espocrm/espocrm) · project | Self-host / browser | Paid extensions and hosting may be required. |
| Trello | [Kanboard](https://github.com/kanboard/kanboard) | [MIT](https://github.com/kanboard/kanboard) · project | Self-host / browser | Simpler Kanban; hosting and notifications setup. |
| Asana / Monday / MS Project | [OpenProject](https://github.com/opf/openproject) | [GPL-3.0](https://github.com/opf/openproject) · open-core | Self-host / browser | Community edition does not include every enterprise feature. |
| Jira / Linear | [Plane](https://github.com/makeplane/plane) | [AGPL-3.0](https://github.com/makeplane/plane) · open-core | Self-host / browser | Community feature set differs from commercial editions. |
| Trello | [Wekan](https://github.com/wekan/wekan) | [MIT](https://github.com/wekan/wekan) · project | Self-host / browser | Own hosting and maintenance. |
| Shopify storefront | [WooCommerce](https://github.com/woocommerce/woocommerce) | [GPL-2.0](https://github.com/woocommerce/woocommerce) · project | Self-host / browser | WordPress hosting, payment processing and extensions cost separately. |

## Security & privacy

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Paid DNS filtering | [AdGuard Home](https://github.com/AdguardTeam/AdGuardHome) | [GPL-3.0](https://github.com/AdguardTeam/AdGuardHome) · project | Self-host | Own DNS setup; not a complete VPN or endpoint security suite. |
| 1Password / LastPass | [Bitwarden clients](https://github.com/bitwarden/clients) | [GPL-3.0 (open-source portions)](https://github.com/bitwarden/clients/blob/main/LICENSE.txt) · open-core | Desktop / browser / CLI | Only GPL portions are counted; mobile apps are separate repositories and server, hosted service and premium features have separate terms. |
| Paid encrypted file tools | [Cryptomator](https://github.com/cryptomator/cryptomator) | [GPL-3.0](https://github.com/cryptomator/cryptomator) · project | Desktop / mobile | Some mobile builds/support are paid; cloud storage separate. |
| Paid VPN / device network | [Headscale](https://github.com/juanfont/headscale) | [BSD-3-Clause](https://github.com/juanfont/headscale) · project | Self-host | Self-hosted control server for compatible clients; relay/network costs separate. |
| 1Password / LastPass | [KeePassXC](https://github.com/keepassxreboot/keepassxc) | [GPL-2.0 OR GPL-3.0](https://github.com/keepassxreboot/keepassxc/blob/develop/README.md) · project | Desktop | Local vault; backup and sync are your responsibility. |
| Paid DNS filtering | [Pi-hole](https://github.com/pi-hole/pi-hole) | [EUPL (see source)](https://github.com/pi-hole/pi-hole/blob/master/LICENSE) · project | Self-host | Own DNS setup; does not block every ad. |
| Paid ad blocker | [uBlock Origin](https://github.com/gorhill/uBlock) | [GPL-3.0](https://github.com/gorhill/uBlock) · project | Browser extension | Browser extension support varies; use official store. |
| Paid VPN | [WireGuard tools](https://github.com/WireGuard/wireguard-tools) | [GPL-2.0](https://github.com/WireGuard/wireguard-tools) · project | CLI / server | Requires a trusted endpoint; not a commercial VPN location network. |

## Video & audio

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Adobe Audition | [Audacity](https://github.com/audacity/audacity) | [GPL-2.0-or-later](https://manual.audacityteam.org/man/license.html) · project | Desktop | Some professional plugin workflows differ. |
| Paid media converter | [HandBrake](https://github.com/HandBrake/HandBrake) | [GPL-2.0](https://github.com/HandBrake/HandBrake/blob/master/LICENSE) · project | Desktop | Transcoding, not a full media editor. |
| Adobe Premiere Pro | [Kdenlive](https://github.com/KDE/kdenlive) | [GPL-3.0](https://github.com/KDE/kdenlive) · project | Desktop | Advanced effects and project interchange may differ. |
| FL Studio / Ableton Live | [LMMS](https://github.com/LMMS/lmms) | [GPL-2.0](https://github.com/LMMS/lmms) · project | Desktop | Plugin and live recording workflows differ. |
| Paid music tagging | [MusicBrainz Picard](https://github.com/metabrainz/picard) | [GPL-2.0](https://github.com/metabrainz/picard) · project | Desktop | Metadata matching, not a streaming catalog. |
| Adobe After Effects compositing | [Natron](https://github.com/NatronGitHub/Natron) | [GPL-2.0](https://github.com/NatronGitHub/Natron) · project | Desktop | Node-based compositing; check plugin compatibility. |
| Paid recording / streaming studio | [OBS Studio](https://github.com/obsproject/obs-studio) | [GPL-2.0](https://github.com/obsproject/obs-studio) · project | Desktop | Streaming platform and bandwidth costs separate. |
| Adobe Premiere Pro | [OpenShot](https://github.com/OpenShot/openshot-qt) | [GPL-3.0-or-later](https://github.com/OpenShot/openshot-qt/blob/develop/README.md) · project | Desktop | Simpler timeline editing; less suitable for complex projects. |
| Adobe Premiere Pro | [Shotcut](https://github.com/mltframework/shotcut) | [GPL-3.0](https://github.com/mltframework/shotcut) · project | Desktop | Different effects and collaboration workflow. |
| Paid video player | [VLC](https://github.com/videolan/vlc) | [GPL-2.0](https://github.com/videolan/vlc) · project | Desktop / mobile | Plays authorized media; not a content subscription. |

## Web publishing

| Paid product / workflow | Open-source option | License & scope | Platform | Important difference |
| --- | --- | --- | --- | --- |
| Paid documentation wiki | [BookStack](https://github.com/BookStackApp/BookStack) | [MIT](https://github.com/BookStackApp/BookStack) · project | Self-host / browser | Hosting and administration required. |
| Paid documentation platform | [Docusaurus](https://github.com/meta/docusaurus) | [MIT](https://github.com/meta/docusaurus/blob/main/LICENSE) · project | Static site / CLI | Hosting and search infrastructure separate. |
| Medium / Substack publishing | [Ghost](https://github.com/TryGhost/Ghost) | [MIT](https://github.com/TryGhost/Ghost) · project | Self-host / browser | Hosting and email delivery cost; commercial hosted option separate. |
| Paid static site builder | [Hugo](https://github.com/gohugoio/hugo) | [Apache-2.0](https://github.com/gohugoio/hugo) · project | CLI | Hosting and commercial templates separate. |
| Paid headless CMS | [Strapi](https://github.com/strapi/strapi) | [MIT (community)](https://github.com/strapi/strapi/blob/develop/LICENSE) · open-core | Self-host / browser | Community core only; enterprise features and hosting separate. |
| Paid documentation wiki | [Wiki.js](https://github.com/requarks/wiki) | [AGPL-3.0](https://github.com/requarks/wiki) · project | Self-host / browser | Requires infrastructure; different permissions and integrations. |
| Wix / Squarespace | [WordPress](https://github.com/WordPress/WordPress) | [GPL-2.0-or-later](https://wordpress.org/about/license/) · project | Self-host / browser | Hosting, themes and plugins may cost; not WordPress.com subscription. |

## Search offline

```sh
python scripts/catalog.py search "photoshop"
python scripts/catalog.py search "AI" --category "AI & LLMs"
python scripts/catalog.py check
```

The authoritative data is `catalog.json`. Run `python scripts/catalog.py build` to regenerate the README and CSV. No external dependencies are required.

## Contributing and maintenance

PRs that add useful, legally licensed software or correct stale facts are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Do not submit paid-service bypasses, referral links, duplicate entries, unsupported claims or apps with only source-available/noncommercial licenses. Open-source software can still have security bugs: download from upstream and review permissions.

The original directory content and helper code are licensed under [MIT](LICENSE); listed projects keep their own licenses, rights and trademarks. No endorsement or affiliation is implied.
