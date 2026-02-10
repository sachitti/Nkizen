# Requirements Document: Codebase Cleanup

## Introduction

This document specifies the requirements for cleaning up a Flask web application codebase after a successful modular refactoring. The application was recently refactored from a monolithic structure (3500+ lines in app.py) to a modular Blueprint-based architecture (app_modular.py with 6 blueprint modules). The cleanup project aims to remove 55+ redundant files while maintaining application functionality and ensuring a safe rollback strategy.

## Glossary

- **Cleanup_System**: The automated or manual process that identifies, categorizes, archives, and removes redundant files from the codebase
- **Archive_Folder**: The `_archive_old_files/` directory used to store files before permanent deletion
- **Redundant_File**: A file that exists in the root directory but has been moved to the appropriate location (templates/, routes/) or is no longer needed
- **Rollback**: The process of restoring the application to its pre-cleanup state
- **Modular_Application**: The new app_modular.py file with Blueprint-based architecture
- **Legacy_Application**: The original app.py file (3500+ lines, monolithic)
- **Blueprint_Module**: Python files in the routes/ folder (auth.py, employees.py, clients.py, inventory.py, reports.py, settings.py)
- **Safe_Cleanup**: A cleanup approach that archives files before deletion to enable rollback

## Requirements

### Requirement 1: File Identification and Categorization

**User Story:** As a developer, I want to automatically identify and categorize all redundant files in the codebase, so that I can understand what needs to be cleaned up and make informed decisions about file removal.

#### Acceptance Criteria

1. WHEN the Cleanup_System scans the root directory, THE Cleanup_System SHALL identify all HTML files that exist in both root and templates/ folder
2. WHEN the Cleanup_System identifies duplicate HTML files, THE Cleanup_System SHALL categorize them as redundant
3. WHEN the Cleanup_System scans for application files, THE Cleanup_System SHALL identify app.py and app_backup.py as legacy files
4. WHEN the Cleanup_System identifies legacy application files, THE Cleanup_System SHALL mark app_backup_20260211.py as a file to keep
5. WHEN the Cleanup_System scans for utility scripts, THE Cleanup_System SHALL identify test_api.py, check_clients.py, and start.bat as potential cleanup candidates
6. WHEN the Cleanup_System completes scanning, THE Cleanup_System SHALL generate a categorized list with three categories: safe to delete, keep, and archive
7. WHEN the Cleanup_System generates the categorized list, THE Cleanup_System SHALL include file paths, file sizes, and categorization rationale

### Requirement 2: Safe Cleanup Strategy Implementation

**User Story:** As a developer, I want to implement an archive-first cleanup approach, so that I can safely remove files while maintaining the ability to rollback if issues arise.

#### Acceptance Criteria

1. WHEN the Cleanup_System begins cleanup operations, THE Cleanup_System SHALL create an Archive_Folder named `_archive_old_files/` in the root directory
2. WHEN the Cleanup_System moves a file to archive, THE Cleanup_System SHALL preserve the original file's relative path structure within the Archive_Folder
3. WHEN the Cleanup_System archives a file, THE Cleanup_System SHALL verify the file was successfully copied before removing it from the original location
4. WHEN the Cleanup_System encounters a file marked as "keep", THE Cleanup_System SHALL not move or delete that file
5. WHEN the Cleanup_System processes dated backup files (containing dates in format YYYYMMDD), THE Cleanup_System SHALL preserve those files
6. IF a file copy operation fails, THEN THE Cleanup_System SHALL halt the cleanup process and report the error
7. WHEN the Cleanup_System completes archiving, THE Cleanup_System SHALL generate a manifest file listing all archived files with timestamps

### Requirement 3: Application Verification and Testing

**User Story:** As a developer, I want to verify that the application continues to work correctly after cleanup, so that I can ensure no functionality was broken during the cleanup process.

#### Acceptance Criteria

1. WHEN the Cleanup_System completes file archiving, THE Cleanup_System SHALL verify that app_modular.py exists and is executable
2. WHEN the Cleanup_System verifies the application, THE Cleanup_System SHALL check that all six Blueprint_Modules exist in the routes/ folder
3. WHEN the Cleanup_System verifies templates, THE Cleanup_System SHALL confirm that the templates/ folder contains all required HTML files
4. WHEN the Cleanup_System verifies static assets, THE Cleanup_System SHALL confirm that css/, js/, images/, and fonts/ folders exist and contain files
5. WHEN the Cleanup_System verifies the database, THE Cleanup_System SHALL confirm that users.db exists and is accessible
6. WHEN the Cleanup_System performs route verification, THE Cleanup_System SHALL check that all documented routes (auth, employees, clients, inventory, reports, settings) are registered
7. WHEN verification fails for any component, THE Cleanup_System SHALL report the specific failure and recommend rollback

### Requirement 4: Documentation and Audit Trail

**User Story:** As a developer, I want comprehensive documentation of what was removed and why, so that I can understand the cleanup process and troubleshoot issues if they arise.

#### Acceptance Criteria

1. WHEN the Cleanup_System begins operations, THE Cleanup_System SHALL create a cleanup log file with timestamp
2. WHEN the Cleanup_System archives a file, THE Cleanup_System SHALL log the file path, size, timestamp, and reason for archival
3. WHEN the Cleanup_System completes cleanup, THE Cleanup_System SHALL generate a summary report showing total files processed, archived, kept, and deleted
4. WHEN the Cleanup_System generates documentation, THE Cleanup_System SHALL include rollback instructions with specific commands
5. WHEN the Cleanup_System updates project documentation, THE Cleanup_System SHALL create or update a CLEANUP_COMPLETE.md file with before/after structure comparison
6. WHEN the Cleanup_System logs operations, THE Cleanup_System SHALL include file checksums for verification purposes
7. WHEN the Cleanup_System completes all operations, THE Cleanup_System SHALL generate a final report showing space saved and file count reduction

### Requirement 5: Rollback Capability

**User Story:** As a developer, I want a reliable rollback mechanism, so that I can quickly restore the application if cleanup causes unexpected issues.

#### Acceptance Criteria

1. WHEN a rollback is requested, THE Cleanup_System SHALL verify that the Archive_Folder exists and contains files
2. WHEN the Cleanup_System performs rollback, THE Cleanup_System SHALL restore all archived files to their original locations
3. WHEN the Cleanup_System restores files, THE Cleanup_System SHALL verify file checksums match the original archived files
4. IF a file already exists at the restoration location, THEN THE Cleanup_System SHALL prompt for confirmation before overwriting
5. WHEN the Cleanup_System completes rollback, THE Cleanup_System SHALL verify that the application can start successfully
6. WHEN rollback verification fails, THE Cleanup_System SHALL report which files could not be restored
7. WHEN the Cleanup_System completes rollback, THE Cleanup_System SHALL log all restoration operations with timestamps

### Requirement 6: Final Structure Validation

**User Story:** As a developer, I want to ensure the final directory structure is clean and organized, so that the codebase is maintainable and follows best practices.

#### Acceptance Criteria

1. WHEN the Cleanup_System validates the final structure, THE Cleanup_System SHALL confirm the root directory contains only essential files (app_modular.py, app_backup_20260211.py, requirements.txt, .gitignore, users.db)
2. WHEN the Cleanup_System validates the routes folder, THE Cleanup_System SHALL confirm it contains exactly six Blueprint_Modules plus __init__.py
3. WHEN the Cleanup_System validates the templates folder, THE Cleanup_System SHALL confirm all HTML files are properly organized
4. WHEN the Cleanup_System validates static folders, THE Cleanup_System SHALL confirm css/, js/, images/, and fonts/ folders contain only necessary assets
5. WHEN the Cleanup_System validates documentation, THE Cleanup_System SHALL confirm essential documentation files are present and up-to-date
6. WHEN the Cleanup_System completes validation, THE Cleanup_System SHALL generate a structure report comparing before and after states
7. WHEN the Cleanup_System detects orphaned files, THE Cleanup_System SHALL report them for manual review

### Requirement 7: Cleanup Execution Safety

**User Story:** As a developer, I want the cleanup process to be safe and reversible at any stage, so that I can stop or rollback if I notice any issues.

#### Acceptance Criteria

1. WHEN the Cleanup_System begins execution, THE Cleanup_System SHALL create a full backup timestamp marker
2. WHEN the Cleanup_System processes files, THE Cleanup_System SHALL process them in batches with checkpoints between batches
3. WHEN the Cleanup_System completes a batch, THE Cleanup_System SHALL verify application functionality before proceeding
4. IF the Cleanup_System detects an error during processing, THEN THE Cleanup_System SHALL halt and provide rollback options
5. WHEN the Cleanup_System is interrupted, THE Cleanup_System SHALL save progress state to enable resumption
6. WHEN the Cleanup_System resumes after interruption, THE Cleanup_System SHALL verify the current state before continuing
7. WHEN the Cleanup_System operates, THE Cleanup_System SHALL never delete files directly without archiving first

### Requirement 8: Performance and Efficiency

**User Story:** As a developer, I want the cleanup process to execute quickly and efficiently, so that I can complete the cleanup with minimal downtime.

#### Acceptance Criteria

1. WHEN the Cleanup_System processes files, THE Cleanup_System SHALL process multiple files concurrently where safe
2. WHEN the Cleanup_System archives files, THE Cleanup_System SHALL use efficient file copy operations
3. WHEN the Cleanup_System scans directories, THE Cleanup_System SHALL cache directory listings to avoid redundant scans
4. WHEN the Cleanup_System generates reports, THE Cleanup_System SHALL stream output rather than loading all data into memory
5. WHEN the Cleanup_System completes operations, THE Cleanup_System SHALL complete within 5 minutes for 55 files
6. WHEN the Cleanup_System verifies checksums, THE Cleanup_System SHALL use efficient hashing algorithms
7. WHEN the Cleanup_System logs operations, THE Cleanup_System SHALL use buffered writes to minimize I/O overhead

---

**Document Version:** 1.0  
**Created:** February 11, 2026  
**Status:** Draft - Pending Review
