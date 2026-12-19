# SkinDiary – Product Backlog (User Stories)

Format: user story + acceptance criteria in BDD (Given / When / Then). Story points use the Fibonacci scale.

| Key | Epic | Story | SP | Priority |
|---|---|---|---|---|
| SD-1 | Accounts | As a new user, I want to register with my email and a password | 3 | Highest |
| SD-2 | Accounts | As a registered user, I want to log in with my email and password | 3 | Highest |
| SD-3 | Product Shelf | As a user, I want to add a product to my shelf (name, brand, type, date opened, months it lasts after opening) | 3 | Highest |
| SD-4 | Product Shelf | As a user, I want to edit or remove a product from my shelf | 2 | High |
| SD-5 | Product Shelf | As a user, I want to see a warning when a product is about to expire | 3 | High |
| SD-6 | Routines | As a user, I want to create a morning and an evening routine as an ordered list of products | 5 | Highest |
| SD-7 | Routines | As a user, I want to be warned when my routine contains products that should not be used together | 5 | Medium |
| SD-8 | Routines | As a user, I want to mark my morning or evening routine as done for today | 2 | High |
| SD-9 | Routines | As a user, I want to see my streak of days in a row with completed routines | 3 | Medium |
| SD-10 | Skin Log | As a user, I want to write a daily skin log with a rating from 1 to 5, tags (dry, oily, breakout, redness) and a note | 3 | Highest |
| SD-11 | Skin Log | As a user, I want to see a calendar of my past logs and completed routines | 5 | Medium |
| SD-12 | Product Shelf | As a user, I want to mark how a product works for me (works well / no effect / breaks me out) | 2 | Medium |
| SD-13 | Product Catalog | As an admin, I want to manage a shared catalog of products with their key ingredients | 3 | High |
| SD-14 | Product Catalog | As a user, I want to search the catalog and add a product to my shelf from it | 3 | Medium |
| SD-15 | Reminders | As a user, I want to set a reminder time for my morning and evening routine | 5 | Low |

## SD-1: Register with my email and a password
**Epic:** Accounts · **Story points:** 3 · **Priority:** Highest

**As a** new user, **I want** to register with my email and a password, **so that** I can keep my own private skincare diary.

**Acceptance criteria**
- **Given** I am not registered
- **When** I submit a valid email and a password of at least 8 characters
- **Then** my account is created and I can log in

## SD-2: Log in with my email and password
**Epic:** Accounts · **Story points:** 3 · **Priority:** Highest

**As a** registered user, **I want** to log in with my email and password, **so that** only I can see and change my diary.

**Acceptance criteria**
- **Given** I have an account
- **When** I enter my email and correct password
- **Then** I receive an access token and see my dashboard

## SD-3: Add a product to my shelf (name, brand, type, date opened, months it lasts after opening)
**Epic:** Product Shelf · **Story points:** 3 · **Priority:** Highest

**As a** user, **I want** to add a product to my shelf (name, brand, type, date opened, months it lasts after opening), **so that** I have all my skincare products in one place.

**Acceptance criteria**
- **Given** I am logged in
- **When** I add 'Gentle Cleanser', type 'cleanser', opened 01.12.2026, lasts 12 months
- **Then** the product appears on my shelf with its expiry date 01.12.2027

## SD-4: Edit or remove a product from my shelf
**Epic:** Product Shelf · **Story points:** 2 · **Priority:** High

**As a** user, **I want** to edit or remove a product from my shelf, **so that** my shelf shows only what I really use.

**Acceptance criteria**
- **Given** a product is on my shelf
- **When** I change its opened date or delete it
- **Then** the shelf shows the updated data or no longer shows the product

## SD-5: See a warning when a product is about to expire
**Epic:** Product Shelf · **Story points:** 3 · **Priority:** High

**As a** user, **I want** to see a warning when a product is about to expire, **so that** I do not put expired products on my skin.

**Acceptance criteria**
- **Given** a product expires in less than 30 days
- **When** I open my shelf
- **Then** the product is marked 'Expires soon', and products past the date are marked 'Expired'

## SD-6: Create a morning and an evening routine as an ordered list of products
**Epic:** Routines · **Story points:** 5 · **Priority:** Highest

**As a** user, **I want** to create a morning and an evening routine as an ordered list of products, **so that** I know exactly what to apply and in which order.

**Acceptance criteria**
- **Given** I have at least 3 products on my shelf
- **When** I create an evening routine: cleanser, serum, moisturizer
- **Then** the routine is saved with the steps in that order

## SD-7: Be warned when my routine contains products that should not be used together
**Epic:** Routines · **Story points:** 5 · **Priority:** Medium

**As a** user, **I want** to be warned when my routine contains products that should not be used together, **so that** I do not irritate my skin.

**Acceptance criteria**
- **Given** my evening routine already contains a product with retinol
- **When** I add a product with an exfoliating acid (AHA/BHA) to the same routine
- **Then** the system shows a warning about the conflict but still lets me save

## SD-8: Mark my morning or evening routine as done for today
**Epic:** Routines · **Story points:** 2 · **Priority:** High

**As a** user, **I want** to mark my morning or evening routine as done for today, **so that** I can track how regular I am.

**Acceptance criteria**
- **Given** I have a morning routine
- **When** I press 'Done' on it today
- **Then** today is marked as completed for the morning routine

## SD-9: See my streak of days in a row with completed routines
**Epic:** Routines · **Story points:** 3 · **Priority:** Medium

**As a** user, **I want** to see my streak of days in a row with completed routines, **so that** I stay motivated.

**Acceptance criteria**
- **Given** I completed my evening routine on each of the last 5 days
- **When** I open my dashboard
- **Then** I see 'Evening streak: 5 days'

## SD-10: Write a daily skin log with a rating from 1 to 5, tags (dry, oily, breakout, redness) and a note
**Epic:** Skin Log · **Story points:** 3 · **Priority:** Highest

**As a** user, **I want** to write a daily skin log with a rating from 1 to 5, tags (dry, oily, breakout, redness) and a note, **so that** I can notice what makes my skin better or worse.

**Acceptance criteria**
- **Given** I am logged in
- **When** I save today's log with rating 3, tag 'breakout' and a note
- **Then** the log is saved for today and I can edit it until midnight

## SD-11: See a calendar of my past logs and completed routines
**Epic:** Skin Log · **Story points:** 5 · **Priority:** Medium

**As a** user, **I want** to see a calendar of my past logs and completed routines, **so that** I can look back at how my skin changed.

**Acceptance criteria**
- **Given** I have logs for the last 2 weeks
- **When** I open the calendar view
- **Then** each day shows its rating and whether routines were done

## SD-12: Mark how a product works for me (works well / no effect / breaks me out)
**Epic:** Product Shelf · **Story points:** 2 · **Priority:** Medium

**As a** user, **I want** to mark how a product works for me (works well / no effect / breaks me out), **so that** I remember which products to buy again and which to avoid.

**Acceptance criteria**
- **Given** a product is on my shelf
- **When** I mark it as 'breaks me out'
- **Then** the product shows a red label and appears in my 'Avoid' list

## SD-13: Manage a shared catalog of products with their key ingredients
**Epic:** Product Catalog · **Story points:** 3 · **Priority:** High

**As an** admin, **I want** to manage a shared catalog of products with their key ingredients, **so that** users can add products quickly and conflict warnings have data to work with.

**Acceptance criteria**
- **Given** I am logged in as admin
- **When** I add a product with the ingredient 'retinol'
- **Then** the product appears in the catalog and is used in conflict checks

## SD-14: Search the catalog and add a product to my shelf from it
**Epic:** Product Catalog · **Story points:** 3 · **Priority:** Medium

**As a** user, **I want** to search the catalog and add a product to my shelf from it, **so that** I do not have to type all the details myself.

**Acceptance criteria**
- **Given** the catalog contains 'Hydrating Toner'
- **When** I search 'toner' and press 'Add to my shelf'
- **Then** the product is added to my shelf and I only enter the date opened

## SD-15: Set a reminder time for my morning and evening routine
**Epic:** Reminders · **Story points:** 5 · **Priority:** Low

**As a** user, **I want** to set a reminder time for my morning and evening routine, **so that** I do not forget my skincare.

**Acceptance criteria**
- **Given** I set the evening reminder to 21:30
- **When** it is 21:30 and I have not marked the evening routine as done
- **Then** I receive a reminder notification
