import os
import shutil
from config.extensions import EXTENSION_MAPS, DEFAULT_OTHER_DIR
from core.history import OperationsHistory
from utils.logger import logger

class FileOrganizer:
    """Executes sorting patterns across root paths while computing file system deltas."""
    def __init__(self):
        self.history = OperationsHistory()

    def get_category(self, filename):
        """Determines target category directory string given a specific filename extension match."""
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        for category, extensions in EXTENSION_MAPS.items():
            if ext in extensions:
                return category
        return DEFAULT_OTHER_DIR

    def organize_directory(self, target_directory):
        """Scans flat files out of a raw directory level and maps them down to sorted subdirectories."""
        if not target_directory or not os.path.exists(target_directory):
            logger.log("Invalid directory targeted for organization workflow.", "ERROR")
            return {"status": "error", "moved": 0}

        logger.log(f"Scanning target node: {target_directory}", "INFO")
        
        # Gather only top-level files to prevent scanning into structured category spaces recursively
        all_items = os.listdir(target_directory)
        files_to_process = [
            item for item in all_items 
            if os.path.isfile(os.path.join(target_directory, item))
        ]

        if not files_to_process:
            logger.log("No isolated source files detected for sorting operations.", "WARNING")
            return {"status": "empty", "moved": 0}

        current_transaction = []
        stats = {cat: 0 for cat in EXTENSION_MAPS.keys()}
        stats[DEFAULT_OTHER_DIR] = 0
        total_moved = 0

        for filename in files_to_process:
            source_path = os.path.join(target_directory, filename)
            category = self.get_category(filename)
            destination_dir = os.path.join(target_directory, category)
            
            # Determine if target structural sub-folder already existed
            dir_existed = os.path.exists(destination_dir)
            if not dir_existed:
                try:
                    os.makedirs(destination_dir, exist_ok=True)
                except Exception as e:
                    logger.log(f"Directory structural build exception at '{category}': {str(e)}", "ERROR")
                    continue

            # Determine a safe file path destination variant if names collide
            base_name, ext = os.path.splitext(filename)
            counter = 1
            destination_path = os.path.join(destination_dir, filename)
            
            while os.path.exists(destination_path):
                destination_path = os.path.join(destination_dir, f"{base_name}_{counter}{ext}")
                counter += 1

            try:
                shutil.move(source_path, destination_path)
                
                # Append transaction ledger records to enable perfect undo rollbacks
                current_transaction.append({
                    "original": source_path,
                    "current": destination_path,
                    "current_dir": destination_dir,
                    "created_dir": not dir_existed
                })
                
                stats[category] += 1
                total_moved += 1
                logger.log(f"Moved: '{filename}' -> '{category}/'", "INFO")
            except Exception as e:
                logger.log(f"Operation failure transferring '{filename}': {str(e)}", "ERROR")

        if current_transaction:
            self.history.push_transaction(current_transaction)
            logger.log(f"Successfully sorted folder. Moved {total_moved} files absolute configuration layout.", "INFO")
            return {"status": "success", "moved": total_moved, "breakdown": stats}
        
        return {"status": "no_change", "moved": 0}

    def undo_last_operation(self):
        """Triggers history tracking layers to shift files back into base directory levels."""
        return self.history.undo_last()