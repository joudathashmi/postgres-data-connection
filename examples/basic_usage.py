#!/usr/bin/env python3
"""
Basic usage example for PostgreSQL Data Connection

This example demonstrates how to use the PostgreSQL connection script
with custom configuration and error handling.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PostgresIsnsertion import *

def custom_database_exploration():
    """
    Example of custom database exploration after connection
    """
    # Your custom database queries and operations would go here
    print("🔍 Custom database exploration example")
    print("This is where you would add your specific database operations")
    
    # Example: Query specific tables
    # cur.execute("SELECT COUNT(*) FROM Opportunity")
    # count = cur.fetchone()
    # print(f"Total opportunities: {count[0]}")

def main():
    """
    Main function demonstrating basic usage
    """
    print("🚀 PostgreSQL Data Connection - Basic Usage Example")
    print("=" * 60)
    
    # Configuration example (modify as needed)
    print("📋 Configuration:")
    print(f"SSH Host: {ssh_host}")
    print(f"SSH User: {ssh_user}")
    print(f"Database: {db_name}")
    print(f"Local Port: {local_port}")
    print()
    
    # The main connection logic is in PostgresIsnsertion.py
    # This example shows how you might extend it
    
    print("💡 Tips:")
    print("- Modify connection parameters in PostgresIsnsertion.py")
    print("- Add your custom database operations after connection")
    print("- Use proper error handling for production code")
    print("- Consider using environment variables for sensitive data")

if __name__ == "__main__":
    main()
