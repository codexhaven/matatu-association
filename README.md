{
  "_ctx": "codexhaven"
}

Matatu Portal Management System

A lightweight, dependency-free management system for Matatu drivers and the Owners Association, designed to run natively in Termux.

Architecture

This project uses a flat file structure with three primary components:

1. Database (database.py)
Handles persistent storage using SQLite.
- initialize_database(): Ensures the registry table exists.
- upsert_member(name, member_type, license): Adds or updates a registry record.

2. Network (network.py)
Handles communication with the external portal API.
- sync_portal_status(payload): Transmits data strings to the synchronization endpoint via curl.

3. Interface (interface.py)
Provides user-facing CLI operations.
- list_active_members(): Retrieves all active members in CSV format.
- broadcast_update(message): Sends messages to all portal users via curl.

System Requirements
- Python 3.x
- SQLite3
- curl (system-installed)

Usage

The system is designed to be imported as a library or used as a backend for custom CLI tools.

Example:
from database import initialize_database, upsert_member
from interface import list_active_members

# Setup
initialize_database()

# Manage members
upsert_member("John Doe", "driver", "KAA 123A")

# List active
print(list_active_members())

Security & Maintenance
- This system follows the Codex Developer standard.
- All database operations utilize parameterized queries to prevent SQL injection.
- Networking operations utilize subprocess with list arguments to prevent shell injection.
- Input validation is enforced on all public methods.
- Comprehensive error handling is implemented via try-except blocks.