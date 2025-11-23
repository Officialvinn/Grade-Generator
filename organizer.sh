#!/usr/bin/env bash
#Archives the CVS files into an archive folder with timestamp and logs actions

ARCHIVE_DIR="archive"
LOG_FILE="organizer.log"

mkdir -p "$ARCHIVE_DIR"

shopt -s nullglob
for f in *.csv; do
     timestamp=$(date "+%Y%m%d-%H%M%S")
    base="${f%.*}"
    ext="${f##*.}"
    newname="${base}-${timestamp}.${ext}"


    echo "========"
    echo "Archieved: $f -> $ARCHIVE_DIR/$newname"
    echo "Timestammp: $(date --iso-8601=seconds)"
    echo "Contents of $f:"
    cat "$f"
    echo ""
} >> "$LOG_FILE"

    mv "$f" "$ARCHIVE_DIR/$newname"
done

echo "Archiving complete. Log saved to $LOG_FILE."
