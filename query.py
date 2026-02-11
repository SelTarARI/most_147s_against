import sqlite3
import pandas as pd

conn = sqlite3.connect("snooker_147s.db")

query = """
SELECT
    Opponent AS opponent_name,
    COUNT(*) AS conceded_147s
FROM maximum_breaks
GROUP BY Opponent
ORDER BY conceded_147s DESC;
"""

result = pd.read_sql_query(query, conn)
conn.close()

print(result.head(20))
