"""First Modbus client, reads 5 holding registers."""
import os

from pymodbus.client import ModbusTcpClient

HOST = os.getenv("MODBUS_HOST", "127.0.0.1")
PORT = int(os.getenv("MODBUS_PORT", "5020"))

client = ModbusTcpClient(HOST, port=PORT)
client.connect()

reply = client.read_holding_registers(0, count=5, device_id=1)

if reply.isError():
    print("Error reply:", reply)
else:
    print(f"Values from {HOST}:{PORT}:", reply.registers)

client.close()