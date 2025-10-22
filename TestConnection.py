import psycopg

conn = psycopg.connect(
    host="aws-1-us-east-2.pooler.supabase.com",
    port=5432,
    dbname="postgres",
    user="postgres.kopnskubhottygeazkyo",
    password="m1Yubte7MHIQ7KdF",
    sslmode="require"
)

with conn.cursor() as cur:
    cur.execute('SELECT * FROM "TestTable";')
    rows = cur.fetchall()
    for row in rows:
        print(row)

conn.close()
