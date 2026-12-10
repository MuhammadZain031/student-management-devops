# DevOps-Based Student Management System

A beginner-friendly Flask and SQLite CRUD application demonstrating Git, GitHub Actions, Docker, Docker Compose, Terraform, and Ansible.

## Project Objective

Provide a complete student management system while demonstrating the SEN-429 DevOps assignment lifecycle.

## Features

- Add, view, update, and delete students
- Unique roll number and email validation
- Responsive Bootstrap interface
- SQLite persistence
- Health endpoint at `/health`
- Automated tests
- Container deployment

## Technology Stack

Python 3, Flask, HTML5, CSS3, Bootstrap, SQLite, Git, GitHub Actions, Docker, Docker Compose, Terraform, and Ansible/WSL.

## Local Setup

```powershell
cd "C:\Users\Muhammad Zain\DevOps-Student-Management"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` and `http://127.0.0.1:5000/health`.

## Tests

```powershell
python -m pytest -v
python -m compileall -q app.py config.py tests
```

## Docker

```powershell
docker --version
docker compose version
terraform -chdir=terraform init
terraform -chdir=terraform apply
cd DevOps-Student-Management
docker compose up --build -d
docker compose ps
docker compose logs --tail=50 app
```

Open `http://localhost:5000/health`.

Stop Compose before destroying Terraform resources:

```powershell
docker compose down
terraform -chdir=terraform destroy
```

Destroying removes infrastructure definitions and may make the persistent volume unavailable. Database data should be backed up before destruction.

## Terraform

```powershell
terraform -chdir=terraform init
terraform -chdir=terraform validate
terraform -chdir=terraform plan
terraform -chdir=terraform apply
terraform -chdir=terraform output
terraform -chdir=terraform destroy
```

## Ansible in WSL Ubuntu

```bash
cd /mnt/c/Users/Muhammad\ Zain/DevOps-Student-Management/ansible
sudo apt update
sudo apt install -y ansible
ansible-playbook -i inventory.ini playbook.yml
ansible-playbook -i inventory.ini playbook.yml
```

The second run should report no changes for a true idempotent run.

## Git Workflow

```powershell
git init -b main
git config user.name "YOUR REAL NAME"
git config user.email "YOUR REAL EMAIL"
git checkout -b development
git checkout -b feature/student-crud
git add .
git commit -m "feat: implement complete student CRUD application"
git checkout development
git merge --no-ff feature/student-crud
git checkout main
git merge --no-ff development
```

Do not invent a GitHub username or add credentials to source files.

## GitHub Actions

After pushing to GitHub, open **Actions** and verify the latest `Python CI` workflow reports success. Every push and pull request runs tests automatically.

## Troubleshooting

- If port 5000 is busy, stop the conflicting process or change the Compose port mapping.
- If Docker cannot connect, start Docker Desktop and wait for the engine.
- If WSL is unavailable, enable it with `wsl --install --no-distribution`, restart Windows, then install Ubuntu.
- If a duplicate record is rejected, change the roll number or email.
