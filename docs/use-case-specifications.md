# SkinDiary – Use Case Specifications

Full textual specifications of the three most critical use cases from the [Use Case diagram](use-case-diagram.png).

---

## UC-1: Log in

| Field | Description |
|---|---|
| **ID / Name** | UC-1 Log in |
| **Related stories** | SD-1 (Register), SD-2 (Log in) |
| **Primary actor** | User (also Admin) |
| **Goal** | The actor gets access to their own private diary. |
| **Preconditions** | The actor has a registered account (UC "Register"). The actor is not logged in. |
| **Trigger** | The actor wants to use any feature of SkinDiary. |

**Main success scenario**

1. The actor opens the login screen.
2. The actor enters their email and password.
3. The system finds the account by email (case-insensitive).
4. The system checks the password against the stored bcrypt hash.
5. The system creates a JWT access token valid for 60 minutes.
6. The system returns the token; the client stores it and shows the actor's dashboard.

**Alternative / exception flows**

- **3a. No account with this email:** the system responds "Wrong email or password" (HTTP 401). The use case ends; no information is given about whether the email exists.
- **4a. Wrong password:** same response as 3a (HTTP 401).
- **2a. Empty or invalid fields:** the client shows a validation error; nothing is sent.
- **6a. Token later expires:** every protected request returns HTTP 401 and the actor must log in again.

**Postconditions**

- **Success:** the actor holds a valid token; every following request is made as this actor and can only see the actor's own data.
- **Failure:** no token is issued; no data is changed.

---

## UC-2: Add a product to my shelf

| Field | Description |
|---|---|
| **ID / Name** | UC-2 Manage my product shelf – add product |
| **Related stories** | SD-3 (Add), SD-5 (Expiry warning), SD-14 (Add from catalog) |
| **Primary actor** | User |
| **Goal** | Keep a list of the user's skincare products with their expiry dates. |
| **Preconditions** | The user is logged in (UC-1). |
| **Includes** | «include» Calculate expiry date |
| **Extended by** | «extend» Add product from catalog |

**Main success scenario**

1. The user chooses "Add product".
2. The user enters name, brand (optional), type (cleanser, toner, serum, moisturizer, sunscreen, mask, other), the date the product was opened and how many months it lasts after opening (PAO, 1–60).
3. The system validates the data.
4. The system saves the product and links it to the logged-in user.
5. The system **calculates the expiry date** (date opened + PAO months) and the status: `ok`, `expires_soon` (less than 30 days left) or `expired`.
6. The system shows the product on the shelf with its expiry date and status.

**Alternative / exception flows**

- **2a. Extension point "Add from catalog":** the user searches the shared catalog, picks a product and only enters the date opened; the other fields are filled from the catalog. Continue at step 3.
- **3a. Invalid data** (empty name, PAO outside 1–60, wrong date format): the system shows which field is wrong (HTTP 422); nothing is saved.
- **3b. Token missing or expired:** HTTP 401, the user is sent to UC-1.
- **5a. Product already expired:** the product is still saved and shown with the status `expired` (red label).

**Postconditions**

- **Success:** the product is stored and visible only to its owner, with expiry date and status.
- **Failure:** the shelf is unchanged.

---

## UC-3: Build a morning / evening routine

| Field | Description |
|---|---|
| **ID / Name** | UC-3 Build morning / evening routine |
| **Related stories** | SD-6 (Create routine), SD-7 (Conflict warning) |
| **Primary actor** | User |
| **Goal** | Know exactly which products to use and in which order. |
| **Preconditions** | The user is logged in (UC-1) and has at least one product on the shelf (UC-2). |
| **Includes** | «include» Check ingredient conflicts |

**Main success scenario**

1. The user chooses "Create routine" and picks the time of day (morning or evening).
2. The system shows the products from the user's shelf.
3. The user adds products as ordered steps (for example: cleanser → serum → moisturizer).
4. The system **checks ingredient conflicts** between all products in the routine, using the ingredients stored in the catalog (for example retinol together with AHA/BHA acids).
5. No conflict is found; the user saves the routine.
6. The system stores the routine with the steps in the chosen order and shows it on the dashboard.

**Alternative / exception flows**

- **4a. Conflict found:** the system shows a warning that names the two products and the reason ("retinol + exfoliating acid in the same routine can irritate the skin"). The user can remove a product (back to step 3) or save anyway (continue at step 6; the warning is stored with the routine).
- **2a. Shelf is empty:** the system asks the user to add a product first (UC-2); the use case ends.
- **3a. Expired product selected:** the system shows the `expired` label next to the step but allows it.
- **5a. A routine for this time of day already exists:** the system asks whether to replace it; if the user cancels, nothing is saved.

**Postconditions**

- **Success:** the routine is saved for the chosen time of day and can be marked as done (SD-8), which updates the streak (SD-9).
- **Failure:** no routine is saved; existing routines are unchanged.
