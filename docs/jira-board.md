# SkinDiary – Jira board snapshot (19.12.2026)

The Jira project is private; this page is a snapshot of the board for reviewers.
Live board: https://violettapolishchukstudy.atlassian.net/jira/software/projects/SD/boards/1/backlog

## Sprint 1 – Setup & backend skeleton

| | |
|---|---|
| Dates | 19.12.2026 – 02.01.2027 (active) |
| Goal | Repository, CI pipeline, docs, backend skeleton with PostgreSQL, register/login (JWT) and product shelf with expiry dates |
| Committed | 9 issues, 23 story points |
| Completed | 9 issues, 23 story points |

| Key | Type | Summary | Epic | SP | Status |
|---|---|---|---|---|---|
| SD-1 | Story | Register with my email and a password | Accounts & Authentication | 3 | Done |
| SD-2 | Story | Log in with my email and password | Accounts & Authentication | 3 | Done |
| SD-3 | Story | Add a product to my shelf (name, brand, type, date opened, months it lasts after opening) | Product Shelf | 3 | Done |
| SD-4 | Story | Edit or remove a product from my shelf | Product Shelf | 2 | Done |
| SD-5 | Story | See a warning when a product is about to expire | Product Shelf | 3 | Done |
| SD-16 | Task | Set up repository and project structure | Project Setup & Documentation | 2 | Done |
| SD-17 | Task | Set up CI pipeline in GitHub Actions (lint, migrations, tests) | Project Setup & Documentation | 3 | Done |
| SD-18 | Task | Add user stories and UML Use Case diagram to /docs | Project Setup & Documentation | 2 | Done |
| SD-26 | Task | Add Use Case specifications, database ERD and OpenAPI export to /docs | Project Setup & Documentation | 2 | Done |

## Product backlog (next sprints)

| Key | Summary | Epic | SP | Status |
|---|---|---|---|---|
| SD-6 | Create a morning and an evening routine as an ordered list of products | Routines | 5 | To Do |
| SD-7 | Be warned when my routine contains products that should not be used together | Routines | 5 | To Do |
| SD-8 | Mark my morning or evening routine as done for today | Routines | 2 | To Do |
| SD-9 | See my streak of days in a row with completed routines | Routines | 3 | To Do |
| SD-10 | Write a daily skin log with a rating from 1 to 5, tags and a note | Skin Log | 3 | To Do |
| SD-11 | See a calendar of my past logs and completed routines | Skin Log | 5 | To Do |
| SD-12 | Mark how a product works for me (works well / no effect / breaks me out) | Product Shelf | 2 | To Do |
| SD-13 | Manage a shared catalog of products with their key ingredients | Product Catalog | 3 | To Do |
| SD-14 | Search the catalog and add a product to my shelf from it | Product Catalog | 3 | To Do |
| SD-15 | Set a reminder time for my morning and evening routine | Reminders | 5 | To Do |

## Epics

| Key | Epic | Issues |
|---|---|---|
| SD-19 | Accounts & Authentication | SD-1, SD-2 |
| SD-20 | Product Shelf | SD-3, SD-4, SD-5, SD-12 |
| SD-21 | Routines | SD-6, SD-7, SD-8, SD-9 |
| SD-22 | Skin Log | SD-10, SD-11 |
| SD-23 | Product Catalog | SD-13, SD-14 |
| SD-24 | Reminders | SD-15 |
| SD-25 | Project Setup & Documentation | SD-16, SD-17, SD-18, SD-26 |

## Workflow

To Do → In Progress → In Review → Done. Every branch and commit message references the Jira key (e.g. `feature/SD-1-SD-2-auth`, `SD-3: ...`).
