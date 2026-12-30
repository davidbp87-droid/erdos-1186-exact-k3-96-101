#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 verify_witnesses.py witnesses.txt
python3 check_cert.py certs/cert_96.json certs/cert_97.json certs/cert_98.json certs/cert_99.json certs/cert_100.json certs/cert_101.json
python3 tests.py
echo "ALL CHECKS PASSED"
