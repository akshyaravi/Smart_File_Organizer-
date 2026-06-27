import os
import sys
import shutil
import argparse
import logging
from typing import Dict, Any
from tqdm import tqdm

from utils import (
    load_config, get_category, create_folders,
    get_unique_filename, get_file_metadata, format_size
)

class FileOrganizer:
    """
    A class to handle the organization of files into category folders.
    """
    def __init__(self, folder_path: str, config: Dict[str, Any], dry_run: bool = False):
        self.folder_path = folder_path
        self.config = config
        self.dry_run = dry_run
        self.stats = {
            'Total': 0,
            'TotalSize': 0,
            'Categories': {cat: 0 for cat in config.get('category_names', [])}
        }
        self.setup_logging()

    def setup_logging(self) -> None:
        """Configure the logging module."""
        log_file = os.path.join(os.path.dirname(__file__), 'organizer.log')
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger('FileOrganizer')
        if self.dry_run:
            self.logger.info("Starting in DRY-RUN mode. No files will be moved.")

    def organize(self) -> None:
        """Main method to execute the organization process."""
        if not os.path.exists(self.folder_path):
            self.logger.error(f"Folder not found: {self.folder_path}")
            return
        if not os.path.isdir(self.folder_path):
            self.logger.error(f"Path is not a directory: {self.folder_path}")
            return

        self.logger.info(f"Creating folders in '{self.folder_path}'...")
        if not self.dry_run:
            create_folders(self.folder_path, self.config)

        try:
            items = os.listdir(self.folder_path)
        except Exception as e:
            self.logger.error(f"Error accessing directory: {e}")
            return

        files_to_process = [f for f in items if os.path.isfile(os.path.join(self.folder_path, f))]
        
        if not files_to_process:
            self.logger.info("No files found to organize.")
            return

        self.logger.info(f"Found {len(files_to_process)} files to process.")
        
        for item_name in tqdm(files_to_process, desc="Organizing Files", unit="file"):
            self._process_file(item_name)
            
        self.print_summary()

    def _process_file(self, item_name: str) -> None:
        """Processes a single file."""
        item_path = os.path.join(self.folder_path, item_name)
        filename, extension = os.path.splitext(item_name)
        category = get_category(extension, self.config)
        
        if category not in self.stats['Categories']:
            self.stats['Categories'][category] = 0

        dest_folder = os.path.join(self.folder_path, category)
        dest_path = os.path.join(dest_folder, item_name)
        dest_path = get_unique_filename(dest_path)

        size, date_str = get_file_metadata(item_path)

        action_msg = f"Moving '{item_name}' (Size: {format_size(size)}, Created: {date_str}) -> '{category}' as '{os.path.basename(dest_path)}'"
        
        if self.dry_run:
            self.logger.info(f"[DRY-RUN] {action_msg}")
        else:
            try:
                shutil.move(item_path, dest_path)
                self.logger.info(action_msg)
            except Exception as e:
                self.logger.error(f"Failed to move '{item_name}': {e}")
                return
                
        # Update statistics
        self.stats['Total'] += 1
        self.stats['TotalSize'] += size
        self.stats['Categories'][category] += 1

    def print_summary(self) -> None:
        """Prints the final summary report."""
        print("\n" + "="*20 + " SUMMARY " + "="*20)
        print(f"Total Files Processed: {self.stats['Total']}")
        print(f"Total Space Managed: {format_size(self.stats['TotalSize'])}\n")
        
        for cat, count in self.stats['Categories'].items():
            print(f"{cat}: {count}")
        print("="*49 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Smart File Organizer - Automatically sort files by extension.")
    parser.add_argument("folder_path", type=str, help="The path to the folder to organize.")
    parser.add_argument("--dry-run", action="store_true", help="Simulate the organization process without actually moving files.")
    parser.add_argument("--config", type=str, default="config.json", help="Path to a custom configuration JSON file.")
    
    args = parser.parse_args()
    
    # Load configuration
    config_path = os.path.join(os.path.dirname(__file__), args.config)
    config = load_config(config_path)
    
    organizer = FileOrganizer(args.folder_path, config, args.dry_run)
    organizer.organize()

if __name__ == "__main__":
    main()


