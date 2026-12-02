#!/bin/sh
# Rebuild shopduck.duckdb from the raw files and the SQL scripts.
set -e
rm -f shopduck.duckdb shopduck.duckdb.wal
mkdir -p lake
duckdb shopduck.duckdb -f sql/schema.sql -f sql/load.sql \
  -f sql/tickets.sql -f sql/reports.sql -f sql/export.sql
