# Upstream sources and license notices

This expansion distinguishes open-source applications, vendor-managed free-tier services, community-listed APIs and external reference catalogs. Entries are not endorsements or guarantees of continued free access.

## Public API snapshot

Source: [public-apis/public-apis at commit 48c3fcfb](https://github.com/public-apis/public-apis/blob/48c3fcfbfcac7558b000a2aa9588c491b510220d/README.md), retrieved 2026-12-25.

`public-apis.csv` is an attributed, transformed snapshot of the conventional API tables, including upstream descriptions, authentication, HTTPS and CORS metadata. It omits the sponsored and MCP-specific tables, rejects non-HTTPS documentation links, suspicious credential-like query parameters, malformed rows and exact duplicates, normalizes unusual HTTPS/CORS values to Unknown, and strips common tracking parameters. The upstream list's license applies to the imported catalog material, **not** to the APIs, their data, trademarks or services. Read every provider's own terms. Availability, authentication and pricing were **not independently tested**. This does not authorize any automated call to arbitrary endpoints.

Documented provider auth checks are tracked in [api-auth-checks.json](api-auth-checks.json), with original upstream auth values and check dates. Pirate Weather was changed from No to apiKey based on its request documentation; Open-Meteo hosted noncommercial access was checked against its pricing page. No live endpoint requests were made.

License: [MIT](https://github.com/public-apis/public-apis/blob/48c3fcfbfcac7558b000a2aa9588c491b510220d/LICENSE).

MIT License

Copyright (c) 2022 public-apis

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Free developer services

Source: [ripienaar/free-for-dev at commit 7df304ca](https://github.com/ripienaar/free-for-dev/blob/7df304ca154736d5f31e81adb7b193c7404c298f/README.md), retrieved 2026-12-25.

No separate LICENSE or LICENSE.md was established in the source. We use a selected subset of factual product names and official links from it with original categorization, brief use-case summaries and cautions, rather than republishing its full descriptions or quota text. Provider-confirmed records link directly to their own documentation. An upstream-listed entry means a free option was reported by the source, **not** that the current plan has been confirmed.

## Other directories

External catalogs are linked for discovery rather than copied. Their code, content, data and linked providers have their own terms. No blanket license or free-use promise is made for third-party listings.
