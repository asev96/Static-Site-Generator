import os
import shutil


def copy_files_recursive(source_dir_path, dest_dir_path):
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)
    for name in os.listdir(source_dir_path):
        from_file = os.path.join(source_dir_path, name)
        to_file = os.path.join(dest_dir_path, name)
        if os.path.isfile(from_file):
            print(f" * {from_file} -> {to_file}")
            shutil.copy(from_file, to_file)
        else:
            copy_files_recursive(from_file, to_file)
