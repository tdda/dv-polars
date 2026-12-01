help:
	@echo
	@echo 'make tdda-cli    --- Run the command-line TDDA examples'
	@echo 'make tdda-check  --- Validate data using precooked constraints'
	@echo 'make tdda-api    --- Use Python API to run the TDDA process'
	@echo 'make clean       --- Remove outputs'
	@echo


tdda-cli: user_data.parquet
	sh discover-edit-verify-detect.sh

tdda-check: user_data.parquet
	tdda detect user_data.parquet \
                    precooked/posit_constraints.tdda \
                    bads2.parquet \
                    --polars --per-constraint --interleave \
                    --report html --key user_id --dense
	tdda cat --polars bads2.parquet

tdda-api:
	python posit.py

clean:
	rm -f *.parquet *.tdda *.html *~


user_data.parquet: create_user_data.py
	python create_user_data.py
