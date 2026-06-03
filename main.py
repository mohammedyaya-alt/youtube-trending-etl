import ingest
import transform
import load

print("--- starting ETL pipeline ---")
print("step 1: ingesting...")
ingest.run()
print("step 2: transforming...")
transform.run()
print("step 3: loading...")
load.run()
print("--- pipeline complete ---")