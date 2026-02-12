
import subprocess
import sys


def run_command(cmd, description):
    print(f"\n{'='*60}")
    print(f">>> {description}")
    print(f"Command: {cmd}")
    print(f"{'='*60}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"Error running command: {e}")
        return False


def main():
    
    print("\n" + "="*60)
    print("ALEMBIC MIGRATION DEMO")
    print("="*60)
    
    commands = [
        (
            "python -m alembic current",
            "Check current migration version"
        ),
        (
            "python -m alembic history",
            "View all migrations history"
        ),
        (
            "python -m alembic upgrade head",
            "Apply all pending migrations"
        ),
        (
            "python -m alembic downgrade -1",
            "Rollback last migration"
        ),
        (
            "python -m alembic upgrade +1",
            "Apply next migration"
        ),
    ]

    
    print("\nAvailable Migration Commands:")
    print("(Uncomment in the script to actually run them)\n")
    
    for cmd, description in commands:
        print(f"  {description}")
        print(f"  $ {cmd}\n")
    
    print("="*60)
    print("Review the migration files to understand the structure:")
    print("  - alembic/versions/001_initial.py")
    print("  - alembic/versions/002_add_user_fields.py")
    print("="*60)


if __name__ == "__main__":
    main()
