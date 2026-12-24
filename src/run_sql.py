
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "adventureworks.duckdb"
SQL_PATH = BASE_DIR / "sql" / "analysis.sql"

con = duckdb.connect(str(DB_PATH), read_only=True)

sql = SQL_PATH.read_text(encoding="utf-8")
statements = [s.strip() for s in sql.split(";") if s.strip()]

for statement in statements:
    print("\n" + "=" * 60)
    print(statement)
    print("=" * 60)

    result = con.execute(statement).fetchdf()
    print(result.to_string(index=False))

con.close()
