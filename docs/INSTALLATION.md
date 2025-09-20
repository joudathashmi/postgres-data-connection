# Installation Guide

## System Requirements

- Python 3.7 or higher
- SSH client (usually pre-installed on Unix systems)
- PostgreSQL client libraries
- Network access to the target PostgreSQL server

## Step-by-Step Installation

### 1. Clone the Repository

```bash
git clone https://github.com/joudathashmi/postgres-data-connection.git
cd postgres-data-connection
```

### 2. Set Up Virtual Environment

**On macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**On Windows:**
```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure SSH Key

1. Ensure your SSH private key has proper permissions:
   ```bash
   chmod 600 your-private-key.pem
   ```

2. Test SSH connection:
   ```bash
   ssh -i your-private-key.pem username@your-server-ip
   ```

### 5. Configure Database Connection

Edit `PostgresIsnsertion.py` with your connection details:

```python
# SSH & DB details
ssh_host = "your-server-ip"
ssh_user = "your-ssh-username"
ssh_pem = "path/to/your/private-key.pem"

db_host = "localhost"
db_name = "your-database-name"
db_user = "your-db-username"
db_password = "your-db-password"
db_port = 5432
```

### 6. Test the Connection

```bash
python PostgresIsnsertion.py
```

## Troubleshooting Installation

### Common Issues

1. **Permission denied (publickey)**
   - Check SSH key permissions: `chmod 600 your-key.pem`
   - Verify the key is in the correct location
   - Ensure the public key is added to the server

2. **Module not found errors**
   - Ensure virtual environment is activated
   - Reinstall dependencies: `pip install -r requirements.txt`

3. **Connection timeout**
   - Check network connectivity
   - Verify server IP and port
   - Check firewall settings

### Verification Steps

1. **Test SSH connection:**
   ```bash
   ssh -i your-key.pem user@server-ip
   ```

2. **Test PostgreSQL connection (if direct access available):**
   ```bash
   psql -h server-ip -U username -d database_name
   ```

3. **Run the script:**
   ```bash
   python PostgresIsnsertion.py
   ```

## Environment Variables (Optional)

For enhanced security, you can use environment variables:

```bash
export SSH_HOST="your-server-ip"
export SSH_USER="your-username"
export DB_NAME="your-database"
export DB_USER="your-db-username"
export DB_PASSWORD="your-db-password"
```

Then modify the script to use these variables:

```python
import os

ssh_host = os.getenv("SSH_HOST", "default-host")
ssh_user = os.getenv("SSH_USER", "default-user")
# ... etc
```
