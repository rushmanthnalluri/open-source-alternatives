# Developer resource hub

**2,938 listings**: 132 open-source alternatives, 83 service leads, 2,712 API records and 11 reference directories.

This is a discovery index, not a guarantee that each service remains free. Apps have license evidence; free-tier services may be proprietary or charge for exceeding limits; APIs are an attributed upstream snapshot, not independently tested. No API keys, paid accounts, credentials or network calls are needed to search.

## Browse

- [Open-source applications](../README.md#browse-by-domain) · [JSON](../catalog.json) · [CSV](../catalog.csv)
- [Developer services](free-services.csv) · [Public APIs](public-apis.csv) · [Reference directories](directories.csv) · [License notices and provenance](THIRD_PARTY_NOTICES.md)

## Search all resources locally

```sh
python scripts/resources.py search postgres
python scripts/resources.py search open-meteo --kind api --category weather --no-auth --limit 5
python scripts/resources.py search --kind service --category databases
python scripts/resources.py search "learning" --kind directory --json
python scripts/resources.py stats
python scripts/resources.py check
```

Python 3.10+. No packages or API keys. Search matches all words; API filters use source-reported values with documented auth corrections where available. Download CSV to use spreadsheet filters. Do not automatically execute listed endpoints, connect MCP servers, or send private data to them.

## Start without a subscription

- **Static personal portfolio or docs:** [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages). Read its commercial-use restrictions before deploying.
- **Prototype with a database:** [Supabase free plan](https://supabase.com/pricing); check project limits, idle behavior and backups. A local SQLite file is another option.
- **Learn and prototype AI:** search the model and notebook resources. Local inference avoids API bills but needs compatible hardware and separately licensed weights.
- **Build an API demo:** [Open-Meteo](https://open-meteo.com/en/pricing) documents a keyless noncommercial hosted forecast option with usage limits. Commercial hosted use requires a subscription. See the provider terms and attribution requirements before using it; other API metadata is source-reported unless individually documented.

## Service leads

A free option is upstream-listed unless marked provider-confirmed. Check pricing and overage before signing up; do not add billing details just to experiment.

### APIs & AI tools (6)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Google Colab](https://colab.research.google.com/) | Notebook environment | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check quota, model/data terms and metered charges. |
| [Hoppscotch](https://hoppscotch.io) | API testing workbench | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check quota, model/data terms and metered charges. |
| [huggingface.co](https://huggingface.co) | Model and dataset hub | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check quota, model/data terms and metered charges. |
| [Kaggle](https://www.kaggle.com/) | Notebooks and datasets | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check quota, model/data terms and metered charges. |
| [OpenRouter](https://openrouter.ai/models?q=free) | Model routing | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Free-model routing can change; inspect model and provider terms and keep paid spending disabled. |
| [Postman](https://postman.com) | API development workspace | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check quota, model/data terms and metered charges. |

### Analytics (2)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [PostHog](https://posthog.com) | Product analytics | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check event retention, privacy and quotas. |
| [Umami](https://umami.is/) | Web analytics | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check event retention, privacy and quotas. |

### Automation & low-code (3)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [appsmith](https://www.appsmith.com/) | Internal tool builder | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check execution limits and paid integrations. |
| [ReTool](https://retool.com/) | Internal app builder | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check execution limits and paid integrations. |
| [zapier.com](https://zapier.com/) | Workflow automation | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check execution limits and paid integrations. |

### Cloud & compute (5)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Amazon Web Services](https://aws.amazon.com) | Cloud infrastructure | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check eligibility, region, card requirements, metering and charges. |
| [Cloudflare](https://www.cloudflare.com/) | Edge and web delivery | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check eligibility, region, card requirements, metering and charges. |
| [Google Cloud Platform](https://cloud.google.com) | Cloud infrastructure | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check eligibility, region, card requirements, metering and charges. |
| [Microsoft Azure](https://azure.microsoft.com) | Cloud infrastructure | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check eligibility, region, card requirements, metering and charges. |
| [Oracle Cloud](https://www.oracle.com/cloud/) | Cloud infrastructure | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check eligibility, region, card requirements, metering and charges. |

### Code hosting (4)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Bitbucket](https://bitbucket.org/) | Git hosting | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check public/private repo, storage and CI policy. |
| [Codeberg](https://codeberg.org/) | Code hosting for free software | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | For free/libre software projects; review the service rules before hosting non-public work. |
| [GitHub](https://github.com/) | Git collaboration | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check public/private repo, storage and CI policy. |
| [gitlab.com](https://about.gitlab.com/) | Git and DevOps service | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check public/private repo, storage and CI policy. |

### Collaboration (6)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Discord](https://discord.com/) | Team chat | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check membership, storage and history limits. |
| [GitBook](https://www.gitbook.com/) | Documentation publishing | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check membership, storage and history limits. |
| [Linear](https://linear.app/) | Issue tracking | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check membership, storage and history limits. |
| [Notion](https://www.notion.com/) | Team notes and knowledge base | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check membership, storage and history limits. |
| [slack.com](https://slack.com/) | Team messaging | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check membership, storage and history limits. |
| [trello.com](https://trello.com/) | Project boards | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check membership, storage and history limits. |

### Container registries (2)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Docker Hub](https://hub.docker.com) | Container image registry | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check registry limits, storage and bandwidth. |
| [quay.io](https://quay.io/) | Container image registry | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check registry limits, storage and bandwidth. |

### Databases (6)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Aiven](https://aiven.io/) | Managed data infrastructure | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check storage, compute, idle policies, backups and egress. |
| [CockroachDB Cloud](https://www.cockroachlabs.com/pricing/) | Distributed SQL database | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check storage, compute, idle policies, backups and egress. |
| [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) | Managed document database | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check storage, compute, idle policies, backups and egress. |
| [Neon](https://neon.com) | Hosted Postgres | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check storage, compute, idle policies, backups and egress. |
| [Turso by ChiselStrike](https://turso.tech/) | Hosted SQLite-compatible storage | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check storage, compute, idle policies, backups and egress. |
| [Upstash](https://upstash.com/) | Managed serverless data services | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check storage, compute, idle policies, backups and egress. |

### Design (1)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [figma.com](https://www.figma.com) | Interface design | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check export, collaboration and commercial terms. |

### Email delivery (4)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Brevo](https://www.brevo.com/) | Email delivery | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check sending limits, verified domain requirements and anti-spam terms. |
| [MailerSend.com](https://www.mailersend.com) | Transactional email | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check sending limits, verified domain requirements and anti-spam terms. |
| [Mailjet](https://www.mailjet.com/) | Email delivery | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check sending limits, verified domain requirements and anti-spam terms. |
| [Resend](https://resend.com) | Email API | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check sending limits, verified domain requirements and anti-spam terms. |

### Forms (3)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Formspree.io](https://formspree.io/) | Form backend | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check submission limits, retention and privacy. |
| [Tally.so](https://tally.so/) | Form builder | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check submission limits, retention and privacy. |
| [Web3Forms](https://web3forms.com) | Form submissions | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check submission limits, retention and privacy. |

### Hosting & backends (8)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [appwrite](https://appwrite.io) | Application backend | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check idle suspension, egress, resource limits and usage terms. |
| [GitHub Pages](https://pages.github.com/) | Static portfolio and documentation hosting | [provider-confirmed](https://docs.github.com/en/pages/getting-started-with-github-pages) | Free public repositories only; not a free commercial hosting platform. Review usage limits. |
| [Netlify](https://www.netlify.com/) | Web deployment | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check idle suspension, egress, resource limits and usage terms. |
| [pythonanywhere.com](https://www.pythonanywhere.com/) | Hosted Python apps | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check idle suspension, egress, resource limits and usage terms. |
| [readthedocs.com](https://readthedocs.com/) | Documentation hosting | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check idle suspension, egress, resource limits and usage terms. |
| [render.com](https://render.com) | Web app deployment | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check idle suspension, egress, resource limits and usage terms. |
| [Supabase](https://supabase.com) | Postgres application backend | [provider-confirmed](https://supabase.com/pricing) | Free project subject to quotas, idle suspension and no included automatic backups. |
| [Vercel](https://vercel.com/) | Frontend hosting | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check Hobby plan personal/non-commercial restrictions and resource limits. |

### Identity (5)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Auth0](https://auth0.com/) | Application identity | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check user counts, MFA and production security. |
| [Clerk](https://clerk.com) | User sign-in services | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check user counts, MFA and production security. |
| [Descope](https://www.descope.com/) | Application authentication | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check user counts, MFA and production security. |
| [Stytch](https://www.stytch.com/) | Authentication APIs | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check user counts, MFA and production security. |
| [WorkOS](https://workos.com/) | Business identity integrations | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check user counts, MFA and production security. |

### Learning (6)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [edX](https://www.edx.org/) | Courses | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check course access, certification fees and student eligibility. |
| [Exercism](https://exercism.org) | Programming exercises | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check course access, certification fees and student eligibility. |
| [FreeCodeCamp](https://www.freecodecamp.org/) | Programming curriculum | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check course access, certification fees and student eligibility. |
| [GitHub Education](https://education.github.com/pack) | Student developer benefits | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Student verification required; third-party benefits and expiration dates differ. |
| [Khan Academy](https://www.khanacademy.org/computing/computer-programming) | Free learning materials | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check course access, certification fees and student eligibility. |
| [Roadmap.sh](https://roadmap.sh) | Skill roadmaps | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check course access, certification fees and student eligibility. |

### Maps (2)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [mapbox.com](https://www.mapbox.com/) | Maps and location services | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check map load limits, attribution and licensing. |
| [maptiler.com](https://www.maptiler.com/cloud/) | Map tiles and SDKs | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check map load limits, attribution and licensing. |

### Media & storage (2)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [cloudinary.com](https://cloudinary.com/) | Media delivery | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check bandwidth, storage and transformation credits. |
| [imagekit.io](https://imagekit.io) | Image delivery and resizing | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check bandwidth, storage and transformation credits. |

### Networking (4)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Cloudflare Tunnel](https://www.cloudflare.com/products/tunnel/) | Expose an authorized service via a managed tunnel | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check endpoint, device, traffic and commercial-use limits. |
| [ngrok.com](https://ngrok.com/) | Authorized local app tunnels | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check endpoint, device, traffic and commercial-use limits. |
| [Tailscale](https://tailscale.com/) | Private device networking | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check endpoint, device, traffic and commercial-use limits. |
| [ZeroTier](https://www.zerotier.com) | Virtual network connectivity | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check endpoint, device, traffic and commercial-use limits. |

### Observability (7)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Better Stack](https://betterstack.com/better-uptime) | Uptime monitoring | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check retention, check frequency and event limits. |
| [cronitor.io](https://cronitor.io/) | Scheduled job monitoring | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check retention, check frequency and event limits. |
| [datadoghq.com](https://www.datadoghq.com/) | Infrastructure monitoring | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check retention, check frequency and event limits. |
| [Grafana Cloud](https://grafana.com/products/cloud/) | Hosted metrics and logs | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check retention, check frequency and event limits. |
| [healthchecks.io](https://healthchecks.io) | Job heartbeat monitoring | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check retention, check frequency and event limits. |
| [sentry.io](https://sentry.io/) | Application errors | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check retention, check frequency and event limits. |
| [UptimeRobot](https://uptimerobot.com/) | Availability checks | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check retention, check frequency and event limits. |

### Publishing (2)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Dev.to](https://dev.to/) | Developer articles | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check content terms and hosted features. |
| [Hashnode](https://hashnode.com/) | Developer publishing | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check content terms and hosted features. |

### Quality & testing (4)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [Azure Pipelines](https://azure.microsoft.com/services/devops/pipelines/) | Build and deployment pipelines | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check build minutes, private repo and organization limits. |
| [CircleCI](https://circleci.com/) | Build automation | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check build minutes, private repo and organization limits. |
| [codecov.io](https://codecov.io/) | Test coverage reporting | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check build minutes, private repo and organization limits. |
| [Requestly](https://requestly.com/) | HTTP request debugging | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check build minutes, private repo and organization limits. |

### Search infrastructure (1)

| Service | Use | Evidence status | Cost / usage caution |
| --- | --- | --- | --- |
| [algolia.com](https://www.algolia.com/) | Hosted search | [upstream-listed](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md) | Check query/index limits, overage and retention. |

## Public API snapshot

[Download / browse all records](public-apis.csv). The upstream-listed descriptions, auth, HTTPS, and CORS values are copied or normalized under MIT; individually checked auth entries have [provider documentation and dates](api-auth-checks.json). See [notices](THIRD_PARTY_NOTICES.md). Auth=No does not guarantee keyless access today, and HTTPS/CORS fields do not prove endpoint quality, security or pricing. Verify independently before calling.

| Domain | Listings | Reported no auth | Reported HTTPS | Reported CORS |
| --- | ---: | ---: | ---: | ---: |
| Animals | 25 | 20 | 25 | 13 |
| Anime | 23 | 14 | 22 | 14 |
| Anti-Malware | 19 | 3 | 19 | 5 |
| Art & Design | 37 | 23 | 36 | 22 |
| Authentication & Authorization | 8 | 0 | 8 | 6 |
| Blockchain | 23 | 13 | 22 | 12 |
| Books | 43 | 34 | 43 | 32 |
| Business | 68 | 23 | 67 | 28 |
| Calendar | 35 | 23 | 33 | 22 |
| Cloud Storage & File Sharing | 21 | 2 | 7 | 1 |
| Continuous Integration | 6 | 0 | 5 | 0 |
| Cryptocurrency | 126 | 61 | 125 | 58 |
| Currency Exchange | 35 | 19 | 34 | 21 |
| Data Validation | 20 | 2 | 9 | 4 |
| Development | 277 | 140 | 276 | 156 |
| Dictionaries | 18 | 9 | 18 | 9 |
| Documents & Productivity | 80 | 9 | 79 | 21 |
| Email | 57 | 17 | 57 | 24 |
| Entertainment | 22 | 19 | 22 | 11 |
| Environment | 35 | 21 | 34 | 17 |
| Events | 8 | 4 | 8 | 5 |
| Finance | 139 | 20 | 95 | 23 |
| Food & Drink | 43 | 22 | 42 | 19 |
| Games & Comics | 126 | 82 | 125 | 60 |
| Geocoding | 121 | 57 | 120 | 59 |
| Government | 146 | 103 | 143 | 56 |
| Health | 59 | 40 | 59 | 28 |
| Jobs | 51 | 20 | 49 | 30 |
| Machine Learning | 75 | 18 | 75 | 46 |
| Music | 44 | 16 | 44 | 12 |
| News | 25 | 6 | 25 | 11 |
| Open Data | 118 | 87 | 117 | 74 |
| Open Source Projects | 11 | 9 | 10 | 7 |
| Patent | 6 | 3 | 6 | 1 |
| Personality | 27 | 21 | 27 | 12 |
| Phone | 13 | 3 | 13 | 7 |
| Photography | 44 | 11 | 43 | 12 |
| Programming | 7 | 2 | 7 | 2 |
| Science & Math | 63 | 56 | 63 | 31 |
| Security | 79 | 32 | 79 | 30 |
| Shopping | 46 | 16 | 46 | 20 |
| Social | 74 | 12 | 73 | 21 |
| Sports & Fitness | 85 | 35 | 83 | 51 |
| Test Data | 36 | 30 | 36 | 17 |
| Text Analysis | 22 | 2 | 22 | 10 |
| Tracking | 11 | 1 | 10 | 5 |
| Transportation | 97 | 48 | 94 | 35 |
| URL Shorteners | 20 | 9 | 20 | 10 |
| Vehicle | 25 | 16 | 25 | 14 |
| Video | 64 | 30 | 63 | 29 |
| Weather | 49 | 19 | 48 | 23 |

## Other reference catalogs

| Directory | Domain | Why use it |
| --- | --- | --- |
| [free-for.dev](https://github.com/ripienaar/free-for-dev) | Developer services | Free-tier cloud and infrastructure service discovery; verify provider pricing. |
| [Public APIs](https://github.com/public-apis/public-apis) | APIs | Community directory of API links and metadata; not a live uptime or pricing guarantee. |
| [Awesome Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) | Self-hosting | Self-hostable software; check each project license and infrastructure needs. |
| [Free Programming Books](https://github.com/EbookFoundation/free-programming-books) | Learning | Books and learning resources; individual content licenses and costs vary. |
| [Awesome Public Datasets](https://github.com/awesomedata/awesome-public-datasets) | Datasets | Dataset discovery; inspect data terms, privacy and redistribution restrictions. |
| [Awesome](https://github.com/sindresorhus/awesome) | Discovery | Curated topical resource directories; check each linked resource independently. |
| [Coding Interview University](https://github.com/jwasham/coding-interview-university) | Learning | Computer science interview study guide; linked external materials have separate terms. |
| [OSSU Computer Science](https://github.com/ossu/computer-science) | Learning | Self-study computer science curriculum; optional certificates may cost. |
| [Developer Roadmap](https://github.com/nilbuild/developer-roadmap) | Learning | Role-based learning paths; hosted features and linked courses may have separate terms. |
| [Awesome Courses](https://github.com/prakhar1989/awesome-courses) | Learning | University course discovery; course access and course material licenses differ. |
| [MCP Reference Servers](https://github.com/modelcontextprotocol/servers) | Agent integrations | Reference MCP implementations; review scope, permissions, dependencies and trust before connecting. |

## Sources and maintenance

[Upstream attribution and licenses](THIRD_PARTY_NOTICES.md) · [Contributing](../CONTRIBUTING.md). Initial snapshot collected 2026-12-25. Each source maintains its own list, and linked services have independent terms. Avoid treating API entries as licensed data sets or free subscriptions. Report stale listings with evidence; never use this catalog to evade access controls.
