# Wiremit Transfer Service

A simple money transfer service developed as part of the Wiremit Graduate Trainee Engineering take-home practical assignment.

## 1. Project Overview

The Wiremit Transfer Service is a RESTful backend application that manages customers, recipients and money transfers. It was developed using Python, FastAPI and PostgreSQL, with a simple web interface for creating transfers.

The system demonstrates the basic workflow of a money transfer service, including customer registration, recipient management, transfer validation, automatic fee calculation, transfer processing and transaction status management.

When a transfer is submitted, the application:

1. Checks whether the customer exists.
2. Verifies that the selected recipient belongs to that customer.
3. Validates that the transfer amount is within the permitted limits.
4. Calculates the applicable transfer fee.
5. Calculates the total amount.
6. Saves the transfer with a PENDING status.
7. Returns the transfer details, including the customer and recipient information.

The project focuses on backend functionality, database design, API development, validation, automated testing and containerisation.

## 2. Engineering Focus and Motivation

I chose Backend Engineering because most of my previous project experience has been focused on frontend development.

Although I enjoy building user interfaces and creating good user experiences, I recognise that the backend is equally important in ensuring that an application works correctly and reliably.

I viewed this assignment as an opportunity to challenge myself, strengthen my backend development skills and gain practical experience in building an application that handles financial transactions.

My main areas of focus were:

- Designing a relational database and establishing relationships between records.
- Developing REST API endpoints using FastAPI.
- Implementing business rules and input validation.
- Calculating transfer fees accurately using decimal arithmetic.
- Testing API functionality and handling invalid requests.
- Containerising the application using Docker and Docker Compose.

Since this application handles money transfers, particular attention was given to accurate calculations, data validation and ensuring that customers can only transact with recipients registered under their accounts.

## 3. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python 3.13 | Main programming language |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM and data management |
| Pydantic | Request validation and response schemas |
| Pytest | Automated testing |
| SQLite | Isolated database for API tests |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Frontend functionality and API integration |
| Docker | Application containerisation |
| Docker Compose | Running the API and database together |
| Git and GitHub | Version control and source code management |
| GitHub Actions | Continuous integration |

## 4. System Features

### Customer Management
- Register new customers.
- Store customer names, National IDs and phone numbers.
- Prevent duplicate National IDs and phone numbers across customer records.

### Recipient Management
- Register recipients under existing customers.
- Associate recipients with their respective customers.
- Prevent duplicate recipient National IDs and phone numbers under the same customer.
- Allow the same recipient details to be registered by different customers.

### Transfer Management
- Create money transfers.
- Validate customer and recipient records.
- Ensure the recipient belongs to the customer initiating the transfer.
- Enforce minimum and maximum transfer amounts.
- Calculate transfer fees automatically.
- Calculate the total amount payable.
- Retrieve transfer details by ID.
- Cancel transfers that are still PENDING.
- Retrieve customer transfer history.
- Filter transfer history by status.

### Additional Functionality
- Database connectivity health check.
- Interactive API documentation through Swagger UI.
- Simple web interface for submitting transfers and viewing the returned transfer details.
- Automated unit and API tests.
- Docker-based application deployment.

## 5. Transfer Fee Calculation

The application applies a transfer fee of 3% of the transfer amount, subject to a minimum fee of USD 2.

**Fee calculation:**

`Fee = MAX(Transfer Amount × 0.03, 2.00)`

`Total = Transfer Amount + Fee`

### Fee calculation examples

| Transfer Amount | Transfer Fee | Total Amount |
|---:|---:|---:|
| $10.00 | $2.00 | $12.00 |
| $50.00 | $2.00 | $52.00 |
| $66.67 | $2.00 | $68.67 |
| $100.00 | $3.00 | $103.00 |
| $1,000.00 | $30.00 | $1,030.00 |

The application uses Python's `Decimal` type rather than ordinary floating-point arithmetic for monetary calculations. This helps avoid floating-point precision errors and ensures that fees and totals are rounded to two decimal places.

The permitted transfer amount is between USD 10 and USD 1,000.

## 6. API Design and Endpoints

The backend exposes REST API endpoints for managing customers, recipients and transfers.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/customers/` | Register a customer |
| POST | `/recipients/` | Register a recipient under a customer |
| GET | `/health` | Check API and database availability |
| POST | `/transfers/` | Create a new transfer |
| GET | `/transfers/{id}` | Retrieve a transfer by ID |
| PATCH | `/transfers/{id}/cancel` | Cancel a pending transfer |
| GET | `/customers/{id}/transfers` | Retrieve a customer's transfer history |

### Creating a transfer

The transfer endpoint accepts the following JSON request:

```json
{
  "customer_id": 1,
  "recipient_id": 1,
  "amount": 100
}
```

Before creating a transfer, the backend checks that:

- The customer exists.
- The recipient exists.
- The recipient belongs to the selected customer.
- The amount is not below USD 10 or above USD 1,000.

If validation succeeds, the system calculates the fee and total, saves the transfer and assigns it a PENDING status.

A successful request returns the transfer ID, customer details, recipient details, transfer amount, fee, total, status and creation timestamp.

Invalid requests return appropriate HTTP error responses.

### Retrieving a transfer

The endpoint:

`GET /transfers/{id}`

Retrieves an individual transfer using its ID. If the transfer does not exist, the API returns HTTP 404.

### Cancelling a transfer

The endpoint:

`PATCH /transfers/{id}/cancel`

Allows a transfer with a PENDING status to be cancelled.

The system changes the status to CANCELLED. Attempts to cancel a transfer that is not PENDING are rejected with HTTP 409 (Conflict).

### Customer transfer history

The endpoint:

`GET /customers/{id}/transfers`

Retrieves transfers associated with a particular customer, ordered from newest to oldest.

It also supports optional status filtering.

Example:

`GET /customers/1/transfers?status=PENDING`

This retrieves only pending transfers belonging to customer ID 1.

### API documentation

FastAPI automatically provides interactive API documentation through Swagger UI.

Once the application is running, access:

`http://127.0.0.1:8000/docs`

This allows API endpoints to be explored and tested directly through a browser.

## 7. Frontend Interface

A simple web interface was developed using HTML, CSS and JavaScript to demonstrate how a frontend application can interact with the backend API.

The interface allows a user to enter:

- Customer ID.
- Recipient ID.
- Transfer amount in USD.

When the form is submitted, JavaScript sends a POST request to the transfer API.

The interface displays the response returned by the backend, including:

- Transfer ID.
- Customer name and phone number.
- Recipient name and phone number.
- Transfer amount.
- Calculated transfer fee.
- Total amount.
- Transfer status.

It also displays validation errors returned by the API when a transfer request is unsuccessful.

The frontend communicates with the backend through HTTP requests using JavaScript's Fetch API.

The frontend files are located in the `frontend/` directory:

- `index.html` – page structure and transfer form.
- `style.css` – styling and responsive layout.
- `script.js` – form submission, API communication and response display.

The frontend is intentionally kept simple so that the main focus remains on backend functionality and business logic.

## 8. Database Design

The application uses PostgreSQL with three main relational tables: `customers`, `recipients` and `transfers`.

### Customers table

Stores customer information.

Fields include:

- `id` – primary key.
- `full_name` – customer's full name.
- `national_id` – unique customer National ID.
- `phone_number` – unique customer phone number.
- `created_at` – record creation timestamp.

National IDs and phone numbers are unique across all customer records.

### Recipients table

Stores recipient information and associates each recipient with a customer through a foreign key.

Fields include:

- `id` – primary key.
- `customer_id` – foreign key referencing the customer.
- `full_name` – recipient's full name.
- `national_id` – recipient's National ID.
- `phone_number` – recipient's phone number.
- `created_at` – record creation timestamp.

A composite uniqueness constraint is applied to `customer_id` and `national_id`, and another to `customer_id` and `phone_number`.

This ensures that duplicate recipient details cannot be registered under the same customer while allowing different customers to register the same recipient.

### Transfers table

Stores information about each money transfer.

Fields include:

- `id` – primary key.
- `customer_id` – foreign key referencing the customer.
- `recipient_id` – foreign key referencing the recipient.
- `amount` – requested transfer amount.
- `fee` – calculated transfer fee.
- `total` – amount plus transfer fee.
- `status` – current transfer status.
- `created_at` – transfer creation timestamp.

Foreign key relationships maintain referential integrity between customers, recipients and transfers.

### Database scripts

The `database/` directory contains:

- `schema.sql` – creates the database tables and constraints.
- `seed.sql` – inserts sample customers, recipients and transfers.
- `queries.sql` – contains SQL reporting queries.
- Migration scripts – apply database structure updates.

## 9. SQL Reporting Queries

The `database/queries.sql` file contains three reporting queries designed to demonstrate the use of SQL for transaction monitoring and customer reporting.

**Query 1: Pending transfers older than one hour**

Identifies transfers that have remained in PENDING status for more than one hour. The query includes customer and recipient information to make the transactions easier to identify.

**Query 2: Monthly transfer totals and fees per customer**

Groups transfer activity by customer and month, calculates the total transfer amounts and fees, and orders the results by the highest transfer amount.

**Query 3: Customers who have never sent a transfer**

Identifies registered customers who do not have any associated transfer records.

These queries demonstrate filtering, joins, aggregation, grouping and subqueries for extracting useful information from the database.

## 10. Running the Application Locally

### Prerequisites

- Python 3.13.
- PostgreSQL.
- Git.

### Step 1: Clone the repository

```bash
git clone https://github.com/AdeolaM-tech/wiremit-transfer-service.git
cd wiremit-transfer-service
```

### Step 2: Create a virtual environment

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Example:

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=wiremit_db
```

Replace the example password with your local PostgreSQL password.

The `.env` file contains local configuration and should not be committed to GitHub.

### Step 5: Create and initialise the database

Create a PostgreSQL database named `wiremit_db`.

Execute the SQL scripts in the following order:

1. `database/schema.sql`
2. `database/seed.sql`

### Step 6: Start the API

From the project root, run:

```powershell
uvicorn app.main:app --app-dir backend --reload
```

The backend will be available at:

`http://127.0.0.1:8000`

### Step 7: Open the frontend

Open `frontend/index.html` in a web browser.

Ensure the backend is running before submitting a transfer through the interface.

## 11. Running Automated Tests

The project uses Pytest for automated unit and API testing.

Run the tests from the project root:

```powershell
python -m pytest -v
```

The API tests use an isolated SQLite database so that automated testing does not affect the development PostgreSQL database.

The test suite contains 24 tests covering:

- Customer registration.
- Duplicate customer National ID validation.
- Duplicate customer phone number validation.
- Recipient registration.
- Recipient uniqueness per customer.
- Recipient ownership validation.
- Transfer creation.
- Minimum and maximum transfer amount validation.
- Transfer fee calculations.
- Transfer retrieval.
- Handling nonexistent transfers.
- Transfer cancellation.
- Rejection of cancellation for non-pending transfers.
- Customer transfer history.
- Filtering transfer history by status.
- Handling nonexistent customers.
- API health checking.

**Latest test results: 24 passed, 0 failed.**

## 12. Docker and Docker Compose

The application includes Docker configuration to simplify setup and allow the backend and database to run together in containers.

The project contains:

- `Dockerfile` – defines how the FastAPI application image is built.
- `docker-compose.yml` – defines and manages the API and PostgreSQL services.

Docker Compose starts the PostgreSQL database and FastAPI application, creates the required network and persistent database volume, and loads the database schema and sample records during initial database setup.

### Prerequisites

- Docker Desktop.
- Docker Compose.

### Start the application

From the project root, run:

```powershell
docker compose up --build
```

This builds the API image if necessary and starts both services.

Once the services are running, the API is accessible at:

`http://localhost:8000`

Health check:

`http://localhost:8000/health`

Interactive API documentation:

`http://localhost:8000/docs`

### Stop the application

```powershell
docker compose down
```

This stops and removes the containers while preserving the database volume.

### Docker verification

The Docker deployment was successfully tested locally using Docker Desktop and Docker Compose.

The verification confirmed that:

- The PostgreSQL image was downloaded successfully.
- The FastAPI application image built successfully.
- The database container started and became healthy.
- The database schema and sample records were loaded.
- The API container started successfully.
- The `/health` endpoint confirmed database connectivity.
- The interactive API documentation was accessible at `/docs`.

This confirmed that the application could run with its database using the provided Docker configuration.

## 13. Continuous Integration

The project includes a GitHub Actions workflow located at:

`.github/workflows/tests.yml`

The workflow is configured to run automated tests when changes are pushed or pull requests are made to the `master` or `main` branches.

Its main steps include:

1. Checking out the repository.
2. Setting up Python 3.13.
3. Installing the project dependencies.
4. Running the automated test suite.

This provides an automated way to check that the application continues to pass its tests when code changes are introduced.

## 14. Assumptions and Design Decisions

The following assumptions and rules were applied during development:

- All transfer amounts are denominated in USD.
- The minimum transfer amount is USD 10.
- The maximum transfer amount is USD 1,000.
- The transfer fee is 3%, subject to a minimum fee of USD 2.
- Every newly created transfer starts with a PENDING status.
- Only pending transfers can be cancelled.
- Customers must have unique National IDs and phone numbers.
- Recipients must have unique National IDs and phone numbers per customer.
- A customer can only transfer money to a recipient registered under their account.
- Email addresses are not mandatory customer details.
- Sample records are provided for development and testing.
- Monetary calculations use decimal arithmetic to improve accuracy.

## 15. Future Improvements

Given additional development time, the application could be extended through:

- **Authentication and authorisation:** Introduce secure user authentication and role-based access to protect customer and transaction information.
- **Database migrations:** Introduce a structured migration tool to manage future database schema changes.
- **Transaction audit logging:** Maintain detailed records of important transaction events and status changes.
- **Pagination:** Add pagination to customer transfer history to support larger transaction volumes.
- **PostgreSQL integration testing:** Expand automated tests to cover database-specific behaviour using a dedicated PostgreSQL test environment.
- **Improved transaction reliability:** Introduce mechanisms such as idempotency to help prevent duplicate transfer requests.

These improvements would strengthen the application's security, maintainability and reliability as it grows.

## 16. Author

**Adeola Maponga**

GitHub: https://github.com/AdeolaM-tech

Project Repository: https://github.com/AdeolaM-tech/wiremit-transfer-service