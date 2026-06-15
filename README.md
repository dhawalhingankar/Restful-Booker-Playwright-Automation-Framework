# Real-World API Automation Framework using Playwright + Python

A scalable, maintainable, and production-ready **API Test Automation Framework** built with **Playwright + Pytest + Pydantic**.

> Built step-by-step as a learning project for QA Engineers transitioning to modern API automation.

---

## 🚀 Features

- **Service Layer Architecture** – Clean separation using `BaseClient`, `AuthClient`, and `BookingClient`
- **Pydantic Models** – Request & Response validation with strong typing
- **Flexible Authentication** – Token-based auth with automatic header/cookie injection
- **Pytest Fixtures** – Well-structured setup with different scopes (`function`, `session`)
- **Configuration Management** – Environment-based config using YAML + `.env`
- **Centralized Logging** – Using Loguru with request/response logging
- **Markers & Reporting** – Organized test execution with HTML reports
- **Positive + Negative Testing** – Built-in support for both scenarios
- **Extensible Design** – Easy to add new domains/clients

---

## 🛠 Tech Stack

| Component       | Technology                  |
|-----------------|-----------------------------|
| Language        | Python 3.10+                |
| API Client      | Playwright `APIRequestContext` |
| Testing         | Pytest                      |
| Validation      | Pydantic v2                 |
| Logging         | Loguru                      |
| Config          | PyYAML + python-dotenv      |
| Reporting       | pytest-html                 |

---

## 📁 Project Structure

api-automation-framework/
├── config/
│   ├── config.py
│   └── environments.yaml
├── api_clients/
│   ├── base_client.py          # Core HTTP logic + auth handling
│   ├── auth_client.py          # Authentication operations
│   └── booking_client.py       # Booking CRUD operations
├── models/
│   └── booking.py              # Pydantic models for Booking
├── tests/
│   ├── conftest.py             # Shared fixtures
│   ├── test_auth.py
│   └── test_booking.py
├── utils/
│   └── validators.py
├── reports/                    # Generated HTML reports
├── logs/                       # Log files
├── requirements.txt
├── pytest.ini
└── README.md