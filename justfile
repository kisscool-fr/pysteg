set quiet
set windows-shell := ["cmd.exe", "/c"]

# pysteg – just recipes for dev, test, and run
# Usage: just [recipe]
# List all recipes: just --list

python_version := trim(read(".python-version"))

# Show available recipes (default)
default:
    @just --list

# Create venv and install Python from .python-version
init:
    echo Installing Python {{ python_version }}
    uv python install {{ python_version }}
    uv venv --python {{ python_version }}

# Remove all packages from the venv (venv stays)
clean:
    echo Cleaning up...
    uv venv --clear --force --no-cache

# Install/sync dependencies from lockfile (uv sync)
install:
    echo Installing dependencies...
    uv sync

# Upgrade dependencies and refresh lockfile
update:
    echo Updating dependencies...
    uv sync --upgrade

# List direct dependencies from pyproject.toml and their versions
info:
    echo Listing direct dependencies from pyproject.toml and their versions...
    uv tree --depth 1

# List outdated dependencies
outdated:
    echo Checking for outdated dependencies...
    uv pip list --outdated --format=columns

# Run the app (uv run -m app)
run:
    echo Running the application...
    uv run -m app

# Verify lockfile is in sync with pyproject.toml
check:
    echo Checking the lock file...
    uv lock --check

# Lint and format app/ and tests/ with ruff
format:
    echo Formatting the code...
    uv run ruff check ./app/ ./scripts/ ./tests/ --fix
    uv run ruff format ./app/ ./scripts/ ./tests/

# Type-check with pyright
typing:
    echo Running type checking...
    uv run pyright ./app/ ./scripts/ ./tests/ --threads 4

# Find dead code with vulture (paths and whitelist in pyproject.toml)
deadcode:
    echo Looking for dead code...
    uv run vulture

# Run pytest
test:
    echo Running tests...
    uv run pytest

# Security: pip-audit (deps), bandit (SAST), gitleaks (secrets), zizmor (GitHub Actions)
# zizmor runs its online audits only when GH_TOKEN is set (e.g. GH_TOKEN=$(gh auth token))
audit:
    echo Running security audit...
    uv run pip-audit . || true
    uv run bandit -c pyproject.toml -r app/
    gitleaks dir ./ --max-decode-depth 5
    uv run zizmor .

# CI pipeline: check lockfile, format, typecheck, dead code, test, audit
ci: check format typing deadcode test audit

# Print the current project version
version:
    @uv run python -c "import tomllib; print(tomllib.load(open('pyproject.toml','rb'))['project']['version'])"

# Build a standalone binary for the host OS (version defaults to pyproject)
build version="":
    uv run python scripts/build.py {{ version }}

# Remove build artifacts created by the build command (build/ and dist/)
clean-build:
    echo Cleaning build artifacts...
    uv run python -c "import shutil; shutil.rmtree('build', ignore_errors=True); shutil.rmtree('dist', ignore_errors=True)"
