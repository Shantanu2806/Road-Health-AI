<div align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=34&pause=1000&color=2563EB&center=true&vCenter=true&width=720&lines=Road+Health+AI;Autonomous+Road+Damage+Assessment;YOLOv8+%2B+GIS+Mapping+%2B+Smart+Ticketing;Municipal+Infrastructure+Governance" alt="Road Health AI Typing Banner" />
</div>

<p align="center">
  <strong>An End-to-End Deep Learning &amp; GIS Platform for Automated Pavement Distress Detection, Quantitative Health Scoring, and Municipal Repair Governance</strong>
</p>

<p align="center">
  <a href="https://github.com/Shantanu2806/Road-Health-AI/graphs/contributors">
    <img src="https://img.shields.io/github/contributors/Shantanu2806/Road-Health-AI.svg?style=for-the-badge&color=2563EB" alt="Contributors" />
  </a>
  <a href="https://github.com/Shantanu2806/Road-Health-AI/network/members">
    <img src="https://img.shields.io/github/forks/Shantanu2806/Road-Health-AI.svg?style=for-the-badge&color=F59E0B" alt="Forks" />
  </a>
  <a href="https://github.com/Shantanu2806/Road-Health-AI/stargazers">
    <img src="https://img.shields.io/github/stars/Shantanu2806/Road-Health-AI.svg?style=for-the-badge&color=EAB308" alt="Stars" />
  </a>
  <a href="https://github.com/Shantanu2806/Road-Health-AI/issues">
    <img src="https://img.shields.io/github/issues/Shantanu2806/Road-Health-AI.svg?style=for-the-badge&color=EF4444" alt="Issues" />
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/React_18-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React 18" />
  <img src="https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white" alt="Vite" />
  <img src="https://img.shields.io/badge/YOLOv8-00599C?style=for-the-badge&logo=python&logoColor=white" alt="YOLOv8" />
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white" alt="Tailwind CSS" />
  <img src="https://img.shields.io/badge/Leaflet_GIS-199900?style=for-the-badge&logo=leaflet&logoColor=white" alt="Leaflet" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
</p>

<div align="center">
  <img src="https://skillicons.dev/icons?i=python,fastapi,pytorch,react,vite,tailwind,sqlite,git,github&perline=9" alt="Core Tech Stack" />
</div>

<p align="center">
  <a href="#-about-the-project">Overview</a> &bull;
  <a href="#-core-capabilities">Features</a> &bull;
  <a href="#%EF%B8%8F-system-architecture">Architecture</a> &bull;
  <a href="#-pavement-defect-taxonomy--scoring-engine">Scoring Engine</a> &bull;
  <a href="#-maintenance-ticket-lifecycle--territorial-dispatch">Ticketing</a> &bull;
  <a href="#-role-based-governance-model">Governance</a> &bull;
  <a href="#-restful-api-directory">API Directory</a>
</p>

---

## 🚀 About the Project

Traditional municipal road maintenance relies on manual visual surveys—a slow, subjective process hindered by inconsistent severity grading, paper-based contractor coordination, delayed repair turnaround, and zero real-time visibility for citizens.

**Road Health AI** transforms pavement infrastructure governance into an autonomous, data-driven pipeline. Citizens, field inspectors, contractors, and municipal administrators collaborate on a single platform powered by **YOLOv8 computer vision**, **deterministic health scoring**, **live GPS camera geo-tagging**, **interactive GIS mapping**, **official PDF work order generation**, and **automated territorial contractor dispatch**.

> [!IMPORTANT]
> Built on the international **RDD2022 (Road Damage Dataset)** taxonomy, the platform bridges the gap between AI defect detection and real-world municipal action—automatically converting severe road damage into tracked maintenance work orders with spatial duplicate detection and SLA deadline monitoring.

---

## ✨ Core Capabilities

| Capability | Description |
| :--- | :--- |
| **📸 Live Camera Capture & IO Tagging** | In-browser WebRTC camera viewfinder with front/rear switching, automatic GPS coordinate locking, OpenStreetMap Nominatim reverse geocoding, and permanent canvas watermarking with location and timestamp. |
| **🧠 Dual YOLOv8 Detection Ensemble** | Combines a primary RDD2022-trained YOLOv8 model with a specialized pothole cavity detector, unified via Non-Maximum Suppression (NMS) and containment-based box merging with tunable confidence thresholds (0.15–0.60). |
| **⚖️ Explainable 0–100 Health Scoring** | Converts detected defect counts, structural severity weights, and pixel surface coverage into a deterministic Road Health Score, Damage Index, and categorical condition tier (*Good*, *Fair*, *Poor*, *Critical*). |
| **🔍 Interactive Before/After Slider** | Drag-to-compare split visualizer on inspection results allowing reviewers to inspect raw asphalt imagery side-by-side against AI bounding-box overlays. |
| **🗺️ Public GIS Road Damage Map** | Full-screen Leaflet map displaying color-coded condition pins across city wards with privacy-safe popups showing scores, defect counts, and timestamps without exposing reporter PII. |
| **🎫 Automated Maintenance Ticketing** | Auto-generates sequential work orders for inspections scoring 60 or below, calculates priority with rationale, detects nearby duplicates within 50m / 30 days, and tracks repairs from submission to admin sign-off. |
| **📄 Official PDF Work Orders** | Programmatically generates single-page ReportLab inspection & work order PDFs embedding health metrics, GPS coordinates, assigned contractor details, annotated imagery, and repair directives. |
| **📧 Territorial Alert & SMTP Audit** | Matches normalized addresses (including Devanagari transliteration) against contractor service zones, dispatches HTML + PDF alert emails asynchronously, and logs every transmission for admin audit. |
| **🔐 Multi-Tier RBAC & OTP Recovery** | Supports email/password JWT authentication, Google OAuth 2.0, admin-gated contractor onboarding with OTP verification, and a 3-step self-service OTP password reset flow. |

---

## 🏛️ System Architecture

The platform follows a clean, three-tier decoupled architecture separating presentation, AI/governance services, and relational persistence:

| Tier | Technologies | Responsibilities |
| :--- | :--- | :--- |
| **Presentation Tier** | React 18, Vite, Tailwind CSS, React-Leaflet, Recharts, Lucide Icons | Role-aware portals for Citizens, Contractors, and Administrators; live WebRTC camera capture; interactive GIS damage map; ticket lifecycle management; and analytics dashboards. |
| **Application & AI Tier** | FastAPI, Uvicorn, Ultralytics YOLOv8, PyTorch, Pillow, ReportLab, httpx | JWT & Google OAuth authentication; dual-model YOLOv8 inference; deterministic scoring engine; Haversine duplicate detection; territorial contractor routing; PDF generation; and async TLS SMTP dispatch. |
| **Persistence & Media Tier** | SQLite, SQLAlchemy ORM, Local Static Asset Store | ACID-compliant storage for users, analyses, maintenance tickets, repair submissions, status audit trails, and email logs alongside original uploads, annotated images, repair proofs, and PDFs. |

---

## 🏷️ Pavement Defect Taxonomy & Scoring Engine

### RDD2022 Structural Defect Classes

| Class Code | Defect Classification | Engineering Description | Severity Weight |
| :---: | :--- | :--- | :---: |
| **D00** | **Longitudinal Crack** | Cracks running parallel to traffic flow, indicating early sub-base settlement or joint fatigue. | **1.0** |
| **D10** | **Transverse Crack** | Cracks running perpendicular to the roadway centerline caused by thermal contraction. | **1.5** |
| **D20** | **Alligator Crack** | Interconnected polygonal fatigue cracking resembling reptile scales; signals structural base failure. | **2.5** |
| **D40** | **Pothole** | Bowl-shaped structural cavities formed by water infiltration and asphalt displacement. | **3.0** |

### Quantitative Health Scoring Methodology

1. **Damage Index (DI):** Calculated as the sum across all detected defects of each defect's structural severity weight multiplied by its model confidence score.
2. **Surface Distress Coverage (%):** Total bounding-box pixel area divided by total image area, expressed as a percentage and capped at 100%.
3. **Road Health Score (0–100):** Computed by subtracting three times the Damage Index and 1.2 times the Surface Coverage percentage from 100, bounded strictly between 0 and 100.

### Condition Tiers & Operational Severity

| Health Score | Condition Tier | Damage Index Severity | Operational Action |
| :---: | :--- | :--- | :--- |
| **81 – 100** | 🟢 **Good** | Low *(DI &lt; 5)* | Routine periodic monitoring. |
| **61 – 80** | 🟡 **Fair** | Medium *(5 &le; DI &le; 12)* | Preventive surface sealing scheduled. |
| **31 – 60** | 🟠 **Poor** | High *(DI &gt; 12)* | Priority patching, auto-ticket creation, and contractor alert dispatch. |
| **0 – 30** | 🔴 **Critical** | High *(DI &gt; 12)* | Immediate emergency intervention and high-priority work order dispatch. |

---

## 🎫 Maintenance Ticket Lifecycle & Territorial Dispatch

```mermaid
flowchart LR
    A["AI Inspection (Score <= 60)"] --> B["Reported (Auto-Ticket)"]
    B --> C["Verified (Admin Review)"]
    C --> D["Assigned (Contractor + SLA)"]
    D --> E["In Progress (Field Work)"]
    E --> F["Repair Submitted (After Photo)"]
    F -->|Approved| G["Resolved"]
    F -->|Rejected| E
```

### Intelligent Dispatch & Governance Rules

- **Priority Escalation:** Tickets are initialized as *Critical* (0–30), *High* (31–45), or *Medium* (46–60) and automatically upgraded one tier when the Damage Index exceeds 15, accompanied by an explainable priority rationale.
- **Spatial Duplicate Detection:** Uses Haversine distance calculations to flag open tickets within **50 meters** and **30 days**, allowing administrators to merge redundant complaints into a primary work order.
- **4-Tier Territorial Contractor Routing:** Normalizes inspection addresses (with built-in Devanagari transliteration for regional localities) and matches active, approved contractors in strict priority order:
  1. **Tier 1:** Specific Sub-City Area Match
  2. **Tier 2:** City Match Fallback
  3. **Tier 3:** State Match Fallback
  4. **Tier 4:** Global Active Contractors
- **Overdue SLA Monitoring:** Tracks assigned deadlines and automatically dispatches one-time overdue warning emails to contractors when work orders pass their target completion date.

---

## 👥 Role-Based Governance Model

| Platform Capability | Public User | Approved Contractor | Municipal Administrator |
| :--- | :---: | :---: | :---: |
| Live Camera Capture &amp; IO Geo-Tagging | ✅ | ✅ | ✅ |
| Road Image Upload &amp; AI Inspection | ✅ | ✅ | ✅ |
| View Own Inspection History &amp; PDFs | ✅ | ✅ | ✅ |
| View System-Wide Inspection Audits | ❌ | ✅ | ✅ |
| Public GIS Road Damage Map | ✅ | ✅ | ✅ |
| Configure Territorial Service Zone | ❌ | ✅ | ❌ |
| Priority Repair Queue &amp; Proof Upload | ❌ | ✅ | ✅ |
| Verify, Assign &amp; Merge Tickets | ❌ | ❌ | ✅ |
| Approve, Reject &amp; Add Contractors | ❌ | ❌ | ✅ |
| Export CSV Reports &amp; Audit Email Logs | ❌ | ❌ | ✅ |

---

## 🗄️ Relational Data Architecture

<details>
<summary><strong>Click to expand the 6-table SQLite relational schema overview</strong></summary>

| Table | Core Purpose | Key Attributes Tracked |
| :--- | :--- | :--- |
| **users** | Multi-role identity &amp; contractor governance | Email, bcrypt password hash, role (`user`, `contractor`, `admin`), Google ID, active/approval status, OTP verification, password reset tokens, and contractor service area (`service_state`, `service_city`, `service_area`). |
| **analyses** | Road inspection records &amp; AI outputs | User ownership, timestamp, GPS coordinates, location name, original &amp; annotated image paths, JSON defect detections, Damage Index, coverage percentage, severity, Road Health Score, and condition label. |
| **maintenance_tickets** | Work orders &amp; SLA tracking | Sequential ticket ID (`RH-YYYY-NNNN`), linked analysis, status, priority &amp; rationale, assigned &amp; suggested contractor IDs, deadline, road importance, duplicate reference, and overdue notification flag. |
| **repair_submissions** | Contractor repair proof &amp; QA review | Linked ticket, submitting contractor, submission timestamp, after-repair photo path, field notes, review status (`Pending`, `Approved`, `Rejected`), reviewer, and rejection reason. |
| **ticket_status_history** | Immutable work order audit trail | Linked ticket, actor ID, transition timestamp, previous status, new status, and audit notes. |
| **email_logs** | Automated notification &amp; SMTP audit | Timestamp, recipient email, subject, delivery status (`sent`, `failed`), diagnostic message, health score, and linked analysis ID. |

</details>

---

## 🔌 RESTful API Directory

<details>
<summary><strong>Click to expand the complete FastAPI endpoint catalog</strong></summary>

| Domain | Method &amp; Endpoint | Access Level | Functional Description |
| :--- | :--- | :--- | :--- |
| **System** | GET `/health` | Public | Verifies backend service health and API version. |
| **Auth** | POST `/auth/register` | Public | Registers users or pending contractors with territorial fields. |
| **Auth** | POST `/auth/login` | Public | Authenticates credentials and issues a role-embedded JWT token. |
| **Auth** | GET `/auth/me` | Authenticated | Returns the active user profile and role permissions. |
| **Recovery** | POST `/auth/forgot-password`, `/auth/verify-reset-otp`, `/auth/reset-password` | Public | Executes the 3-step 6-digit OTP password reset workflow. |
| **OAuth** | GET `/auth/google`, `/auth/google/callback` | Public | Handles Google OAuth 2.0 sign-in and account provisioning. |
| **Inspection** | POST `/analyze` | Authenticated | Runs dual YOLOv8 inference, scoring, annotation, and auto-ticketing. |
| **Inspection** | GET `/history`, GET `/analyses/{id}` | Authenticated | Retrieves role-scoped inspection history and individual reports. |
| **Alerts** | POST `/analyses/{id}/resend-alert` | Authenticated | Manually triggers damage alert email &amp; PDF dispatch. |
| **GIS Map** | GET `/map/markers` | Public | Returns geo-tagged inspection pins without exposing user PII. |
| **Contractor** | PUT `/contractor/profile`, GET `/contractor/dashboard-data` | Contractor / Admin | Updates territorial service zone and fetches prioritized repair queues. |
| **Tickets** | GET `/tickets`, GET `/tickets/{id}` | Authenticated | Lists role-filtered tickets and returns full detail with history &amp; images. |
| **Workflow** | POST `/tickets/{id}/verify`, `/assign`, `/start`, `/reopen`, `/merge` | Role-Scoped | Drives ticket verification, contractor assignment, work start, reopen, and merge. |
| **Repairs** | POST `/tickets/{id}/submit-repair`, `/approve-repair`, `/reject-repair` | Contractor / Admin | Handles after-repair photo submission and admin QA approval/rejection. |
| **Analytics** | GET `/admin/tickets/overdue`, `/summary`, `/export-csv` | Admin Only | Surfaces overdue tickets, 30-day trends, and downloadable CSV exports. |
| **Admin** | GET `/admin/stats`, `/users`, `/contractors`, `/email-logs` | Admin Only | Provides system metrics, user/contractor governance, and SMTP audit logs. |
| **Admin Ops** | POST `/admin/users/{id}/toggle-status`, `/add-contractor`, `/test-smtp` | Admin Only | Toggles user status, provisions contractors, and tests live Gmail SMTP. |

</details>

---

## 🛠️ Deployment & Environment Overview

### Prerequisites
- **Python 3.10+** for the FastAPI service, SQLAlchemy ORM, and PyTorch / Ultralytics YOLOv8 inference pipeline.
- **Node.js 18+ &amp; npm** for the React 18 + Vite single-page application.
- **Environment Configuration:** Populate the backend environment file from the provided example template to set the JWT signing secret, optional Google OAuth client credentials, and Gmail SMTP App Password for live email &amp; PDF dispatch.

### Running Locally
1. **Backend API Service:** Install the Python packages specified in the backend requirements file and start the FastAPI server with Uvicorn on port 8000. Interactive Swagger documentation is exposed at `/docs`.
2. **Frontend Web Application:** Install the npm dependencies inside the frontend directory and launch the Vite development server on port 5173 (or compile the production bundle into static distribution assets).

> [!TIP]
> Email addresses ending in `@test.com` or `@example.com` are automatically handled in simulated dispatch mode—generating full HTML email previews and PDF work orders on disk without consuming external SMTP quotas during automated testing.

---

## 🧪 Verification & Quality Assurance

Every architectural layer is backed by automated verification suites:

| Suite | Scope Covered | Verification Outcome |
| :--- | :--- | :--- |
| **Scoring Engine Unit Tests** | Damage Index weights, coverage capping, severity thresholds, and score clipping bounds. | All unit assertions verified passing. |
| **FastAPI Pipeline Tests** | Health checks, JWT authentication, damaged &amp; clean road analysis, and history retrieval. | Full pipeline verified passing. |
| **Maintenance System E2E** | Auto-ticket creation, verification, assignment, repair proof submission, approval, duplicate merge, summary, and CSV export. | All 15 end-to-end checks passing. |
| **Territorial Assignment Flow** | Area-matched contractor ranking, status transitions, audit notes, and email logging. | Full workflow verified passing. |
| **Security &amp; Feature Suite** | RBAC enforcement, PII-safe GIS markers, history isolation, and alert triggers. | 24/24 checks passing. |
| **Frontend Production Build** | Vite bundling, Tailwind CSS compilation, and React module resolution. | Clean production build with zero errors. |

---

## 👥 Contributors & License

<div align="center">

| Contributor | Role | GitHub |
| :---: | :--- | :---: |
| **Shantanu Kaute** | Lead Developer — AI Pipeline, Backend &amp; System Architecture | [![GitHub](https://img.shields.io/badge/Shantanu2806-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Shantanu2806) |
| **Shyamal Dope** | Project Contributor — Testing, Field Validation &amp; Collaboration | [![GitHub](https://img.shields.io/badge/shyamaldope-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/shyamaldope) |
| **Tanvi Salagare** | Project Contributor — Testing, Regional Workflow &amp; Collaboration | [![GitHub](https://img.shields.io/badge/TanviSalagare-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/TanviSalagare) |
| **Vaishnavi** | Project Contributor — Testing, UI Verification &amp; Collaboration | [![GitHub](https://img.shields.io/badge/Vaishnavi2024380-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Vaishnavi2024380) |

<br />

<a href="mailto:kauteshantanu80@gmail.com">
  <img src="https://img.shields.io/badge/Email-kauteshantanu80%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
</a>

<br /><br />

Licensed under the **MIT License** — see the repository `LICENSE` file for details.

*If you find Road Health AI useful, consider giving the repository a ⭐ on GitHub!*

</div>
