#!/bin/sh
set -x

python create_user_data.py

tdda discover --polars -x user_data.parquet constraints.tdda
tdda verify --polars user_data.parquet constraints.tdda

python edit_by_hand.py

tdda verify --polars user_data.parquet constraints_tighter.tdda
tdda detect --polars user_data.parquet constraints_tighter.tdda bads.parquet

tdda cat --polars bads.parquet
