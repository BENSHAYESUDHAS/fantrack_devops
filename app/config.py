import os
import fastf1

# Enable FastF1 cache
CACHE_DIR = os.getenv("FASTF1_CACHE", "./cache")

if not os.path.exists(CACHE_DIR):
    os.makedirs(CACHE_DIR)

fastf1.Cache.enable_cache(CACHE_DIR)

# Default config
DEFAULT_YEAR = int(os.getenv("F1_YEAR", 2023))
DEFAULT_GP = os.getenv("F1_GP", "Monza")