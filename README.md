# BEGAPUNK Pneumatic Rotary Union CAD Library & Selector

Official public 2D outline drawings (PDF), 3D STEP AP214 models, structured specification data (`catalog/models.json`), CLI selector, and a public read-only **Procurement MCP Server** ([`https://www.begapunk.com/mcp`](#3-public-procurement-mcp-server-ai-agent--sourcing-integration)) for **23 standard pneumatic rotary unions** manufactured by **[Ningbo Begapunk Pneumatic Components Co., Ltd.](https://www.begapunk.com/)** (Ningbo, China).

[![Official Website](https://img.shields.io/badge/Website-begapunk.com-0f4c81?style=flat-square)](https://www.begapunk.com/)
[![Models](https://img.shields.io/badge/Catalog_Models-23_(1--16_Passages)-1d4ed8?style=flat-square)](https://www.begapunk.com/products.html)
[![High Speed](https://img.shields.io/badge/Clearance_Seal-Up_to_3000_RPM-047857?style=flat-square)](https://www.begapunk.com/clearance-seal-rotary-unions.html)
[![Request Quote](https://img.shields.io/badge/RFQ-Request_Engineering_Review-ea580c?style=flat-square)](https://www.begapunk.com/contact.html)
[![MCP Server](https://img.shields.io/badge/MCP_Server-begapunk.com%2Fmcp-7c3aed?style=flat-square)](#3-public-procurement-mcp-server-ai-agent--sourcing-integration)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-com.begapunk%2Frotary--union--selector-2563eb?style=flat-square)](https://registry.modelcontextprotocol.io/v0.1/servers?search=com.begapunk%2Frotary-union-selector)

---

## Quick Links

- **Public Procurement MCP Server (Streamable HTTP, Read-Only)**: [`https://www.begapunk.com/mcp`](#3-public-procurement-mcp-server-ai-agent--sourcing-integration) (JSON-RPC 2.0 POST, no API key required)
- **Official MCP Registry**: [`com.begapunk/rotary-union-selector`](https://registry.modelcontextprotocol.io/v0.1/servers?search=com.begapunk%2Frotary-union-selector) (`v1.0.0`, `active`)
- **Machine-Readable AI Index (`llms.txt`)**: [https://www.begapunk.com/llms.txt](https://www.begapunk.com/llms.txt)
- **Catalog language editions**: [EN](https://www.begapunk.com/products.html?utm_source=github&utm_medium=cad&utm_campaign=backlink_sprint_202612) · [DE](https://www.begapunk.com/de/products.html?utm_source=github&utm_medium=cad&utm_campaign=backlink_sprint_202612) · [FR](https://www.begapunk.com/fr/products.html?utm_source=github&utm_medium=cad&utm_campaign=backlink_sprint_202612) · [JA](https://www.begapunk.com/ja/products.html?utm_source=github&utm_medium=cad&utm_campaign=backlink_sprint_202612) · [RU](https://www.begapunk.com/ru/products.html?utm_source=github&utm_medium=cad&utm_campaign=backlink_sprint_202612)

- **Official Catalog**: [https://www.begapunk.com/products.html](https://www.begapunk.com/products.html)
- **Side-by-Side Comparison**: [https://www.begapunk.com/product-comparison.html](https://www.begapunk.com/product-comparison.html)
- **High-Speed Clearance-Seal Series (Up to 3000 RPM)**: [https://www.begapunk.com/clearance-seal-rotary-unions.html](https://www.begapunk.com/clearance-seal-rotary-unions.html)
- **Custom Hydraulic Rotary Unions (Up to 30 MPa, 2–12 Passages)**: [https://www.begapunk.com/custom-hydraulic-rotary-unions.html](https://www.begapunk.com/custom-hydraulic-rotary-unions.html)
- **2026 Full Catalog PDF**: [`docs/Begapunk-Rotary-Joint-Catalog-2026-RevC.pdf`](docs/Begapunk-Rotary-Joint-Catalog-2026-RevC.pdf)
- **Installation Manual PDF**: [`docs/Begapunk_Rotary_Joint_Installation_Manual.pdf`](docs/Begapunk_Rotary_Joint_Installation_Manual.pdf)
- **Request Quotation / Custom Drawing Review**: [https://www.begapunk.com/contact.html](https://www.begapunk.com/contact.html) · `sales@begapunk.com`

---

## 1. Contact-Seal Pneumatic Rotary Unions (17 Models, 1–10 Passages)

Designed for OEM machinery such as laser tube cutting rear chucks, CNC pneumatic clamping fixtures, rotary indexing tables, bottle capping heads, and packaging machinery.

| Model | Passages | Media | Max Pressure | Max Speed | Verified Bore | Envelope | Ports | CAD / Drawing | Localized Pages |
|---|---|---|---:|---:|---:|---|---|---|---|
| [**BP-1P-0003**](https://www.begapunk.com/BP-1P-0003.html) | 1P | Air, Oil, Water | 1 MPa | 500 RPM | — | Hex 34 x 66.7 mm | 1 x G3/8 inlet; 1 x M10x1.5 outlet | [PDF](cad/contact-seal/BP-1P-0003.pdf) · [STEP](cad/contact-seal/BP-1P-0003.step) | [EN](https://www.begapunk.com/BP-1P-0003.html) · [DE](https://www.begapunk.com/de/BP-1P-0003.html) · [FR](https://www.begapunk.com/fr/BP-1P-0003.html) · [JA](https://www.begapunk.com/ja/BP-1P-0003.html) · [RU](https://www.begapunk.com/ru/BP-1P-0003.html) |
| [**BP-1P-0006**](https://www.begapunk.com/BP-1P-0006.html) | 1P | Air | 1 MPa | 300 RPM | — | OD 39 x 50 mm | 1 x G1/8 inlet; 8 x G1/8 outlets | [PDF](cad/contact-seal/BP-1P-0006.pdf) · [STEP](cad/contact-seal/BP-1P-0006.step) | [EN](https://www.begapunk.com/BP-1P-0006.html) · [DE](https://www.begapunk.com/de/BP-1P-0006.html) · [FR](https://www.begapunk.com/fr/BP-1P-0006.html) · [JA](https://www.begapunk.com/ja/BP-1P-0006.html) · [RU](https://www.begapunk.com/ru/BP-1P-0006.html) |
| [**BP-2P-0001**](https://www.begapunk.com/BP-2P-0001.html) | 2P | Air | 1 MPa | 200 RPM | — | OD 49 x 69 mm | 2 x G1/8 inlet; 2 x G1/8 outlet | [PDF](cad/contact-seal/BP-2P-0001.pdf) · [STEP](cad/contact-seal/BP-2P-0001.step) | [EN](https://www.begapunk.com/BP-2P-0001.html) · [DE](https://www.begapunk.com/de/BP-2P-0001.html) · [FR](https://www.begapunk.com/fr/BP-2P-0001.html) · [JA](https://www.begapunk.com/ja/BP-2P-0001.html) · [RU](https://www.begapunk.com/ru/BP-2P-0001.html) |
| [**BP-2P-0002**](https://www.begapunk.com/BP-2P-0002.html) | 2P | Air | 1 MPa | 200 RPM | — | OD 64 x 61.2 mm | 2 x G1/8 side; 3 x G1/8 end-face; 1 x G1/4 central shaft port | [PDF](cad/contact-seal/BP-2P-0002.pdf) · [STEP](cad/contact-seal/BP-2P-0002.step) | [EN](https://www.begapunk.com/BP-2P-0002.html) · [DE](https://www.begapunk.com/de/BP-2P-0002.html) · [FR](https://www.begapunk.com/fr/BP-2P-0002.html) · [JA](https://www.begapunk.com/ja/BP-2P-0002.html) · [RU](https://www.begapunk.com/ru/BP-2P-0002.html) |
| [**BP-2P-08-0001**](https://www.begapunk.com/BP-2P-08-0001.html) | 2P | Air | 1 MPa | 200 RPM | Ø8 mm | OD 56 x 66 mm | 2 x G1/8 inlet; 2 x G1/8 outlet | [PDF](cad/contact-seal/BP-2P-08-0001.pdf) · [STEP](cad/contact-seal/BP-2P-08-0001.step) | [EN](https://www.begapunk.com/BP-2P-08-0001.html) · [DE](https://www.begapunk.com/de/BP-2P-08-0001.html) · [FR](https://www.begapunk.com/fr/BP-2P-08-0001.html) · [JA](https://www.begapunk.com/ja/BP-2P-08-0001.html) · [RU](https://www.begapunk.com/ru/BP-2P-08-0001.html) |
| [**BP-2P-16-0001**](https://www.begapunk.com/BP-2P-16-0001.html) | 2P | Air | 1 MPa | 200 RPM | Ø16 mm | OD 59 x 69 mm | 2 x G1/8 inlet; 2 x G1/8 outlet | [PDF](cad/contact-seal/BP-2P-16-0001.pdf) · [STEP](cad/contact-seal/BP-2P-16-0001.step) | [EN](https://www.begapunk.com/BP-2P-16-0001.html) · [DE](https://www.begapunk.com/de/BP-2P-16-0001.html) · [FR](https://www.begapunk.com/fr/BP-2P-16-0001.html) · [JA](https://www.begapunk.com/ja/BP-2P-16-0001.html) · [RU](https://www.begapunk.com/ru/BP-2P-16-0001.html) |
| [**BP-2P-30-0001**](https://www.begapunk.com/BP-2P-30-0001.html) | 2P | Air | 1 MPa | 150 RPM | Ø30 mm | OD 76 x 70 mm | 2 x G1/8 inlet; 2 x G1/8 outlet | [PDF](cad/contact-seal/BP-2P-30-0001.pdf) · [STEP](cad/contact-seal/BP-2P-30-0001.step) | [EN](https://www.begapunk.com/BP-2P-30-0001.html) · [DE](https://www.begapunk.com/de/BP-2P-30-0001.html) · [FR](https://www.begapunk.com/fr/BP-2P-30-0001.html) · [JA](https://www.begapunk.com/ja/BP-2P-30-0001.html) · [RU](https://www.begapunk.com/ru/BP-2P-30-0001.html) |
| [**BP-2P-50-0001**](https://www.begapunk.com/BP-2P-50-0001.html) | 2P | Air | 1 MPa | 100 RPM | Ø50 mm | OD 119 x 105 mm | 2 x G1/8 inlet; 2 x G1/8 outlet | [PDF](cad/contact-seal/BP-2P-50-0001.pdf) · [STEP](cad/contact-seal/BP-2P-50-0001.step) | [EN](https://www.begapunk.com/BP-2P-50-0001.html) · [DE](https://www.begapunk.com/de/BP-2P-50-0001.html) · [FR](https://www.begapunk.com/fr/BP-2P-50-0001.html) · [JA](https://www.begapunk.com/ja/BP-2P-50-0001.html) · [RU](https://www.begapunk.com/ru/BP-2P-50-0001.html) |
| [**BP-2P-95-0005**](https://www.begapunk.com/BP-2P-95-0005.html) | 2P | Air | 1 MPa | 200 RPM | — | OD 162 x 86 mm | 2 x G1/8 inlet (clamp/release); 4 x dia 4 mm outlets | [PDF](cad/contact-seal/BP-2P-95-0005.pdf) · [STEP](cad/contact-seal/BP-2P-95-0005.step) | [EN](https://www.begapunk.com/BP-2P-95-0005.html) · [DE](https://www.begapunk.com/de/BP-2P-95-0005.html) · [FR](https://www.begapunk.com/fr/BP-2P-95-0005.html) · [JA](https://www.begapunk.com/ja/BP-2P-95-0005.html) · [RU](https://www.begapunk.com/ru/BP-2P-95-0005.html) |
| [**BP-2P-130-0001**](https://www.begapunk.com/BP-2P-130-0001.html) | 2P | Air | 5 MPa | 80 RPM | — | OD 230 x 131 mm | 2 x G1/8 (side A); 2 x G1/8 (side B) | [PDF](cad/contact-seal/BP-2P-130-0001.pdf) · [STEP](cad/contact-seal/BP-2P-130-0001.step) | [EN](https://www.begapunk.com/BP-2P-130-0001.html) · [DE](https://www.begapunk.com/de/BP-2P-130-0001.html) · [FR](https://www.begapunk.com/fr/BP-2P-130-0001.html) · [JA](https://www.begapunk.com/ja/BP-2P-130-0001.html) · [RU](https://www.begapunk.com/ru/BP-2P-130-0001.html) |
| [**BP-3P-0004**](https://www.begapunk.com/BP-3P-0004.html) | 3P | Air | 1 MPa | 200 RPM | — | OD 55 x 82 mm | 3 x G1/8 inlet; 3 x G1/8 outlet | [PDF](cad/contact-seal/BP-3P-0004.pdf) · [STEP](cad/contact-seal/BP-3P-0004.step) | [EN](https://www.begapunk.com/BP-3P-0004.html) · [DE](https://www.begapunk.com/de/BP-3P-0004.html) · [FR](https://www.begapunk.com/fr/BP-3P-0004.html) · [JA](https://www.begapunk.com/ja/BP-3P-0004.html) · [RU](https://www.begapunk.com/ru/BP-3P-0004.html) |
| [**BP-3P-0006**](https://www.begapunk.com/BP-3P-0006.html) | 3P | Air | 1 MPa | 200 RPM | — | OD 64 x 78 mm | 3 x G1/4 inlet; 3 x G1/4 outlet | [PDF](cad/contact-seal/BP-3P-0006.pdf) · [STEP](cad/contact-seal/BP-3P-0006.step) | [EN](https://www.begapunk.com/BP-3P-0006.html) · [DE](https://www.begapunk.com/de/BP-3P-0006.html) · [FR](https://www.begapunk.com/fr/BP-3P-0006.html) · [JA](https://www.begapunk.com/ja/BP-3P-0006.html) · [RU](https://www.begapunk.com/ru/BP-3P-0006.html) |
| [**BP-3P-0007**](https://www.begapunk.com/BP-3P-0007.html) | 3P | Air | 1 MPa | 200 RPM | — | OD 78.9 x 63.9 mm | 3 x G1/8 inlet; 3 x G1/8 outlet | [PDF](cad/contact-seal/BP-3P-0007.pdf) · [STEP](cad/contact-seal/BP-3P-0007.step) | [EN](https://www.begapunk.com/BP-3P-0007.html) · [DE](https://www.begapunk.com/de/BP-3P-0007.html) · [FR](https://www.begapunk.com/fr/BP-3P-0007.html) · [JA](https://www.begapunk.com/ja/BP-3P-0007.html) · [RU](https://www.begapunk.com/ru/BP-3P-0007.html) |
| [**BP-3P-S06-0001**](https://www.begapunk.com/BP-3P-S06-0001.html) | 3P + 6 leads | Air | 1 MPa | 200 RPM | — | OD 53.95 x 99.8 mm | 3 x dia 4 mm air outlets + 6 electrical leads | [PDF](cad/contact-seal/BP-3P-S06-0001.pdf) · [STEP](cad/contact-seal/BP-3P-S06-0001.step) | [EN](https://www.begapunk.com/BP-3P-S06-0001.html) · [DE](https://www.begapunk.com/de/BP-3P-S06-0001.html) · [FR](https://www.begapunk.com/fr/BP-3P-S06-0001.html) · [JA](https://www.begapunk.com/ja/BP-3P-S06-0001.html) · [RU](https://www.begapunk.com/ru/BP-3P-S06-0001.html) |
| [**BP-4P-30-0001**](https://www.begapunk.com/BP-4P-30-0001.html) | 4P | Air | 1 MPa | 200 RPM | Ø30 mm | OD 99 x 138 mm | 4 x G1/8 (face A); 4 x G1/8 (face B) | [PDF](cad/contact-seal/BP-4P-30-0001.pdf) · [STEP](cad/contact-seal/BP-4P-30-0001.step) | [EN](https://www.begapunk.com/BP-4P-30-0001.html) · [DE](https://www.begapunk.com/de/BP-4P-30-0001.html) · [FR](https://www.begapunk.com/fr/BP-4P-30-0001.html) · [JA](https://www.begapunk.com/ja/BP-4P-30-0001.html) · [RU](https://www.begapunk.com/ru/BP-4P-30-0001.html) |
| [**BP-8P-0001**](https://www.begapunk.com/BP-8P-0001.html) | 8P | Air | 1 MPa | 200 RPM | — | OD 54 x 152.8 mm | 8 x G1/8 inlet; 8 x G1/8 outlet | [PDF](cad/contact-seal/BP-8P-0001.pdf) · [STEP](cad/contact-seal/BP-8P-0001.step) | [EN](https://www.begapunk.com/BP-8P-0001.html) · [DE](https://www.begapunk.com/de/BP-8P-0001.html) · [FR](https://www.begapunk.com/fr/BP-8P-0001.html) · [JA](https://www.begapunk.com/ja/BP-8P-0001.html) · [RU](https://www.begapunk.com/ru/BP-8P-0001.html) |
| [**BP-10P-0001**](https://www.begapunk.com/BP-10P-0001.html) | 10P | Air | 1 MPa | 100 RPM | — | OD 80 x 217 mm | 20 x G1/8 (10 in + 10 out; 8 mm OD push-in fittings included) | [PDF](cad/contact-seal/BP-10P-0001.pdf) · [STEP](cad/contact-seal/BP-10P-0001.step) | [EN](https://www.begapunk.com/BP-10P-0001.html) · [DE](https://www.begapunk.com/de/BP-10P-0001.html) · [FR](https://www.begapunk.com/fr/BP-10P-0001.html) · [JA](https://www.begapunk.com/ja/BP-10P-0001.html) · [RU](https://www.begapunk.com/ru/BP-10P-0001.html) |

> **Notes**:
> - `BP-2P-0002` routes two independent rotary passages plus one shaft-only central passage (bidirectional).
> - `BP-3P-S06-0001` combines 3 pneumatic passages with 6 electrical leads; electrical circuit ratings are confirmed per order.
> - `BP-2P-95-0005` center bore geometry should be confirmed directly against [`BP-2P-95-0005.pdf`](cad/contact-seal/BP-2P-95-0005.pdf).

---

## 2. Non-Contact Metal Clearance-Seal Rotary Unions (6 Models, Up to 3000 RPM)

Built with a blue-anodized aluminum alloy housing and stainless steel rotor running on a precision non-contact metal clearance seal. Requires **no lubrication** and supports compressed air from **-0.1 MPa (vacuum) to 1.0 MPa** at **-10 to +80 °C**.

> **Engineering Disclosure**: Because a metal clearance seal operates without elastomer contact, a slight controlled air leakage is inherent to the design. See the [Non-Contact Clearance-Seal Technical Guide](https://www.begapunk.com/blog-non-contact-clearance-seal-rotary-union.html).

| Model | Passages | Pressure Range | Max Speed | Envelope | Ports | Weight | CAD / Drawing | Localized Pages | Engineering Disclosure |
|---|---|---|---:|---|---|---:|---|---|---|
| [**BP-1P-14-0001**](https://www.begapunk.com/BP-1P-14-0001.html) | 1P | -0.1 to 1 MPa | **3000 RPM** | OD 14 x 34 mm | M5 x 0.8 (end A); M5 x 0.8 & R1/8 male (end B) | 25 g | [PDF](cad/clearance-seal/BP-1P-14-0001.pdf) · [STEP](cad/clearance-seal/BP-1P-14-0001.step) | [EN](https://www.begapunk.com/BP-1P-14-0001.html) · [DE](https://www.begapunk.com/de/BP-1P-14-0001.html) · [FR](https://www.begapunk.com/fr/BP-1P-14-0001.html) · [JA](https://www.begapunk.com/ja/BP-1P-14-0001.html) · [RU](https://www.begapunk.com/ru/BP-1P-14-0001.html) | Lubrication: Not required · Non-contact metal clearance (slight air leakage is inherent to non-contact clearance design) |
| [**BP-2P-35-0001**](https://www.begapunk.com/BP-2P-35-0001.html) | 2P | -0.1 to 1 MPa | **2000 RPM** | OD 35 x 50 mm | 2 x M5x0.8 stator; 2 x M5x0.8 rotor | 160 g | [PDF](cad/clearance-seal/BP-2P-35-0001.pdf) · [STEP](cad/clearance-seal/BP-2P-35-0001.step) | [EN](https://www.begapunk.com/BP-2P-35-0001.html) · [DE](https://www.begapunk.com/de/BP-2P-35-0001.html) · [FR](https://www.begapunk.com/fr/BP-2P-35-0001.html) · [JA](https://www.begapunk.com/ja/BP-2P-35-0001.html) · [RU](https://www.begapunk.com/ru/BP-2P-35-0001.html) | Lubrication: Not required · Non-contact metal clearance (slight air leakage is inherent to non-contact clearance design) |
| [**BP-4P-44-0001**](https://www.begapunk.com/BP-4P-44-0001.html) | 4P | -0.1 to 1 MPa | **1500 RPM** | OD 44 x 70 mm | 4 x M5x0.8 stator; 4 x M5x0.8 rotor | 390 g | [PDF](cad/clearance-seal/BP-4P-44-0001.pdf) · [STEP](cad/clearance-seal/BP-4P-44-0001.step) | [EN](https://www.begapunk.com/BP-4P-44-0001.html) · [DE](https://www.begapunk.com/de/BP-4P-44-0001.html) · [FR](https://www.begapunk.com/fr/BP-4P-44-0001.html) · [JA](https://www.begapunk.com/ja/BP-4P-44-0001.html) · [RU](https://www.begapunk.com/ru/BP-4P-44-0001.html) | Lubrication: Not required · Non-contact metal clearance (slight air leakage is inherent to non-contact clearance design) |
| [**BP-8P-49-0001**](https://www.begapunk.com/BP-8P-49-0001.html) | 8P | -0.1 to 1 MPa | **900 RPM** | OD 49 x 105 mm | 8 x M5x0.8 stator; 8 x M5x0.8 rotor | 760 g | [PDF](cad/clearance-seal/BP-8P-49-0001.pdf) · [STEP](cad/clearance-seal/BP-8P-49-0001.step) | [EN](https://www.begapunk.com/BP-8P-49-0001.html) · [DE](https://www.begapunk.com/de/BP-8P-49-0001.html) · [FR](https://www.begapunk.com/fr/BP-8P-49-0001.html) · [JA](https://www.begapunk.com/ja/BP-8P-49-0001.html) · [RU](https://www.begapunk.com/ru/BP-8P-49-0001.html) | Lubrication: Not required · Non-contact metal clearance (slight air leakage is inherent to non-contact clearance design) |
| [**BP-12P-54-0001**](https://www.begapunk.com/BP-12P-54-0001.html) | 12P | -0.1 to 1 MPa | **600 RPM** | OD 54 x 140 mm | 12 x M5x0.8 stator; 12 x M5x0.8 rotor | 1260 g | [PDF](cad/clearance-seal/BP-12P-54-0001.pdf) · [STEP](cad/clearance-seal/BP-12P-54-0001.step) | [EN](https://www.begapunk.com/BP-12P-54-0001.html) · [DE](https://www.begapunk.com/de/BP-12P-54-0001.html) · [FR](https://www.begapunk.com/fr/BP-12P-54-0001.html) · [JA](https://www.begapunk.com/ja/BP-12P-54-0001.html) · [RU](https://www.begapunk.com/ru/BP-12P-54-0001.html) | Lubrication: Not required · Non-contact metal clearance (slight air leakage is inherent to non-contact clearance design) |
| [**BP-16P-64-0001**](https://www.begapunk.com/BP-16P-64-0001.html) | 16P | -0.1 to 1 MPa | **200 RPM** | OD 64 x 187.5 mm | 16 x M5x0.8 stator; 16 x M5x0.8 rotor | 2800 g | [PDF](cad/clearance-seal/BP-16P-64-0001.pdf) · [STEP](cad/clearance-seal/BP-16P-64-0001.step) | [EN](https://www.begapunk.com/BP-16P-64-0001.html) · [DE](https://www.begapunk.com/de/BP-16P-64-0001.html) · [FR](https://www.begapunk.com/fr/BP-16P-64-0001.html) · [JA](https://www.begapunk.com/ja/BP-16P-64-0001.html) · [RU](https://www.begapunk.com/ru/BP-16P-64-0001.html) | Lubrication: Not required · Non-contact metal clearance (slight air leakage is inherent to non-contact clearance design) |

---

## 3. Public Procurement MCP Server (AI Agent & Sourcing Integration)

AI sourcing agents, engineering copilots, and automated procurement workflows can query live supplier credentials, filter all 23 standard models, compare options side by side, check custom-hydraulic feasibility, and prepare conflict-checked RFQ briefs through BEGAPUNK's public read-only **Model Context Protocol (MCP)** endpoint.

### Endpoint & Protocol

- **Endpoint**: `https://www.begapunk.com/mcp`
- **Official MCP Registry ID**: `com.begapunk/rotary-union-selector` ([registry record](https://registry.modelcontextprotocol.io/v0.1/servers?search=com.begapunk%2Frotary-union-selector))
- **Transport**: Stateless Streamable HTTP (`POST`, JSON-RPC 2.0, `Content-Type: application/json`, `Accept: application/json`)
- **Auth & Access**: Public, read-only, no API key required (request body limit `64 KiB`; rate-limited; never submits forms or sends email)
- **Supported MCP Protocol Versions**: `2025-06-18`, `2025-03-26`, `2024-11-05`
- **Server Info**: `begapunk-procurement-mcp` (`1.0.0`)
- **Batch Note**: Send single JSON-RPC request objects when using protocol version `2025-06-18` (JSON-RPC batch arrays are rejected in `2025-06-18`).

### Generic MCP Client Configuration

```json
{
  "mcpServers": {
    "begapunk-procurement": {
      "url": "https://www.begapunk.com/mcp"
    }
  }
}
```

### Quick `curl` Test Examples

1. **Initialize handshake**:

```bash
curl -sS -i -X POST https://www.begapunk.com/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -H "MCP-Protocol-Version: 2025-06-18" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl-demo","version":"1.0.0"}}}'
```

2. **Filter standard models (`search_rotary_unions`)**:

```bash
curl -sS -X POST https://www.begapunk.com/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -H "MCP-Protocol-Version: 2025-06-18" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_rotary_unions","arguments":{"medium":"air","minPassages":2,"minThroughBoreMm":16,"limit":5}}}'
```

### Available Tools (7 Read-Only Tools)

| Tool | Purpose |
|---|---|
| `get_supplier_profile` | Official legal entity (`Ningbo Begapunk Pneumatic Components Co., Ltd.`), USCC (`91330201MABLQR5K7U`), China Customs code (`3320260A4H`), warranty/testing/commercial summary, and government verification portals. |
| `search_rotary_unions` | Filter all 23 standard models by `medium`, passages, pressure, RPM, verified through-bore, radial envelope, `sealPrinciple`, `electricalHybrid`, `hasPublicBulkPrice`, `threadKeyword`, or `query` (resolves legacy alias `BP-2P-95-0001` → `BP-2P-95-0005`). |
| `get_product_details` | Full verified specifications, 2D PDF / 3D STEP download URLs + SHA-256 checksums, localized URLs & policies (`en`/`de`/`fr`/`ja`/`ru`), and boundary caveats. |
| `compare_rotary_unions` | Side-by-side engineering comparison matrix for 2 to 6 catalog models. |
| `check_custom_capability` | Evaluate standard catalog fit vs. standard-model customization (MOQ 1) vs. custom hydraulic-oil rotary unions (up to 30 MPa, 2–12 passages, carbon-fiber PTFE Glyd ring, up to 30 calendar days) vs. manual engineering review. |
| `search_engineering_guides` | Search engineering selection, installation, sealing, and application guides across 5 locales (`en`/`de`/`fr`/`ja`/`ru`). |
| `prepare_rfq_brief` | Read-only RFQ helper that flags engineering conflicts (such as airtight sealing requirements against non-contact clearance-seal models or hydraulic pressure against pneumatic catalog models), lists open engineering questions, generates a copy-ready technical brief, and returns a whitelisted `contact.html` prefill URL (never sends email or stores PII). |

### Available Resources & Prompts

- **Resources (4)**: `begapunk://company/profile`, `begapunk://catalog/all`, `begapunk://catalog/policies`, `begapunk://capabilities/custom-hydraulic`
- **Resource Template (1)**: `begapunk://products/{model}`
- **Prompts (3)**: `qualify_rotary_union`, `compare_or_replace_model`, `prepare_rfq_brief`

### Engineering & Safety Boundaries

- Do **not** extrapolate hydraulic pressure or RPM ratings from the 23 pneumatic catalog models.
- Always preserve model-specific caveats (including inherent slight air leakage on non-contact metal clearance-seal models).
- Do **not** attempt direct automated `POST` requests to `/send_inquiry.php`; use `prepare_rfq_brief` to prepare a human-reviewed RFQ brief and `contact.html` link.

---

## 4. Command-Line Model Selector (Zero Dependencies)

Engineers can query all 23 models locally using Python 3 (standard library only) or parse [`catalog/models.json`](catalog/models.json) directly:

```bash
# Find 2-passage models with >= 16 mm through-bore at 150 RPM
python tools/select_rotary_union.py --passages 2 --rpm 150 --bore 16

# Find high-speed clearance-seal models supporting >= 1200 RPM
python tools/select_rotary_union.py --series clearance-seal --rpm 1200

# Find pneumatic-electric hybrid models
python tools/select_rotary_union.py --electrical

# Export filtered results as JSON for CAD/BOM scripts
python tools/select_rotary_union.py --min-passages 4 --json
```

---

## 5. Repository Layout

```text
.
├── README.md                                        # Master catalog index & engineering overview
├── catalog/
│   └── models.json                                  # Machine-readable specs for all 23 models
├── cad/
│   ├── contact-seal/                                # 17 models: 2D PDF + 3D STEP AP214
│   ├── clearance-seal/                              # 6 models: 2D PDF + 3D STEP AP214
│   └── SHA256SUMS.txt                               # File integrity checksums
├── docs/
│   ├── Begapunk-Rotary-Joint-Catalog-2026-RevC.pdf
│   └── Begapunk_Rotary_Joint_Installation_Manual.pdf
└── tools/
    └── select_rotary_union.py                       # Zero-dependency CLI model selector
```

---

## 6. Engineering Guides & Multilingual Documentation

- [How to Select a Pneumatic Rotary Joint (5 Key Parameters)](https://www.begapunk.com/blog-rotary-joint-selection.html)
- [Rotary Union Seal Types: O-Ring, Lip Seal & Spring-Energized PTFE](https://www.begapunk.com/blog-rotary-union-seal-types.html)
- [Preventing Air Hose Twisting on Rotating Machinery](https://www.begapunk.com/blog-prevent-air-hose-twisting.html)
- [Installation Guide: Anti-Rotation Bracket, Hose Stress & Alignment](https://www.begapunk.com/installation.html)
- [Contact-Seal Testing & Clearance-Seal Verification](https://www.begapunk.com/production-inspection-testing.html)
- [Application Case Studies](https://www.begapunk.com/case-studies.html)

**Website Language Editions**: [English](https://www.begapunk.com/) · [Deutsch](https://www.begapunk.com/de/) · [Français](https://www.begapunk.com/fr/) · [日本語](https://www.begapunk.com/ja/) · [Русский](https://www.begapunk.com/ru/)

**Other Official Engineering Profiles**: [3D ContentCentral](https://www.3dcontentcentral.com/Contributors.aspx?id=4268276) · [YouTube (@BEGAPUNKRotaryJointsTV)](https://www.youtube.com/@BEGAPUNKRotaryJointsTV) · [LinkedIn](https://www.linkedin.com/company/begapunk-rotary-joints/)

---

## About BEGAPUNK

**Ningbo Begapunk Pneumatic Components Co., Ltd.** (Begapunk) is an OEM manufacturer of standard and custom pneumatic rotary unions in Ningbo, Zhejiang, China.

- **Founded**: 2022-04-28
- **USCC**: 91330201MABLQR5K7U
- **Registered address**: No. 665 Youdian Road, Andong Town, Hangzhou Bay New Area, Ningbo, Zhejiang 315327, China
- **Contact**: sales@begapunk.com · +86 183 6842 5342
- **Quality control**: Contact-seal tested passage by passage at 1.0 MPa; non-contact clearance-seal verified against engineered airflow and functional criteria
- **Commercial terms**: MOQ 1 unit · Catalog lead time 20 calendar days (custom up to 30 days) · 12-month warranty from receipt

---

## CAD & License Notice

- Software scripts (`tools/`) and structured index data (`catalog/models.json`) are licensed under the [MIT License](LICENSE).
- Downloadable STEP AP214 files and 2D PDF outline drawings are provided for nominal interface fit checks and machine integration reference only; they are not manufacturing drawings. Maximum published ratings do not establish suitability at every combined pressure/speed/duty-cycle point — please [contact our engineers](https://www.begapunk.com/contact.html) for application review.
