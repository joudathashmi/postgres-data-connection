import psycopg2
import subprocess
import time
import os
import signal

# SSH & DB details
ssh_host = "20.74.212.197"
ssh_user = "pguser"
ssh_pem = "pguser.pem"   # Path to your PEM file

db_host = "localhost"
db_name = "opportunity_matcher"
db_user = "admin"
db_password = "NTWWYxDsP2gzma4cp9Pt6Ivv9jGy4o"
db_port = 5432
local_port = 5433  # Local port for the tunnel

try:
    # Create SSH tunnel using subprocess
    print("🔗 Creating SSH tunnel...")
    ssh_cmd = [
        "ssh", "-i", ssh_pem, "-L", f"{local_port}:{db_host}:{db_port}",
        "-N", "-f", f"{ssh_user}@{ssh_host}"
    ]
    
    # Start SSH tunnel
    tunnel_process = subprocess.Popen(ssh_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(2)  # Wait for tunnel to establish
    
    print(f"SSH tunnel established at local port {local_port}")
    
    try:
        # Connect to PostgreSQL through the tunnel
        conn = psycopg2.connect(
            host="127.0.0.1",      # Localhost because of tunnel
            port=local_port,
            database=db_name,
            user=db_user,
            password=db_password
        )
        
        cur = conn.cursor()
        cur.execute("SELECT version();")
        db_version = cur.fetchone()
        
        print("Connected to PostgreSQL:", db_version)
        
        # List schemas
        print("\nSchemas:")
        cur.execute("SELECT schema_name FROM information_schema.schemata;")
        for row in cur.fetchall():
            print(" -", row[0])

        # List tables in public schema
        print("\nTables in 'public' schema:")
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """)
        tables = cur.fetchall()
        for row in tables:
            print(" -", row[0])

        # For each table, list columns
        print("\nTable structures:")
        for (table,) in tables:
            print(f"\n>> {table}")
            cur.execute("""
                SELECT column_name, data_type, is_nullable
                FROM information_schema.columns
                WHERE table_schema = 'public' AND table_name = %s
                ORDER BY ordinal_position;
            """, (table,))
            for col in cur.fetchall():
                print(f"   {col[0]} ({col[1]}) nullable={col[2]}")

        cur.close()
        conn.close()
        print("\n✅ Database connection closed successfully!")
        
    finally:
        # Clean up SSH tunnel
        if 'tunnel_process' in locals():
            tunnel_process.terminate()
            print("🔗 SSH tunnel closed")

except FileNotFoundError:
    print(f"❌ Error: PEM file '{ssh_pem}' not found!")
except subprocess.CalledProcessError as e:
    print(f"❌ Error: SSH tunnel creation failed: {e}")
except psycopg2.Error as e:
    print(f"❌ Error: Database connection failed: {e}")
except Exception as e:
    print(f"❌ Unexpected error: {e}")