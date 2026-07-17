import os
import shutil
from utils.logger import logger

class OperationsHistory:
    """Manages an undo stack to roll back file movements safely."""
    def __init__(self):
        # A list of transactions. Each transaction is a list of dicts:
        # [{"original": path, "current": path, "created_dir": bool}]
        self._undo_stack = []

    def push_transaction(self, transaction):
        """Saves a completed structural rearrangement session to the history stack."""
        if transaction:
            self._undo_stack.append(transaction)

    def pop_transaction(self):
        """Retrieves the last transaction if available."""
        if self._undo_stack:
            return self._undo_stack.pop()
        return None

    def undo_last(self):
        """Reverses the last file organization block, restoring elements to original spots."""
        transaction = self.pop_transaction()
        if not transaction:
            logger.log("No recent operations found to undo.", "WARNING")
            return False

        logger.log(f"Initiating rollback sequence for {len(transaction)} items...", "INFO")
        reversed_actions = 0

        # Process in reverse order to ensure file operations unfold accurately
        for action in reversed(transaction):
            current_path = action["current"]
            original_path = action["original"]

            try:
                if os.path.exists(current_path):
                    # Ensure base folder exists if it was mutated
                    os.makedirs(os.path.dirname(original_path), exist_ok=True)
                    shutil.move(current_path, original_path)
                    reversed_actions += 1
                else:
                    logger.log(f"Cannot revert {os.path.basename(current_path)}: File missing from organized destination.", "WARNING")
            except Exception as e:
                logger.log(f"Failed to restore {os.path.basename(current_path)}: {str(e)}", "ERROR")

        # Clean up directories that were created but are now empty
        directories_created = set(action["current_dir"] for action in transaction if action.get("created_dir"))
        for directory in directories_created:
            try:
                if os.path.exists(directory) and not os.listdir(directory):
                    os.rmdir(directory)
                    logger.log(f"Removed empty generated directory: {os.path.basename(directory)}", "INFO")
            except Exception as e:
                logger.log(f"Clean up note: Could not remove directory {directory}: {str(e)}", "WARNING")

        logger.log(f"Rollback complete. Successfully reverted {reversed_actions} file operations.", "INFO")
        return True

    def clear(self):
        """Flushes execution history tracking records."""
        self._undo_stack.clear()