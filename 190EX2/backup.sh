#!/bin/bash

source_dir="."
backup_dir="Backup"

mkdir -p "$backup_dir"

for file in "$source_dir"/*.txt
do
    if [ -f "$file" ]; then
        cp "$file" "$backup_dir/"
        echo "Copied $file"
    fi
done

echo "Backup completed successfully!"
