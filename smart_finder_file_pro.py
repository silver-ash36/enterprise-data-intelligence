import os
import string
import json
import platform
from concurrent.futures import ThreadPoolExecutor, as_completed

# Import central configuration
from config import (
    FILE_IDENTIFIERS,
    MAX_FILE_SIZE_MB,
    ENABLE_SYSTEM_SCAN,
    CACHE_ENABLED,
    MAX_WORKERS
)


class SmartFileFinderPro:
    """
    Smart file detection engine
    موتور جستجوی هوشمند فایل
    """

    def __init__(self, user_identifier=None):

        # Copy identifiers to avoid modifying original config list
        self.identifiers = FILE_IDENTIFIERS.copy()

        if user_identifier:
            self.identifiers.append(user_identifier)

        self.allowed_extensions = [".csv", ".txt", ".xlsx"]

        self.check_lines = 25
        self.max_workers = MAX_WORKERS
        self.max_file_size = MAX_FILE_SIZE_MB * 1024 * 1024
        self.enable_system_scan = ENABLE_SYSTEM_SCAN
        self.cache_enabled = CACHE_ENABLED
        self.cache_file = "file_finder_cache.json"

        self.paths_to_search = self._get_priority_paths()

    def _get_priority_paths(self):
        """Priority folders to scan first"""
        script_folder = os.getcwd()
        home = os.path.expanduser("~")

        return [
            script_folder,
            os.path.join(home, "Downloads"),
            os.path.join(home, "Desktop"),
            os.path.join(home, "Documents")
        ]

    def _load_cache(self):
        """Load cached last found file"""
        if not self.cache_enabled:
            return None

        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, "r") as f:
                    return json.load(f)
            except:
                return None
        return None

    def _save_cache(self, path):
        """Save last found file to cache"""
        if not self.cache_enabled:
            return

        try:
            with open(self.cache_file, "w") as f:
                json.dump({"last_found": path}, f)
        except:
            pass

    def _scan_folder(self, path):
        """Scan folder recursively"""
        for root, dirs, files in os.walk(path):
            for file in files:
                if file.lower().endswith(tuple(self.allowed_extensions)):
                    full_path = os.path.join(root, file)

                    if os.path.getsize(full_path) > self.max_file_size:
                        continue

                    # Check filename match
                    if any(idf.lower() in file.lower()
                           for idf in self.identifiers):
                        return full_path
        return None

    def find_file(self):
        """
        Main public method
        متد اصلی برای پیدا کردن فایل
        """

        # Step 1: check cache
        cache = self._load_cache()
        if cache:
            cached = cache.get("last_found")
            if cached and os.path.exists(cached):
                return cached

        # Step 2: search priority paths
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {
                executor.submit(self._scan_folder, path): path
                for path in self.paths_to_search
                if os.path.exists(path)
            }

            for future in as_completed(futures):
                result = future.result()
                if result:
                    self._save_cache(result)
                    return result

        return None