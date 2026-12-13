"""
Oracle Database Connectivity Example
"""

try:
    import oracledb

    print("Oracle module loaded successfully")

    connection = oracledb.connect(
        user="hotel_user",
        password="your_password",
        dsn="localhost/XEPDB1"
    )

    print("Connected to Oracle Database")

    connection.close()

except Exception as e:
    print("Oracle connection not established")
    print("Reason:", e)