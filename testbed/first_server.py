'''first fake water plant controller with 5 registers'''

from pymodbus.datastore import(
    ModbusDeviceContext,
    ModbusSequentialDataBlock,
    ModbusServerContext
)

from pymodbus.server import StartTcpServer

#VALUES = tanklevel(cm), flow(L/min), pressure(kPa), temperature (C), pump (1 = on)
holding_registers = ModbusSequentialDataBlock(1, [742, 120, 35, 18, 1])

#device: block in holding register
device = ModbusDeviceContext(hr=holding_registers)

#true= one device answered every device unit
context = ModbusServerContext(devices=device, single=True)

print("Modbus server running on 127.0.0.1:5020 (Ctrl C to stop)")
StartTcpServer(context, address=("127.0.0.1", 5020))