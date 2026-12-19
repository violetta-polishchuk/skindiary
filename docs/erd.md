# SkinDiary – Database ERD

![ERD](erd.png)

**Implemented in Sprint 1:** `users`, `products` (Alembic migrations `0001_users`, `0002_products`).
**Planned for Sprints 2–3:** routines, routine steps and completions (SD-6 – SD-9), skin logs (SD-10, SD-11), shared catalog with ingredients and conflict rules (SD-7, SD-13, SD-14), product effect (SD-12), reminders (SD-15).

Source of the picture: [erd.dot](erd.dot) (Graphviz). The same model as a Mermaid diagram (rendered by GitHub):

```mermaid
erDiagram
    users ||--o{ products : ""
    users ||--o{ routines : ""
    routines ||--|{ routine_steps : ""
    products ||--o{ routine_steps : ""
    routines ||--o{ routine_completions : ""
    users ||--o{ skin_logs : ""
    catalog_products |o--o{ products : ""
    catalog_products ||--o{ catalog_product_ingredients : ""
    ingredients ||--o{ catalog_product_ingredients : ""
    ingredients ||--o{ ingredient_conflicts : ""
    users {
        int id PK
        varchar email UK
        varchar password_hash
        enum role
        timestamptz created_at
    }
    products {
        int id PK
        int owner_id FK
        varchar name
        varchar brand
        enum type
        date opened_on
        int months_after_opening
        int catalog_product_id FK
        enum_planned effect
    }
    routines {
        int id PK
        int owner_id FK
        enum time_of_day
        time reminder_time
    }
    routine_steps {
        int id PK
        int routine_id FK
        int product_id FK
        int position
    }
    routine_completions {
        int id PK
        int routine_id FK
        date done_on UK
    }
    skin_logs {
        int id PK
        int owner_id FK
        date log_date UK
        int_1_5 rating
        varchar_array tags
        text note
    }
    catalog_products {
        int id PK
        varchar name
        varchar brand
        enum type
    }
    ingredients {
        int id PK
        varchar name UK
        varchar group
    }
    catalog_product_ingredients {
        int catalog_product_id PK
        int ingredient_id PK
    }
    ingredient_conflicts {
        int ingredient_a_id PK
        int ingredient_b_id PK
        text reason
    }
```

## Relationships

| From | To | Cardinality | Meaning |
|---|---|---|---|
| users | products | 1 – 0..* | A user owns many products on their shelf |
| users | routines | 1 – 0..2 | At most one morning and one evening routine |
| routines | routine_steps | 1 – 1..* | A routine is an ordered list of steps |
| products | routine_steps | 1 – 0..* | A product can be used in several routines |
| routines | routine_completions | 1 – 0..* | One row per day the routine was done (streaks) |
| users | skin_logs | 1 – 0..* | One skin log per user per day |
| catalog_products | products | 0..1 – 0..* | A shelf product may come from the shared catalog |
| catalog_products ↔ ingredients | catalog_product_ingredients | many-to-many | Key ingredients of each catalog product |
| ingredients | ingredient_conflicts | pairs | Ingredients that should not be used together |
