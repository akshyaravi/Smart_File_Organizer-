import os
import json
import datetime
from typing import Dict, Any, Tuple

def load_config(config_path: str = 'config.json') -> Dict[str, Any]:
    """
    Load the configuration from a JSON file.

    Args:
        config_path (str): The path to the configuration file.

    Returns:
        Dict[str, Any]: The configuration dictionary.
    """
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Configuration file '{config_path}' not found.")
        return {'categories': {}, 'category_names': []}

def get_category(extension: str, config: Dict[str, Any]) -> str:
    """
    Return category name based on file extension.

    Args:
        extension (str): The file extension (e.g., '.jpg').
        config (Dict[str, Any]): The configuration dictionary containing category mappings.

    Returns:
        str: The corresponding category name or 'Others' if not found.
    """
    extension = extension.lower()
    categories = config.get('categories', {})
    for category, exts in categories.items():
        if extension in exts:
            return category
    return 'Others'

def create_folders(base_folder: str, config: Dict[str, Any]) -> None:
    """
    Create category folders automatically inside the base folder.

    Args:
        base_folder (str): The target directory.
        config (Dict[str, Any]): The configuration dictionary containing category names.
    """
    category_names = config.get('category_names', [])
    for category in category_names:
        folder_path = os.path.join(base_folder, category)
        try:
            os.makedirs(folder_path, exist_ok=True)
        except Exception as e:
            print(f"Error creating folder '{folder_path}': {e}")

def get_unique_filename(dest_path: str) -> str:
    """
    Generates a unique filename by appending a counter if the file already exists.

    Args:
        dest_path (str): The intended destination path for the file.

    Returns:
        str: A unique destination path that does not overwrite an existing file.
    """
    if not os.path.exists(dest_path):
        return dest_path

    base, ext = os.path.splitext(dest_path)
    counter = 1
    new_path = f"{base}_{counter}{ext}"
    
    while os.path.exists(new_path):
        counter += 1
        new_path = f"{base}_{counter}{ext}"
        
    return new_path

def get_file_metadata(file_path: str) -> Tuple[int, str]:
    """
    Retrieve file size and creation date.

    Args:
        file_path (str): The absolute or relative path to the file.

    Returns:
        Tuple[int, str]: The file size in bytes and creation date as a formatted string.
    """
    try:
        stat = os.stat(file_path)
        size = stat.st_size
        creation_time = stat.st_ctime
        date_str = datetime.datetime.fromtimestamp(creation_time).strftime('%Y-%m-%d %H:%M:%S')
        return size, date_str
    except Exception:
        return 0, "Unknown"

def format_size(size_in_bytes: int) -> str:
    """
    Convert size in bytes to a human-readable format.
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_in_bytes < 1024.0:
            return f"{size_in_bytes:.2f} {unit}"
        size_in_bytes /= 1024.0
    return f"{size_in_bytes:.2f} PB"
