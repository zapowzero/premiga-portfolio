# Premiga Pengtap (Proud)

Digital Media Engineering student (International Program) at **Khon Kaen University**, graduating 2028.
I'm working towards **data analysis and data engineering**. I like turning messy real-world data into findings people can use, and I've led two student teams as project manager, so I'm used to gathering requirements and working with clients.

**Looking for:** a Data Analyst / Data Engineering internship.
**Start here:** data analysis → [`Road accident analysis`](data/road-accident-analysis/) · data engineering → [`Thai Air Quality ELT pipeline`](data/thai-air-quality-elt/)
**Contact:** [premiga.peng@gmail.com](mailto:premiga.peng@gmail.com)

---

## Skills

| Area | Tools |
|---|---|
| Data | Python, SQL, DuckDB, ELT pipelines, data quality checks, pandas, NumPy, Matplotlib, scikit-learn, Google Colab |
| Cloud (AWS Academy labs) | S3, Glue, Athena, Redshift |
| Software | JavaScript, REST API, Django, SQLite, HTML/CSS, Tkinter, Git |
| Data modelling & analysis | ER diagrams, Data Flow Diagrams, Context Diagrams |
| Product & teamwork | Requirements (functional / non-functional), product backlog, Agile Scrum, user scenarios, personas, Figma, Lark |

---

## Data projects

### Thai Air Quality ELT Pipeline 🌫️
An end-to-end **ELT pipeline** that collects hourly PM2.5 data for 4 Thai provinces (Bangkok, Khon Kaen, Bueng Kan, Chiang Mai) and turns it into daily summaries checked against Thailand's 24-hour PM2.5 standard (37.5 µg/m³).
- **Extract:** calls the Open-Meteo Air Quality API and saves every response unchanged as a timestamped JSON file (raw landing zone)
- **Load:** loads raw JSON into DuckDB; re-runs skip files already loaded (**idempotent**)
- **Transform:** SQL models in layers, raw → staging → mart: unnests JSON, keeps only the latest version of each hour with `row_number()` (**deduplication**), drops nulls and forecast hours, then builds daily averages with over-standard and incomplete-day flags
- **Data quality:** 5 automated checks (range, duplicates, missing provinces, freshness); the pipeline stops if any check fails
- Finding: Bangkok's daily average rose from 19.5 to 40.6 µg/m³ over 4 days, going over the standard on the latest (still incomplete) day; Bueng Kan stayed around 10

**Tech:** Python · DuckDB · SQL (window functions, JSON) · REST API  →  [`data/thai-air-quality-elt/`](data/thai-air-quality-elt/)

### Road accident analysis: US Accidents (Kaggle, 2016–2023) 📊
Two questions answered from a large real-world dataset: *Where do accidents happen?* and *Which road features are linked to high-impact accidents?*
- Loads only the columns needed from the full CSV and compares road-feature shares between high-impact (Severity 3–4) and low-impact (Severity 1–2) accidents
- Finding: junctions make up **40.6%** of road-feature flags in high-impact accidents but only **14.6%** in low-impact ones
- Each analysis has a one-page summary report with findings, recommendations and limitations

**Tech:** Python · pandas · NumPy · Matplotlib  →  [`data/road-accident-analysis/`](data/road-accident-analysis/)

<img src="data/road-accident-analysis/comparison%20of%20severe%20vs%20minor%20accidents%20by%20road%20feature.png" width="600" alt="Severe vs minor accidents by road feature">

### Machine learning exercises 
Compared Naive Bayes, Decision Tree, Linear SVC and SGD classifiers, an MLP classifier, and linear regression models (MSE comparison).

**Tech:** Python · scikit-learn · Google Colab  →  [`data/machine-learning/`](data/machine-learning/)

---

## Web & API project

### Na-Dee: Cassava Water Management Advisor
Matches a farmer's field details to DSSAT crop-simulation scenarios.

**My contribution:** `/api/match` with input validation, a planting-check API built on Open-Meteo data, and the scenario data schema and auto-loading.
**Tech:** JavaScript · Netlify Functions · REST API · JSON  →  [Repository](https://github.com/tsukishima-yuji/na-dee-project)

---

## Team projects (Project Manager)

### MON And The Kids: Attendance & Leave Management System
*EN842016 Agile Software Engineering · team of 6 · 2025*

A web-based system that replaces manual attendance and leave processes, with role-based access, check-in/check-out with late detection, and a leave request and approval workflow.

**My role: Project Manager**
- Ran client meetings, gathered requirements and collected client feedback
- Set the goal for each sprint, split tasks across the team and led team meetings
- Wrote the functional and non-functional requirements and the product backlog
- Drew the **Context Diagram, Data Flow Diagram (DFD) and ER Diagram**
- Helped with the Figma design, user scenarios and test scenarios

📄 [Final report](team-projects/mon-and-the-kids/final-report.pdf) · 📄 [Software testing document](team-projects/mon-and-the-kids/software-testing.pdf)

### DigiMedia Guide: Introduction to Digital Media Engineering website
*EN842017 Digital Media Studio 4 · team of 6 · Agile Scrum over 3 sprints · 2025*

A website that introduces the Digital Media Engineering program to prospective students.

**My role: Project Manager**
- Worked with the client and gathered requirements
- Set sprint goals, scheduled and led meetings, tracked progress and wrote work summaries
- Created the personas and co-created the user journey map
- Drew the **Data Flow Diagram (DFD) and ER Diagram**
- Helped write test cases and led the Sprint Retrospective discussions

📄 [Final report](team-projects/digimedia-guide/final-report.pdf)

---

## Software projects

### CMS: Company Management System (desktop app)
*Interactive Programming · team of 3*

Employee login and registration, contact list, request and approval, and an IT helpdesk with role-based access. Passwords are hashed with PBKDF2.

**My role:** GUI, login page, main page and helpdesk.
**Tech:** Python · Tkinter · JSON storage  →  [`software/company-management-system/`](software/company-management-system/)

### Paralympic Athletes: Django web app
*DME Studio 3 · team project*

A site for browsing, searching and managing Paralympic athletes and events, with staff login, CRUD, pagination and automated tests.

**My role:** Visual design of the whole site: layout, typography and imagery.
**Tech:** Django · SQLite · HTML/CSS  →  [`software/paralympic-django/backend/`](software/paralympic-django/backend/)

### Redesign of The Urban Green Scene (UX/UI)
*EN843301 User Interface and User Experience Design · team of 7*

**My role:** Interaction design and UI components.
📄 [Final report](team-projects/urban-green-scene-redesign/final-report.pdf)

---

## Certification

- **AWS Academy Graduate: Data Engineering** (Oct 2026, 40 hours): [verify on Credly](https://www.credly.com/go/GyhAZTtF)
