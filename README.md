# 📁 Enhanced File Organizer Tool

A powerful Python-based file organization tool that automatically sorts your files into categorized folders using intelligent rules and filters. Perfect for cleaning up Downloads folders, organizing project files, or maintaining structured document directories.

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

## ✨ Features

### Core Capabilities
- 🎯 **Smart Categorization** - Automatically sorts files into 11+ categories (Images, Documents, Videos, Audio, Code, etc.)
- 📅 **Date-based Organization** - Optional date folders (YYYY-MM) for timeline-based sorting
- 🔄 **Recursive Processing** - Organize files in subdirectories
- ⏰ **Age Filtering** - Process only files within specific age ranges
- 🔙 **Undo Functionality** - Safely reverse organization operations
- 📊 **Statistics Dashboard** - View file distribution before organizing
- ⚙️ **Custom Configuration** - Save your preferences for repeated use
- 🔒 **Duplicate Handling** - Automatically renames duplicate files
- 📝 **Operation Logging** - JSON log of all file movements

### File Categories Supported

| Category | Extensions |
|----------|-----------|
| **Images** | `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`, `.ico`, `.tiff`, `.raw`, `.heic` |
| **Documents** | `.pdf`, `.doc`, `.docx`, `.txt`, `.rtf`, `.odt`, `.xls`, `.xlsx`, `.ppt`, `.pptx`, `.csv` |
| **Videos** | `.mp4`, `.avi`, `.mkv`, `.mov`, `.wmv`, `.flv`, `.webm`, `.m4v`, `.mpeg`, `.mpg` |
| **Audio** | `.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.wma`, `.m4a`, `.opus`, `.alac` |
| **Archives** | `.zip`, `.rar`, `.7z`, `.tar`, `.gz`, `.bz2`, `.xz`, `.iso` |
| **Code** | `.py`, `.js`, `.html`, `.css`, `.java`, `.cpp`, `.c`, `.h`, `.json`, `.xml`, `.php`, `.rb`, `.go`, `.rs`, `.swift`, `.kt` |
| **Executables** | `.exe`, `.dmg`, `.pkg`, `.deb`, `.rpm`, `.msi`, `.app`, `.apk` |
| **Fonts** | `.ttf`, `.otf`, `.woff`, `.woff2`, `.eot` |
| **Ebooks** | `.epub`, `.mobi`, `.azw`, `.azw3`, `.fb2` |
| **Data** | `.db`, `.sqlite`, `.sql`, `.dbf`, `.mdb` |
| **Others** | Any file not matching above categories |

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- No external dependencies required (uses standard library only)

### Installation

1. **Download the script:**
```bash
wget https://raw.githubusercontent.com/yourusername/file-organizer/main/file_organizer.py
# or
curl -O https://raw.githubusercontent.com/yourusername/file-organizer/main/file_organizer.py
```

2. **Make it executable (optional):**
```bash
chmod +x file_organizer.py
```

3. **Run it:**
```bash
python file_organizer.py
```

## 📖 Usage

### Interactive Mode

Simply run without arguments to use the interactive menu:

```bash
python file_organizer.py
```

You'll see a menu like this:
```
Directory Statistics: /Users/you/Downloads
==================================================
Total files (to be organized): 247
Total size: 1234.56 MB

Files by category:
  Images: 45
  Documents: 89
  Videos: 12
  Archives: 23
  Others: 78

Options:
1. Run dry-run (preview changes)
2. Organize files
3. Organize files with date folders
4. Organize files recursively
5. Undo last operation
6. Save current config
7. Exit
```

### Command-Line Mode

**Basic organization:**
```bash
python file_organizer.py ~/Downloads
```

**Preview changes (dry-run):**
```bash
python file_organizer.py ~/Downloads --dry-run
```

**Organize with date folders:**
```bash
python file_organizer.py ~/Documents --date-folders
```

**Recursive organization:**
```bash
python file_organizer.py ~/Projects --recursive
```

**Age-based filtering:**
```bash
# Only files older than 30 days
python file_organizer.py ~/Downloads --min-age 30

# Only files from last 7 days
python file_organizer.py ~/Downloads --max-age 7

# Files between 7-30 days old
python file_organizer.py ~/Downloads --min-age 7 --max-age 30
```

**Undo operations:**
```bash
# Undo last operation
python file_organizer.py ~/Downloads --undo

# Undo last 5 file moves
python file_organizer.py ~/Downloads --undo-count 5
```

**View statistics only:**
```bash
python file_organizer.py ~/Downloads --stats
```

**Save configuration:**
```bash
python file_organizer.py ~/Downloads --recursive --date-folders --save-config
```

## 🎯 Common Use Cases

### 1. Clean Up Downloads Folder
```bash
# Preview what will be organized
python file_organizer.py ~/Downloads --dry-run

# Actually organize
python file_organizer.py ~/Downloads
```

### 2. Organize Project Files by Date
```bash
python file_organizer.py ~/Projects/photos --date-folders --recursive
```

### 3. Archive Old Files
```bash
# Organize only files older than 90 days
python file_organizer.py ~/Documents --min-age 90 --date-folders
```

### 4. Sort Recent Downloads
```bash
# Organize files from last week
python file_organizer.py ~/Downloads --max-age 7
```

### 5. Batch Process with Custom Rules
```bash
# 1. Set your preferences
python file_organizer.py ~/Downloads --recursive --date-folders --save-config

# 2. Later, just run normally (settings are remembered)
python file_organizer.py ~/Downloads
```

## ⚙️ Configuration

### Config File Location
The configuration is saved as `organizer_config.json` in the target directory.

### Example Configuration
```json
{
  "create_date_folders": false,
  "recursive": false,
  "min_age_days": null,
  "max_age_days": null,
  "categories": {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Custom": [".xyz", ".abc"]
  }
}
```

### Customizing Categories

Edit the config file to add custom categories or extensions:

```json
{
  "categories": {
    "Design": [".psd", ".ai", ".sketch", ".fig"],
    "3D Models": [".obj", ".fbx", ".blend", ".stl"],
    "Your Category": [".ext1", ".ext2"]
  }
}
```

## 📊 Operation Log

All file operations are logged to `organization_log.json`:

```json
[
  {
    "timestamp": "2026-01-01T12:34:56.789",
    "original": "/Users/you/Downloads/report.pdf",
    "new_location": "/Users/you/Downloads/Documents/report.pdf",
    "category": "Documents"
  }
]
```

This log enables the undo functionality and provides an audit trail.

## 🔙 Undo Operations

The organizer maintains a complete history of all file movements. You can undo operations in two ways:

**Undo entire last operation:**
```bash
python file_organizer.py --undo
```

**Undo specific number of moves:**
```bash
python file_organizer.py --undo-count 10
```

The undo feature:
- ✅ Restores files to their original locations
- ✅ Recreates original directory structure if needed
- ✅ Updates the log file automatically
- ✅ Handles missing files gracefully
- ✅ Reports any errors during restoration

## 🛡️ Safety Features

1. **Dry-run mode** - Preview all changes before executing
2. **Duplicate protection** - Automatically renames files to prevent overwrites
3. **Log everything** - Complete audit trail in JSON format
4. **Undo support** - Reverse any operation
5. **Error handling** - Graceful failure with detailed error messages
6. **Confirmation prompts** - Interactive mode asks for confirmation

## 💡 Tips & Best Practices

### Before First Run
1. **Always start with dry-run:**
   ```bash
   python file_organizer.py ~/Downloads --dry-run
   ```

2. **Check statistics first:**
   ```bash
   python file_organizer.py ~/Downloads --stats
   ```

3. **Backup important files** (optional but recommended)

### Performance Tips
- Use `--min-age` to avoid organizing files you're actively working on
- Process large directories in batches using age filters
- Save configuration for repeated operations

### Organization Strategies

**Strategy 1: By Type Only**
```bash
python file_organizer.py ~/Downloads
```
Result:
```
Downloads/
├── Images/
├── Documents/
└── Videos/
```

**Strategy 2: By Type + Date**
```bash
python file_organizer.py ~/Downloads --date-folders
```
Result:
```
Downloads/
├── Images/
│   ├── 2025-12/
│   └── 2026-01/
├── Documents/
│   ├── 2025-12/
│   └── 2026-01/
```

**Strategy 3: Deep Cleanup**
```bash
python file_organizer.py ~/Downloads --recursive --date-folders --min-age 30
```
Organizes everything including subdirectories, with date folders, only for files older than 30 days.

## 🐛 Troubleshooting

### Issue: "Permission Denied"
**Solution:** Run with appropriate permissions or organize a directory you own:
```bash
python file_organizer.py ~/Documents
```

### Issue: Files Not Moving
**Possible causes:**
1. Files might be filtered by age restrictions - check `--min-age` / `--max-age`
2. Files might already be in category folders
3. Running in dry-run mode

**Debug:**
```bash
python file_organizer.py ~/Downloads --stats
```

### Issue: Can't Undo
**Solution:** Check if `organization_log.json` exists in the directory:
```bash
ls -la ~/Downloads/organization_log.json
```

### Issue: Duplicate Files Created
This is intentional behavior! The organizer never overwrites existing files. Instead, it appends `_1`, `_2`, etc. to prevent data loss.

## 📝 Command-Line Reference

```
usage: file_organizer.py [-h] [--dry-run] [--recursive] [--date-folders]
                        [--min-age DAYS] [--max-age DAYS] [--undo]
                        [--undo-count N] [--stats] [--save-config]
                        [directory]

Enhanced File Organizer

positional arguments:
  directory         Directory to organize (default: ~/Downloads)

optional arguments:
  -h, --help        Show this help message and exit
  --dry-run         Preview changes without moving files
  --recursive       Organize files in subdirectories
  --date-folders    Create date-based subfolders (YYYY-MM)
  --min-age DAYS    Only organize files older than N days
  --max-age DAYS    Only organize files newer than N days
  --undo            Undo the last organization operation
  --undo-count N    Undo the last N file operations
  --stats           Show statistics only
  --save-config     Save current settings to config file
```

## 🤝 Contributing

Contributions are welcome! Here are some ways to help:

- 🐛 Report bugs
- 💡 Suggest new features
- 📝 Improve documentation
- 🔧 Submit pull requests

## 📄 License

MIT License - feel free to use this tool in your projects!

## 🙏 Acknowledgments

Built with Python's standard library - no dependencies required!

---

**Made with ❤️ for everyone tired of messy Downloads folders**

*Star ⭐ this project if you find it useful!*"# File-Organizer-Tool" 
