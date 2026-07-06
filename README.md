# OmniIngest Universal — Multi-Sector Expansion

**Role:** Product Owner & FRD Author | **Status:** In Progress  
**Author:** Nisar Ahmed — Healthcare Business Analyst, Bengaluru

---

## Where This Came From

The OmniIngest Clinical Engine solved the hospital data problem well. But the moment I started mapping the requirements, something became obvious: the same broken data problem that exists in hospital wards also exists in every other part of the healthcare ecosystem.

A pharmacy chain gets CSV exports from 40 different dispensing systems, none of which use the same field names. A diagnostics lab sends PDF reports with patient names formatted differently from how the hospital spells them. An insurance company receives claims data in a format that doesn't match what the hospital sent. Everyone is passing the same patient's data around in incompatible formats, and every handoff is a potential error.

OmniIngest Universal is the product roadmap response to that. It takes the core ingestion engine — the one that was built and validated for hospital workflows — and extends it to work across five sectors without changing how each sector does its job.

---

## The Five Sectors

The FRD covers each of these separately because each one has different data formats, different compliance requirements, and different user workflows.

**Hospital** — same as the core engine: OPD admissions, ward records, discharge summaries, billing.

**Pharma** — prescription feeds, dispensing logs, stock movements, adverse event reports. The key challenge here is matching patient identifiers across pharmacy and clinical records when both came from different source systems.

**Diagnostics** — lab results, imaging metadata, pathology reports. The data arrives in PDF, HL7, and sometimes proprietary XML formats. The adapter layer needs to normalize all of them.

**Insurance** — claims data, pre-authorization requests, rejection logs. The compliance requirements here go beyond DPDP into Insurance Regulatory and Development Authority guidelines.

**Public Health** — aggregated anonymized data for disease surveillance, vaccination tracking, population health reporting. Individual patient identifiers are removed before this data moves anywhere.

---

## What the FRD Covers

The Functional Requirements Document I'm writing for this expansion covers:

- Sector-specific data dictionaries: what fields exist in each sector, what they mean, and how they map to the common internal schema
- Cross-sector patient matching rules: how to link a pharmacy record and a hospital record that both belong to the same patient but use different ID formats
- Data flow specifications for each sector: where data comes from, what validation it goes through, and where it ends up
- Compliance requirements per sector: DPDP for all, plus sector-specific regulations where they apply

---

## Current Development Stage

The Phase 1 sandbox data is in place. The database schema is being built sector by sector, starting with Hospital and Pharma. The FRD is being written in parallel with the schema design, which is intentional — writing the requirement first forces me to be specific about what the system actually needs to do before anyone writes code.

---

**Nisar Ahmed** — Healthcare Business Analyst | [LinkedIn](https://www.linkedin.com/in/nisar-ahmed-8440763a3) | [Portfolio](https://nisar46.github.io/portfolio/)
