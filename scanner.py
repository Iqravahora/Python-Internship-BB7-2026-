import os
import hashlib


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while True:
                data = file.read(65536)

                if not data:
                    break

                sha256.update(data)

        return sha256.hexdigest()

    except (PermissionError, OSError):
        return None


def scan_folder(folder_path):

    file_hashes = {}
    duplicate_files = []
    total_files = 0

    for root, dirs, files in os.walk(folder_path):

        for filename in files:

            file_path = os.path.join(root, filename)
            total_files += 1

            file_hash = calculate_hash(file_path)

            if file_hash is None:
                continue

            if file_hash in file_hashes:

                duplicate_files.append({
                    "original": file_hashes[file_hash],
                    "duplicate": file_path
                })

            else:
                file_hashes[file_hash] = file_path

    unique_files = len(file_hashes)
    duplicate_count = len(duplicate_files)

    return total_files, unique_files, duplicate_count, duplicate_files