# Road Health AI — Autonomous Road Damage Assessment & Maintenance Governance Platform

[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18.0+-61DAFB.svg?style=flat-square&logo=react&logoColor=black)](https://react.dev)
[![Vite](https://img.shields.io/badge/Vite-5.0+-646CFF.svg?style=flat-square&logo=vite&logoColor=white)](https://vitejs.dev)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00599C.svg?style=flat-square&logo=python&logoColor=white)](https://docs.ultralytics.com)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-EE4C2C.svg?style=flat-square&logo=pytorch&logoColor=white)](https://pytorch.org)
[![Tailwind CSS](https://img.shields.io/badge/TailwindCSS-3.4+-38B2AC.svg?style=flat-square&logo=tailwind-css&logoColor=white)](https://tailwindcss.com)
[![Leaflet](https://img.shields.io/badge/Leaflet-GIS_Mapping-199900.svg?style=flat-square&logo=leaflet&logoColor=white)](https://leafletjs.com)
[![SQLite](https://img.shields.io/badge/SQLite-ACID_Database-003B57.svg?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org)

An end-to-end, deep learning-powered municipal infrastructure management platform engineered for automated pavement distress detection, quantitative road health scoring aligned with the international **RDD2022** taxonomy, live field camera geo-tagging, interactive GIS mapping, automated maintenance ticketing, and territorial contractor dispatch.

---

## Table of Contents

- [Executive Overview](#executive-overview)
- [System Architecture](#system-architecture)
- [Core Capabilities](#core-capabilities)
- [Pavement Defect Taxonomy & Scoring Methodology](#pavement-defect-taxonomy--scoring-methodology)
- [Maintenance Ticket Lifecycle & Territorial Dispatch](#maintenance-ticket-lifecycle--territorial-dispatch)
- [Role-Based Governance Model](#role-based-governance-model)
- [Data Architecture Overview](#data-architecture-overview)
- [API Endpoint Directory](#api-endpoint-directory)
- [Deployment & Setup Overview](#deployment--setup-overview)
- [Verification & Quality Assurance](#verification--quality-assurance)
- [License](#license)

---

## Executive Overview

Conventional municipal road monitoring depends on manual visual inspections—a slow, subjective process characterized by delayed repair cycles, fragmented contractor coordination, and limited public transparency.

**Road Health AI** modernizes road infrastructure governance through an integrated workflow:

1. **Automated Computer Vision Inspection:** Detects longitudinal cracks, transverse cracks, alligator cracking, and potholes using a dual YOLOv8 deep learning inference pipeline.
2. **Explainable Health Scoring:** Converts detected defect counts, structural severity weights, and surface coverage into a transparent **0–100 Road Health Score** with categorical condition tiers.
3. **Live Field Capture with IO Tagging:** Captures live pavement imagery directly from mobile or desktop cameras and permanently embeds GPS coordinates, reverse-geocoded street addresses, and timestamps onto the image.
4. **End-to-End Maintenance Ticketing:** Automatically generates prioritized maintenance work orders for damaged roads, detects nearby duplicate reports, routes tickets to matching regional contractors, and tracks repair proof through admin verification.
5. **Interactive GIS Mapping & Official PDF Work Orders:** Visualizes city-wide road health on a color-coded Leaflet map and generates publication-ready PDF inspection reports for field teams.

---

## System Architecture

The platform is structured into three decoupled layers communicating over RESTful JSON and multipart media endpoints:

| Architectural Layer | Technology Stack | Primary Responsibilities |
| :--- | :--- | :--- |
| **Presentation Layer** | React 18, Vite, Tailwind CSS, Leaflet, Recharts | Citizen upload & live camera portal, before/after comparison slider, interactive GIS damage map, ticket tracking views, contractor repair queue, and admin governance dashboard. |
| **Application & AI Gateway** | FastAPI, Uvicorn, Ultralytics YOLOv8, PyTorch, ReportLab | JWT authentication & Google OAuth, dual-model YOLOv8 inference with NMS merging, deterministic health scoring, automated ticket creation & duplicate detection, PDF work order generation, and async SMTP alerting. |
| **Persistence & Storage** | SQLite, SQLAlchemy ORM, Local Static Storage | ACID-compliant relational storage for users, road analyses, maintenance tickets, repair submissions, status audit trails, and email logs alongside raw, annotated, repair, and PDF assets. |

---

## Core Capabilities

### 1. Live Camera Field Capture & Geo-Tagging
- **In-Browser Viewfinder:** Real-time WebRTC camera stream supporting instant switching between front and rear mobile cameras, with native device camera fallback.
- **Automated Geolocation & Address Resolution:** Locks high-accuracy latitude and longitude coordinates and resolves street-level addresses via OpenStreetMap Nominatim reverse geocoding.
- **Permanent Canvas Watermark:** Stamps Road Health AI branding, formatted GPS coordinates, resolved street address, and inspection timestamp onto the captured image before submission.

### 2. Dual YOLOv8 Pavement Distress Detection
- **Ensemble Detection Pipeline:** Combines a primary RDD2022-trained YOLOv8 model with a specialized pothole detector, unified via Non-Maximum Suppression (NMS) and containment-based box merging.
- **Adjustable Confidence Threshold:** Allows inspectors to tune detection sensitivity between 0.15 and 0.60 depending on lighting and surface conditions.
- **Interactive Visual Inspection:** Provides a drag-to-compare Before/After split slider alongside raw and annotated bounding-box views.

### 3. Automated PDF Work Order Generation
- **Official ReportLab Documents:** Produces single-page Road Damage Assessment & Work Order PDFs containing the overall health score, severity metrics, GPS coordinates, assigned contractor details, embedded YOLOv8 visual evidence, itemized defect inventory, and municipal repair directives.

### 4. Interactive GIS Road Damage Map
- **Public Spatial Visibility:** Renders geo-pinned road inspections across city zones using color-coded condition markers (*Good*, *Fair*, *Poor*, *Critical*).
- **Privacy-Preserving Popups:** Displays road health metrics, defect counts, and timestamps without exposing reporter personal information.

### 5. Self-Service Account & Password Recovery
- **Multi-Channel Authentication:** Supports email/password sign-in, Google OAuth 2.0, and a 3-step OTP-verified password reset workflow with 10-minute token expiry.

---

## Pavement Defect Taxonomy & Scoring Methodology

### RDD2022 Defect Classes

| Class Code | Defect Type | Structural Description | Severity Weight |
| :---: | :--- | :--- | :---: |
| **D00** | Longitudinal Crack | Cracks running parallel to traffic flow, indicating early sub-base settlement. | **1.0** |
| **D10** | Transverse Crack | Cracks running perpendicular to the roadway centerline from thermal contraction. | **1.5** |
| **D20** | Alligator Crack | Interconnected polygonal fatigue cracking caused by structural base failure. | **2.5** |
| **D40** | Pothole | Bowl-shaped structural cavities caused by water infiltration and asphalt loss. | **3.0** |

### Deterministic Scoring Formula

1. **Damage Index (DI):** Sum of each detected defect's structural severity weight multiplied by its detection confidence.
2. **Surface Coverage (%):** Total bounding-box pixel area divided by total image pixel area, expressed as a percentage and capped at 100%.
3. **Road Health Score (0–100):** Calculated by deducting three times the Damage Index and 1.2 times the Surface Coverage percentage from 100, bounded between 0 and 100.

### Condition Tiers & Severity Mapping

| Health Score Range | Condition Tier | Damage Index Severity | Recommended Action |
| :---: | :--- | :--- | :--- |
| **81 – 100** | **Good** | Low (DI &lt; 5) | Routine periodic monitoring. |
| **61 – 80** | **Fair** | Medium (5 &le; DI &le; 12) | Preventive surface sealing scheduled. |
| **31 – 60** | **Poor** | High (DI &gt; 12) | Priority asphalt milling, patching, and auto-ticket dispatch. |
| **0 – 30** | **Critical** | High (DI &gt; 12) | Immediate emergency structural intervention and work order creation. |

---

## Maintenance Ticket Lifecycle & Territorial Dispatch

Every inspection scoring **60 or below** automatically generates a sequential maintenance ticket (e.g., *RH-2026-0001*) and enters a tracked governance workflow:

1. **Auto-Creation & Priority Assignment:** Assigns *Critical* (0–30), *High* (31–45), or *Medium* (46–60) priority, upgrading one tier when the Damage Index exceeds 15, and records a human-readable priority rationale.
2. **Spatial Duplicate Detection:** Uses Haversine distance calculations to flag open tickets within 50 meters and 30 days, enabling administrators to merge duplicate reports.
3. **4-Tier Territorial Contractor Matching:** Matches normalized inspection addresses (including Devanagari transliteration for regional localities) against contractor jurisdictions in priority order: **Specific Area Match**, **City Match**, **State Match**, and **Global Active Contractors**.
4. **Full Work Order Lifecycle:** Progresses through *Reported* &rarr; *Verified* &rarr; *Assigned* (with deadline and road importance) &rarr; *In Progress* &rarr; *Repair Submitted* (with after-repair photo proof) &rarr; *Resolved* (or *Rejected* for rework).
5. **Automated Notifications & Overdue Tracking:** Dispatches HTML email alerts with attached PDF work orders, tracks overdue deadlines, and logs every transmission in the audit trail.

---

## Role-Based Governance Model

| Platform Capability | Public User | Approved Contractor | Municipal Administrator |
| :--- | :---: | :---: | :---: |
| Live Camera Capture & Geo-Tagging | Yes | Yes | Yes |
| Road Image Upload & AI Assessment | Yes | Yes | Yes |
| Own Inspection History & Reports | Yes | Yes | Yes |
| System-Wide Inspection Audits | No | Yes | Yes |
| Public GIS Road Damage Map | Yes | Yes | Yes |
| Territorial Service Profile Management | No | Yes | No |
| Assigned Repair Queue & Proof Submission | No | Yes | Yes |
| Ticket Verification, Assignment & Merging | No | No | Yes |
| Contractor Account Approval & Provisioning | No | No | Yes |
| Maintenance Analytics & CSV Export | No | No | Yes |
| SMTP Diagnostics & Email Dispatch Audit | No | No | Yes |

---

## Data Architecture Overview

The relational SQLite database organizes operational data across six core tables:

| Table Name | Purpose & Key Stored Information |
| :--- | :--- |
| **users** | Stores user, contractor, and admin accounts, bcrypt password hashes, approval/OTP verification state, and contractor service jurisdictions (state, city, area). |
| **analyses** | Records each road inspection with timestamps, GPS coordinates, location names, original/annotated image paths, JSON defect detections, and health scores. |
| **maintenance_tickets** | Tracks sequential work order IDs, priority levels, contractor assignments, deadlines, road importance, duplicate links, and overdue notification flags. |
| **repair_submissions** | Stores contractor-uploaded post-repair photographs, completion notes, and administrator approval or rejection decisions. |
| **ticket_status_history** | Maintains an immutable audit log of every ticket status transition, timestamp, responsible actor, and review notes. |
| **email_logs** | Audits all automated damage alerts, ticket notifications, and password reset emails with delivery status and diagnostic details. |

---

## API Endpoint Directory

| Category | Method & Route | Access Level | Summary |
| :--- | :--- | :--- | :--- |
| **System** | GET `/health` | Public | Returns service health status and API version. |
| **Auth** | POST `/auth/register`, POST `/auth/login`, GET `/auth/me` | Public / Auth | Account registration (with contractor approval flow), JWT login, and profile retrieval. |
| **OAuth & Recovery** | GET `/auth/google`, POST `/auth/forgot-password`, POST `/auth/reset-password` | Public | Google OAuth 2.0 sign-in and 3-step OTP password reset workflow. |
| **Inspections** | POST `/analyze`, GET `/history`, GET `/analyses/{id}` | Authenticated | Runs AI road damage assessment, lists role-scoped history, and retrieves single reports. |
| **Alerts & Map** | POST `/analyses/{id}/resend-alert`, GET `/map/markers` | Auth / Public | Manually re-dispatches damage alerts and serves privacy-safe GIS map pins. |
| **Contractor** | PUT `/contractor/profile`, GET `/contractor/dashboard-data` | Contractor / Admin | Updates territorial service area and retrieves prioritized repair queues. |
| **Tickets** | GET `/tickets`, GET `/tickets/{id}`, POST `/tickets/{id}/verify`, POST `/tickets/{id}/assign` | Role-Scoped | Lists, inspects, verifies, and assigns maintenance work orders to contractors. |
| **Repairs** | POST `/tickets/{id}/start`, POST `/tickets/{id}/submit-repair`, POST `/tickets/{id}/approve-repair`, POST `/tickets/{id}/reject-repair` | Contractor / Admin | Manages field work start, after-repair photo submission, and admin verification. |
| **Ticket Ops** | POST `/tickets/{id}/reopen`, POST `/tickets/{id}/merge`, GET `/admin/tickets/overdue`, GET `/admin/tickets/summary`, GET `/admin/tickets/export-csv` | Admin | Reopens or merges duplicate tickets, monitors overdue items, and exports CSV reports. |
| **Admin** | GET `/admin/stats`, GET `/admin/users`, POST `/admin/users/{id}/toggle-status`, GET `/admin/contractors`, POST `/admin/add-contractor`, GET `/admin/email-logs`, POST `/admin/test-smtp` | Admin | System analytics, user/contractor governance, direct contractor provisioning, and SMTP testing. |

---

## Deployment & Setup Overview

### Prerequisites
- **Python 3.10+** for the FastAPI backend and PyTorch/Ultralytics YOLOv8 inference engine.
- **Node.js 18+ and npm** for the React + Vite frontend application.
- **Environment Configuration:** Copy the backend environment example file to configure the JWT secret key, optional Google OAuth credentials, and Gmail SMTP App Password for live email notifications.

### Running the Application
1. **Backend Service:** Install the Python dependencies listed in the backend requirements file and launch the FastAPI application with Uvicorn on port 8000. Interactive OpenAPI documentation is available at `/docs`.
2. **Frontend Application:** Install the Node dependencies inside the frontend directory and start the Vite development server on port 5173 (or build the production bundle into static assets).

---

## Verification & Quality Assurance

The repository includes automated unit, API, and end-to-end integration test suites:

- **Scoring Engine Unit Tests:** Verifies damage index, coverage capping, severity classification, and score clipping bounds.
- **FastAPI Pipeline Integration Tests:** Validates health checks, authenticated image analysis, zero-damage handling, and history retrieval.
- **Maintenance & Assignment E2E Suites:** Tests auto-ticket creation, territorial contractor matching, work order assignment, repair proof submission, admin approval, duplicate merging, and CSV export.
- **Frontend Production Build:** Verified clean compilation via Vite with zero bundling errors.

---

## License

This project is licensed under the **MIT License** — see the repository license file for full details.
