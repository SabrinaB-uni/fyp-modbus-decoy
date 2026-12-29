"""First fake water-plant controller with 5 holding registers."""
import os

from pymodbus.datastore import (
    ModbusDeviceContext,
    ModbusSequentialDataBlock,
    ModbusServerContext,
)
from pymodbus.server import StartTcpServer

# Read settings from the environment; defaults are for running on the Mac
BIND = os.getenv("MODBUS_BIND", "127.0.0.1")
PORT = int(os.getenv("MODBUS_PORT", "5020"))

# tank level (cm), flow (L/min), pressure (kPa), temperature (C), pump (1 = on)
holding_registers = ModbusSequentialDataBlock(1, [742, 120, 35, 18, 1])
device = ModbusDeviceContext(hr=holding_registers)
context = ModbusServerContext(devices=device, single=True)

print(f"Modbus server running on {BIND}:{PORT}")
StartTcpServer(context, address=(BIND, PORT))