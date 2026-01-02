"""
Enhanced Automatic File Organizer
Organizes files in a directory by type and date with advanced features.
"""

import os
import shutil
from pathlib import Path
from datetime import datetime, timedelta
import json
import argparse


class FileOrganizer:
    def __init__(self, source_dir, config_file=None):
        self.source_dir = Path(source_dir)
        self.log_file = self.source_dir / "organization_log.json"
        self.config_file = config_file or self.source_dir / "organizer_config.json"
        self.log = []

        # Load or create default configuration
        self.load_config()

    def load_config(self):
        """Load configuration from file or use defaults."""
        default_config = {
            'create_date_folders': False,
            'recursive': False,
            'min_age_days': None,
            'max_age_days': None,
            'categories': {
                'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.ico', '.tiff', '.raw', '.heic'],
                'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx', '.csv'],
                'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v', '.mpeg', '.mpg'],
                'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a', '.opus', '.alac'],
                'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz', '.iso'],
                'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.h', '.json', '.xml', '.php', '.rb', '.go', '.rs', '.swift', '.kt'],
                'Executables': ['.exe', '.dmg', '.pkg', '.deb', '.rpm', '.msi', '.app', '.apk'],
                'Fonts': ['.ttf', '.otf', '.woff', '.woff2', '.eot'],
                'Ebooks': ['.epub', '.mobi', '.azw', '.azw3', '.fb2'],
                'Data': ['.db', '.sqlite', '.sql', '.dbf', '.mdb'],
                'Others': []
            }
        }

        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    loaded_config = json.load(f)
                    # Merge with defaults
                    self.config = {**default_config, **loaded_config}
                    print(f"Configuration loaded from: {self.config_file}")
            except Exception as e:
                print(f"Error loading config: {e}. Using defaults.")
                self.config = default_config
        else:
            self.config = default_config

        self.categories = self.config['categories']

    def save_config(self):
        """Save current configuration to file."""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            print(f"Configuration saved to: {self.config_file}")
        except Exception as e:
            print(f"Error saving config: {e}")

    def get_category(self, file_path):
        """Determine file category based on extension."""
        ext = file_path.suffix.lower()
        for category, extensions in self.categories.items():
            if ext in extensions:
                return category
        return 'Others'

    def get_unique_filename(self, target_path):
        """Generate unique filename if file already exists."""
        if not target_path.exists():
            return target_path

        stem = target_path.stem
        suffix = target_path.suffix
        parent = target_path.parent
        counter = 1

        while True:
            new_name = f"{stem}_{counter}{suffix}"
            new_path = parent / new_name
            if not new_path.exists():
                return new_path
            counter += 1

    def should_process_file(self, file_path):
        """Check if file should be processed based on age filters."""
        min_age = self.config.get('min_age_days')
        max_age = self.config.get('max_age_days')

        if min_age is None and max_age is None:
            return True

        mod_time = datetime.fromtimestamp(file_path.stat().st_mtime)
        file_age = (datetime.now() - mod_time).days

        if min_age is not None and file_age < min_age:
            return False
        if max_age is not None and file_age > max_age:
            return False

        return True

    def get_all_files(self):
        """Get all files to process based on recursive setting."""
        files = []

        if self.config.get('recursive', False):
            # Get all files recursively, excluding organized folders
            for file_path in self.source_dir.rglob('*'):
                if file_path.is_file() and file_path.name != "organization_log.json":
                    # Skip files already in category folders
                    if not any(cat in file_path.parts for cat in self.categories.keys()):
                        files.append(file_path)
        else:
            # Get only files in source directory
            files = [f for f in self.source_dir.iterdir()
                     if f.is_file() and f.name != "organization_log.json"]

        return files

    def organize(self, dry_run=False):
        """Organize files in the source directory."""
        if not self.source_dir.exists():
            print(f"Error: Directory {self.source_dir} does not exist.")
            return

        files_moved = 0
        files_skipped = 0
        errors = []

        print(f"Organizing files in: {self.source_dir}")
        print(f"Recursive: {self.config.get('recursive', False)}")
        print(f"Date folders: {self.config.get('create_date_folders', False)}")
        if self.config.get('min_age_days'):
            print(f"Minimum file age: {self.config['min_age_days']} days")
        if self.config.get('max_age_days'):
            print(f"Maximum file age: {self.config['max_age_days']} days")
        print(f"Dry run: {dry_run}\n")

        files = self.get_all_files()

        for file_path in files:
            try:
                # Check age filter
                if not self.should_process_file(file_path):
                    files_skipped += 1
                    continue

                # Get category
                category = self.get_category(file_path)

                # Create target directory
                if self.config.get('create_date_folders', False):
                    mod_time = datetime.fromtimestamp(
                        file_path.stat().st_mtime)
                    date_folder = mod_time.strftime("%Y-%m")
                    target_dir = self.source_dir / category / date_folder
                else:
                    target_dir = self.source_dir / category

                if not dry_run:
                    target_dir.mkdir(parents=True, exist_ok=True)

                # Get unique target path
                target_path = target_dir / file_path.name
                if target_path.exists():
                    target_path = self.get_unique_filename(target_path)

                # Move file
                if not dry_run:
                    shutil.move(str(file_path), str(target_path))

                    # Log the move
                    self.log.append({
                        'timestamp': datetime.now().isoformat(),
                        'original': str(file_path),
                        'new_location': str(target_path),
                        'category': category
                    })

                # Calculate relative path for display
                try:
                    rel_path = file_path.relative_to(self.source_dir)
                except ValueError:
                    rel_path = file_path.name

                print(
                    f"{'[DRY RUN] ' if dry_run else ''}Moved: {rel_path} -> {category}/{target_path.name}")
                files_moved += 1

            except Exception as e:
                error_msg = f"Error moving {file_path.name}: {str(e)}"
                errors.append(error_msg)
                print(error_msg)

        # Save log
        if not dry_run and self.log:
            # Load existing log if it exists
            existing_log = []
            if self.log_file.exists():
                try:
                    with open(self.log_file, 'r') as f:
                        existing_log = json.load(f)
                except:
                    pass

            # Append new entries
            existing_log.extend(self.log)

            with open(self.log_file, 'w') as f:
                json.dump(existing_log, f, indent=2)

        print(f"\n{'[DRY RUN] ' if dry_run else ''}Summary:")
        print(f"Files organized: {files_moved}")
        print(f"Files skipped (age filter): {files_skipped}")
        print(f"Errors: {len(errors)}")
        if not dry_run and files_moved > 0:
            print(f"Log saved to: {self.log_file}")

    def undo_last_operation(self, count=None):
        """Undo the last organization operation(s)."""
        if not self.log_file.exists():
            print("No log file found. Nothing to undo.")
            return

        try:
            with open(self.log_file, 'r') as f:
                all_logs = json.load(f)
        except Exception as e:
            print(f"Error reading log file: {e}")
            return

        if not all_logs:
            print("Log file is empty. Nothing to undo.")
            return

        # Determine how many operations to undo
        if count is None:
            # Find the most recent operation timestamp
            last_timestamp = all_logs[-1]['timestamp']
            operations_to_undo = [
                log for log in all_logs if log['timestamp'] == last_timestamp]
        else:
            operations_to_undo = all_logs[-count:]

        print(f"Undoing {len(operations_to_undo)} file operation(s)...\n")

        undone = 0
        errors = []

        for log_entry in reversed(operations_to_undo):
            try:
                original = Path(log_entry['original'])
                new_location = Path(log_entry['new_location'])

                if new_location.exists():
                    # Ensure original directory exists
                    original.parent.mkdir(parents=True, exist_ok=True)

                    # Move file back
                    shutil.move(str(new_location), str(original))
                    print(f"Restored: {original.name} -> {original}")
                    undone += 1

                    # Remove from log
                    all_logs.remove(log_entry)
                else:
                    error_msg = f"File not found: {new_location}"
                    errors.append(error_msg)
                    print(error_msg)

            except Exception as e:
                error_msg = f"Error restoring {log_entry['original']}: {str(e)}"
                errors.append(error_msg)
                print(error_msg)

        # Update log file
        if undone > 0:
            with open(self.log_file, 'w') as f:
                json.dump(all_logs, f, indent=2)

        print(f"\nSummary:")
        print(f"Files restored: {undone}")
        print(f"Errors: {len(errors)}")

    def show_statistics(self):
        """Show statistics about files in directory."""
        category_counts = {cat: 0 for cat in self.categories.keys()}
        total_size = 0

        files = self.get_all_files()

        # Apply age filter for statistics
        filtered_files = [f for f in files if self.should_process_file(f)]

        for file_path in filtered_files:
            category = self.get_category(file_path)
            category_counts[category] += 1
            total_size += file_path.stat().st_size

        print(f"\nDirectory Statistics: {self.source_dir}")
        print("=" * 50)
        print(f"Total files (to be organized): {len(filtered_files)}")
        if len(filtered_files) != len(files):
            print(
                f"Total files (filtered out): {len(files) - len(filtered_files)}")
        print(f"Total size: {total_size / (1024**2):.2f} MB\n")

        print("Files by category:")
        for category, count in sorted(category_counts.items()):
            if count > 0:
                print(f"  {category}: {count}")


def main():
    parser = argparse.ArgumentParser(description='Enhanced File Organizer')
    parser.add_argument('directory', nargs='?', default=str(Path.home() / "Downloads"),
                        help='Directory to organize (default: Downloads folder)')
    parser.add_argument('--dry-run', action='store_true',
                        help='Preview changes without moving files')
    parser.add_argument('--recursive', action='store_true',
                        help='Organize files in subdirectories')
    parser.add_argument('--date-folders', action='store_true',
                        help='Create date-based subfolders (YYYY-MM)')
    parser.add_argument('--min-age', type=int, metavar='DAYS',
                        help='Only organize files older than N days')
    parser.add_argument('--max-age', type=int, metavar='DAYS',
                        help='Only organize files newer than N days')
    parser.add_argument('--undo', action='store_true',
                        help='Undo the last organization operation')
    parser.add_argument('--undo-count', type=int, metavar='N',
                        help='Undo the last N file operations')
    parser.add_argument('--stats', action='store_true',
                        help='Show statistics only')
    parser.add_argument('--save-config', action='store_true',
                        help='Save current settings to config file')

    args = parser.parse_args()

    organizer = FileOrganizer(args.directory)

    # Update config from arguments
    if args.recursive:
        organizer.config['recursive'] = True
    if args.date_folders:
        organizer.config['create_date_folders'] = True
    if args.min_age:
        organizer.config['min_age_days'] = args.min_age
    if args.max_age:
        organizer.config['max_age_days'] = args.max_age

    # Handle commands
    if args.save_config:
        organizer.save_config()
        return

    if args.undo or args.undo_count:
        organizer.undo_last_operation(args.undo_count)
        return

    if args.stats:
        organizer.show_statistics()
        return

    # Interactive mode if no action specified
    if not any([args.dry_run, args.undo, args.undo_count, args.stats]):
        # Show current statistics
        organizer.show_statistics()

        # Ask user for confirmation
        print("\nOptions:")
        print("1. Run dry-run (preview changes)")
        print("2. Organize files")
        print("3. Organize files with date folders")
        print("4. Organize files recursively")
        print("5. Undo last operation")
        print("6. Save current config")
        print("7. Exit")

        choice = input("\nEnter choice (1-7): ").strip()

        if choice == "1":
            organizer.organize(dry_run=True)
        elif choice == "2":
            confirm = input("This will move files. Continue? (yes/no): ")
            if confirm.lower() == 'yes':
                organizer.organize(dry_run=False)
        elif choice == "3":
            confirm = input(
                "This will move files into date folders. Continue? (yes/no): ")
            if confirm.lower() == 'yes':
                organizer.config['create_date_folders'] = True
                organizer.organize(dry_run=False)
        elif choice == "4":
            confirm = input(
                "This will organize files recursively. Continue? (yes/no): ")
            if confirm.lower() == 'yes':
                organizer.config['recursive'] = True
                organizer.organize(dry_run=False)
        elif choice == "5":
            organizer.undo_last_operation()
        elif choice == "6":
            organizer.save_config()
        else:
            print("Exiting...")
    else:
        # Command-line mode
        if args.dry_run:
            organizer.organize(dry_run=True)
        else:
            organizer.organize(dry_run=False)


if __name__ == "__main__":
    main()
