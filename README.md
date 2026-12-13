# Partner Catalog Integration Pipeline

A Python-based product catalog integration pipeline that fetches product data from multiple partner APIs, transforms it into a standardized format, validates records, detects duplicates, and stores the results in an SQLite database.

## Project Overview

E-commerce platforms often receive product catalog data from multiple partners, each using different API response structures and field names.

This project simulates a partner catalog ingestion workflow by integrating two product APIs and converting their responses into a common product schema.

The pipeline handles API communication, data transformation, validation, duplicate detection, database insertion, and logging.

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

## Integrated Partner APIs

The pipeline currently integrates two public sample APIs:

| Partner | API | Response structure |
|---|---|---|
| Partner A | https://dummyjson.com/products | Dictionary containing a products list |
| Partner B | https://fakestoreapi.com/products | List of product records |

The API clients handle HTTP requests, request timeouts, HTTP status errors, and API request exceptions.

Both API responses are normalized at the client boundary so that downstream processing can access product records through a consistent structure.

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
- Leading and trailing whitespace is removed from text fields.
- Partner ID must be a non-empty string.
- Partner product ID must be a positive integer.
- Boolean and non-integer partner product IDs are rejected.
- Price must be numeric and greater than zero.
- Category must be a non-empty string.
- Duplicate records are detected using the combination of `partner_id` and `partner_product_id`.

Invalid records are separated from valid records for reporting.

## Database Design

The pipeline uses SQLite to persist validated product records.

The `products` table contains:

- `catalog_product_id` – Auto-incrementing primary key.
- `partner_id`
- `partner_product_id`
- `product_name`
- `description`
- `category`
- `price`
- `image_url`

A composite UNIQUE constraint on `partner_id` and `partner_product_id` prevents the same partner product from being inserted more than once.

The insertion logic handles existing records and other database integrity errors separately.

This supports repeatable ingestion runs without creating duplicate product records.

## Logging and Error Handling

Python's logging module is used to track pipeline execution.

The pipeline logs:

- API request success and failure.
- Number of products fetched from each partner.
- Transformation results.
- Validation results.
- Database connection and table creation.
- Product insertion outcomes.
- Final ingestion summary.

Logs are written to `logs/pipeline.log` and displayed in the terminal.

API failures are handled independently so that an unavailable partner does not necessarily prevent the other partner's data from being processed.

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

Runtime-generated files such as the SQLite database and log files are excluded from version control.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/vinodbadesha/partner_catalog_integration
```

### 2. Navigate to the project directory

```bash
cd partner-catalog-integration
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

macOS / Linux:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the pipeline

```bash
python main.py
```

The pipeline fetches product data from the configured partner APIs, processes and validates the records, and stores valid products in the SQLite database.

## Current Scope

Implemented:

- Integration with two REST APIs.
- HTTP request handling with timeouts and status checks.
- Partner-specific product transformations.
- Standardized product catalog structure.
- Field-level validation and invalid record handling.
- Duplicate detection.
- SQLite database creation and insertion.
- Logging and ingestion summaries.
- Handling of independent partner API failures.

Potential future enhancements:

- Automated unit and integration tests using pytest.
- Retry strategies and exponential backoff.
- API pagination and rate-limit handling.
- Improved handling of individual malformed records.
- Database update and synchronization strategies.
- Additional partner API integrations.

## Purpose

This project demonstrates practical understanding of API integrations, JSON data handling, schema mapping, data validation, error handling, and database operations in a multi-partner catalog ingestion workflow.

It is a portfolio project built using public sample APIs to simulate common integration challenges in e-commerce systems.
