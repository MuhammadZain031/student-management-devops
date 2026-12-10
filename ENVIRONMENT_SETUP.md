# Environment Setup

## Required Software

| Software | Purpose | Minimum/Supported Version |
|---|---|---|
| Python | Application runtime | 3.12 or 3.14 |
| pip | Python dependencies | Bundled with Python |
| Git | Source control | 2.x |
| Docker Desktop | Containers | Recent stable release |
| Docker Compose | Multi-container deployment | Compose v2 |
| Terraform | Local Docker infrastructure | 1.6+ |
| WSL2 | Linux subsystem | Windows 10 WSL2 |
| Ubuntu | Ansible controller | Ubuntu 22.04 or 24.04 |
| Ansible | Configuration management | 2.16+ |

## Installation

Open **PowerShell as Administrator** for Windows-level tools.

```powershell
winget install --id Git.Git -e --source winget
winget install --id Hashicorp.Terraform -e --source winget
winget install --id Docker.DockerDesktop -e --source winget
wsl --install --no-distribution
```

Restart Windows if Docker or WSL requests it. Docker Desktop must be started and running before Docker commands are used.

To install Ubuntu inside WSL:

```powershell
wsl --install -d Ubuntu
```

Inside Ubuntu:

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv ansible
```

## Verification Commands

Run in PowerShell:

```powershell
python --version
python -m pip --version
git --version
docker --version
docker compose version
terraform --version
wsl --status
wsl -l -v
```

Run inside Ubuntu:

```bash
ansible --version
python3 --version
```

## Troubleshooting

- **Git not recognized:** Close and reopen VS Code/PowerShell, then verify `git --version`.
- **WSL optional component missing:** Run `wsl --install --no-distribution`, restart Windows, then run `wsl --install -d Ubuntu`.
- **Docker cannot connect:** Start Docker Desktop and wait until it says the engine is running.
- **Terraform not recognized:** Restart the terminal because package installation modifies `PATH`.
- **Ansible not found in PowerShell:** Ansible is supported through Ubuntu WSL, not native PowerShell.
