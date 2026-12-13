# Partner Catalog Integration Pipeline

A Python-based product catalog integration pipeline that fetches product data from multiple partner APIs, transforms it into a standardized format, validates records, detects duplicates, and stores the results in an SQLite database.

## Project Overview

E-commerce platforms often receive product catalog data from multiple partners, each using different API response structures and field names.

This project simulates a partner catalog ingestion workflow by integrating two product APIs and converting their responses into a common product schema.

The pipeline handles API communication, data transformation, validation, duplicate detection, database insertion and updates, and logging.

## Architecture

```text
Partner A API                 Partner B API
     |                             |
     v                             v
 API Client                    API Client
     |                             |
     v                             v
 Product Transformer          Product Transformer
     |                             |
     +-------------+---------------+
                   |
                   v
          Universal Product Catalog
                   |
                   v
             Data Validation
                   |
          +--------+--------+
          |                 |
          v                 v
     Valid Products    Invalid Products
          |
          v
       SQLite Database
          |
          v
     Ingestion Summary

       Logging throughout
```

## Technology Stack

- **Python** – Core pipeline development
- **Requests** – REST API communication
- **JSON** – API response handling
- **SQLite** – Relational database storage
- **Logging** – Pipeline execution and error tracking
- **Git & GitHub** – Version control
- **GitHub Actions** – CI workflow configuration

## Integrated Partner APIs

The pipeline currently integrates two public sample APIs:

| Partner | API | Response structure |
|---|---|---|
| Partner A | https://dummyjson.com/products | Dictionary containing a products list |
| Partner B | https://fakestoreapi.com/products | List of product records |

The API clients handle HTTP requests, request timeouts, HTTP status errors, and API request exceptions.

Partner B's response is wrapped in a common structure at the API client layer so that downstream processing can access product records through a consistent structure.

Partner-specific field mapping and image extraction are handled by their respective transformation functions.

## Universal Product Schema

Different partner response formats are mapped into a common product structure.

| Field | Description |
|---|---|
| `partner_id` | Identifies the source partner |
| `partner_product_id` | Original product ID assigned by the partner |
| `product_name` | Standardized product name |
| `description` | Product description |
| `category` | Product category |
| `price` | Product price |
| `image_url` | Product image URL |

The original partner product ID is preserved separately from the database-generated catalog product ID.

## Data Validation

The validation layer checks product records before they are inserted into the database.

Current validation rules include:

- Product name must be a non-empty string.
- Leading and trailing whitespace is removed from validated text fields.
- Partner ID must be a non-empty string.
- Partner product ID must be a positive integer.
- Boolean and non-integer partner product IDs are rejected.
- Integer-valued floats and numeric strings representing positive integers are accepted.
- Price must be numeric and greater than zero. Boolean values are rejected.
- Category must be a non-empty string.
- Duplicate records are detected using the combination of `partner_id` and `partner_product_id`.

Invalid records are separated from valid records for reporting and are not inserted into the database.

## Database Design

The pipeline uses SQLite to persist validated product records.

The `products` table contains:

| Column | Description |
|---|---|
| `catalog_product_id` | Auto-incrementing primary key |
| `partner_id` | Source partner identifier |
| `partner_product_id` | Original partner product identifier |
| `product_name` | Product name |
| `description` | Product description |
| `category` | Product category |
| `price` | Product price |
| `image_url` | Product image URL |

A composite UNIQUE constraint on `partner_id` and `partner_product_id` prevents the same partner product from being inserted more than once.

### UPSERT Implementation

The database insertion logic uses SQLite's `ON CONFLICT ... DO UPDATE` functionality.

- New products are inserted into the database.
- Existing products are updated with incoming values.
- Duplicate product records are not created.
- The original `catalog_product_id` is preserved during updates.
- Database integrity errors are handled separately.

This allows the pipeline to be executed repeatedly while maintaining a consistent product catalog.

## Logging and Error Handling

Python's logging module is used to track pipeline execution.

The pipeline logs:

- API request success and failure.
- Number of products fetched from each partner.
- Partner-specific transformation results.
- Transformation failures.
- Validation results.
- Database connection and table creation.
- Product insertion and update outcomes.
- Database errors.
- Final ingestion summary.

Logs are written to `logs/pipeline.log` and displayed in the terminal.

API fetching and transformation operations are handled independently so that an unavailable partner or a failed individual transformation does not automatically prevent the other partner's available products from being processed.

## Project Structure

```text
partner_catalog_integration/
│
├── data/
│   └── raw/
│
├── src/
│   ├── api_clients.py
│   ├── transformers.py
│   ├── validators.py
│   ├── database.py
│   └── logging_config.py
│
├── tests/
│   ├── test_api.py
│   └── test_database.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

`data/raw/` is reserved for raw input storage. The current pipeline fetches data directly from APIs and does not persist raw API responses in this directory.

Runtime-generated files such as the SQLite database and log files are excluded from version control.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/vinodbadesha/partner_catalog_integration.git
```

### 2. Navigate to the project directory

```bash
cd partner_catalog_integration
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the pipeline

```bash
python main.py
```

The pipeline fetches products from both APIs, transforms and validates the records, and stores valid products in the SQLite database.

## Operational Runbook

### Partner API Failure

If a partner API request fails:

1. Check the terminal output and `logs/pipeline.log`.
2. Identify which partner API failed.
3. Verify the API endpoint and network connectivity.
4. Check the HTTP status code and response structure.
5. Confirm whether the partner has changed its API fields or response format.
6. Resolve the issue and rerun the pipeline.

Partner failures are handled independently, allowing the other available partner to continue processing.

### Safe Pipeline Re-runs

Run the pipeline again using:

```bash
python main.py
```

The database uses a composite UNIQUE constraint on `partner_id` and `partner_product_id`.

With UPSERT enabled:

- New products are inserted.
- Existing products are updated with incoming values.
- Duplicate product records are not created.
- The original `catalog_product_id` is preserved.

### Database Troubleshooting

If database operations fail:

1. Review database errors in the application log.
2. Verify the SQLite database connection.
3. Check the products table and its constraints.
4. Verify incoming product fields and data types.
5. Correct the issue and rerun the pipeline.

## Current Scope

**Implemented:**

- Integration with two REST APIs.
- HTTP request handling with timeouts and status checks.
- Partner-specific product transformations.
- Standardized product catalog structure.
- Field-level validation and invalid record handling.
- Duplicate detection.
- SQLite database creation and insertion.
- UPSERT functionality for existing products.
- Logging and ingestion summaries.
- Independent handling of partner API failures.
- Individual product transformation error handling.

**Potential Future Enhancements:**

- Automated unit and integration tests using pytest.
- Retry strategies and exponential backoff.
- API pagination and rate-limit handling.
- Improved database transaction and batch-processing strategies.
- Additional partner API integrations.
- More advanced product synchronization strategies.

## Purpose

This project demonstrates practical understanding of API integrations, JSON data handling, schema mapping, data validation, error handling, and database operations in a multi-partner catalog ingestion workflow.

It is a portfolio project built using public sample APIs to simulate common integration challenges in e-commerce systems.
