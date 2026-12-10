# Databricks project configuration.
# Edit these values to match your Unity Catalog volume or ADLS Gen2 paths.
CATALOG = "ecommerce"
BRONZE_SCHEMA = "bronze"
SILVER_SCHEMA = "silver"
GOLD_SCHEMA = "gold"

# Recommended for classroom setup: create a UC volume named landing in ecommerce.
LANDING_BASE = "/Volumes/ecommerce/bronze/landing"
BRONZE_BASE = "/Volumes/ecommerce/bronze/data"
SILVER_BASE = "/Volumes/ecommerce/silver/data"
GOLD_BASE = "/Volumes/ecommerce/gold/data"

# Optional direct ADLS paths. Configure access through Unity Catalog, not embedded keys.
# Example: abfss://landing@<storage-account>.dfs.core.windows.net/ecommerce
ADLS_LANDING_BASE = ""
ADLS_CHECKPOINT_BASE = ""

# Set True only if the above ADLS paths are configured and accessible.
USE_ABFSS_PATHS = False

def source_path(filename):
    return f"{LANDING_BASE}/{filename}"

def table_name(schema, table):
    return f"{CATALOG}.{schema}.{table}"
