def write_file(file_type, file_name, file_location):
    with open(f"{file_location}/{file_name}.{file_type}", "w") as f:
        f.write("")