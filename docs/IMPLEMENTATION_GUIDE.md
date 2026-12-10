# Implementation Guide

## 1. Application

`app.py` creates the Flask application and SQLite table. Routes handle adding, listing, editing, and deleting records. `config.py` controls the database path and secret key.

## 2. Templates and Styling

The templates share `base.html`. Bootstrap provides responsive layout and components. `static/css/style.css` adds dashboard styling.

## 3. Testing

Each test uses Flask's test client and a temporary SQLite database. Tests never modify the real `data/students.db` file.

## 4. Docker

The Dockerfile creates a non-root user and runs Gunicorn. Compose uses named network and volume resources and includes a container health check.

## 5. Terraform

Terraform creates a Docker network and volume. These are external resources used by Compose, allowing infrastructure and application deployment to remain separate.

## 6. Ansible

Ansible runs in Ubuntu WSL. It uses apt and file modules to install tools and create configuration safely. Repeating the playbook verifies idempotency.

## 7. GitHub Actions

The workflow checks out source, installs dependencies, and runs pytest on every push or pull request.
