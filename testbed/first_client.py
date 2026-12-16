"""First Modbus client, reads 5 holding registers from first_server.py"""
from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("127.0.0.1", port=5020)
client.connect()

reply = client.read_holding_registers(0 , count=5 , device_id=1)

if reply.isError():
    print("Error reply:", reply)
else:
    print("Values:", reply.registers)

client.close()