#!/bin/bash

echo "========================="
echo "SERVER AUDIT STARTING"
echo "========================="

mkdir -p reports

echo "Checking required files..."

if [ ! -f data/server_usage.txt ]; then
    echo "ERROR: Missing server_usage.txt"
    exit 1
fi

if [ ! -f scripts/check_usage.py ]; then
    echo "ERROR: Missing check_usage.py"
    exit 1
fi

echo "Running audit..."

/c/Python314/python scripts/check_usage.py > reports/disk_report.txt

echo ""
echo "Audit Complete"
echo ""

echo "Displaying Report:"
cat reports/disk_report.txt

echo ""
echo "Project Structure:"
ls -R
