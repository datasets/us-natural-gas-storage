#!/bin/sh
# Download EIA's Weekly Natural Gas Storage Report history (all weeks since 2010, by region) into archive/.
set -eu
mkdir -p "$(dirname "$0")/../archive"
cd "$(dirname "$0")/../archive"
curl -sSfL -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" -o ngshistory.xls \
  https://ir.eia.gov/ngs/ngshistory.xls
