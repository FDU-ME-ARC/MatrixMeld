
"""
Copyright (c) 2025 ADORA
All rights reserved.
Automatically generated file for pytest/cocotb based CGRA call function from ADORA.
Generated on: 2025-09-14 17:56:20

"""
from test_runif import DeviceData, DeviceConfig, DeviceStream, DeviceRuntime
from typing import List
from numpy import ndarray

async def aux_stream(
    stream: DeviceStream, config: List[DeviceConfig], 
    iptrs: List[DeviceData], idata: List, 
    optrs: List[DeviceData], odata: List, olen: List):
    """
    Execute a device stream workflow.

    Parameters
    ----------
    stream : DeviceStream
        The device stream instance to operate on.
    config : List[DeviceConfig]
        Configuration objects to apply before execution.
    iptrs : List[DeviceData]
        Device pointers for input buffers.
    idata : List
        Host-side input data corresponding to `iptrs`.
    optrs : List[DeviceData]
        Device pointers for output buffers.
    odata : List
        Host-side output data containers corresponding to `optrs`.
    olen : List[int]
        Expected output lengths for each output buffer.
    """
    # ------------------------------
    # 1. Apply stream configuration
    # ------------------------------
    await stream.apply(config)
    await stream.config(config_id=0)
    # ------------------------------
    # 2. Host -> Device transfer
    # ------------------------------
    for i in range(len(iptrs)):
        await stream.memcpyHostToDevice(d_data=iptrs[i], h_data=idata[i], size=len(idata[i]))
    # ------------------------------
    # 3. Execute on device
    # ------------------------------
    await stream.execution_start()
    await stream.execution_finish()
    # ------------------------------
    # 4. Device → Host transfer
    # ------------------------------
    for i in range(len(optrs)):
        await stream.memcpyDeviceToHost(d_data=optrs[i], h_data=odata[i], size=olen[i])

    ## await stream.release()
    return

def DeviceData_Pong(ptr : DeviceData) -> DeviceData:
    new_ptr = DeviceData(ptr.address+ptr.size, ptr.size)
    return new_ptr
  
async def aux_stream_pingpong(
    stream: DeviceStream, 
    # config: List[DeviceConfig], 
    config_id:int,
    iptrs: List[DeviceData], idata: List[ndarray], 
    optrs: List[DeviceData], odata: List, olen: List, 
    pingpong: bool):
    """
    Execute a device stream workflow.

    Parameters
    ----------
    stream : DeviceStream
        The device stream instance to operate on.
    config : List[DeviceConfig]
        Configuration objects to apply before execution.
    iptrs : List[DeviceData]
        Device pointers for input buffers.
    idata : List
        Host-side input data corresponding to `iptrs`.
    optrs : List[DeviceData]
        Device pointers for output buffers.
    odata : List
        Host-side output data containers corresponding to `optrs`.
    olen : List[int]
        Expected output lengths for each output buffer.
    pingpong : bool
        Indicates the pingpong phase(ping-phase or pong-phase)
    """
    # ------------------------------
    # 1. Apply stream configuration
    # ------------------------------     
    await stream.config(config_id=config_id)
        # ------------------------------
    # 2. Host -> Device transfer
    # ------------------------------
    for i in range(len(iptrs)):
        if(pingpong == 0):
            await stream.memcpyHostToDevice(d_data=iptrs[i], h_data=idata[i], size=len(idata[i]), depend_type=2)
        else:
            await stream.memcpyHostToDevice(DeviceData_Pong(iptrs[i]), h_data=idata[i], size=len(idata[i]), depend_type=2)

    # ------------------------------
    # 3. Execute on device
    # ------------------------------
    await stream.execution_start()
    await stream.execution_finish()
    # ------------------------------
    # 4. Device → Host transfer
    # ------------------------------
    for i in range(len(optrs)):
        if(pingpong == 0):
            await stream.memcpyDeviceToHost(d_data=optrs[i], h_data=odata[i], size=olen[i])
        else :
            await stream.memcpyDeviceToHost(DeviceData_Pong(optrs[i]), h_data=odata[i], size=olen[i])
    
    # await stream.synchronize()

    # await stream.release()
    return

async def aux_stream_pingpong_init(
    stream: DeviceStream, config: List[DeviceConfig]
    ):
    """
    Apply stream configuration
    """
    cfg_copy = list(config)
    await stream.apply(cfg_copy)  
    await stream.config(config_id=0)
    
    # await stream.release()
    return

## ===----------------------------------------------------------------------===//
## Configuration Data 
## ===----------------------------------------------------------------------===//
""" kernel: GEMMOS,  cfgNum: 593"""
cfgbit_GEMMOS = [
		0x8000, 0x4000, 0x0010,
		0xfe00, 0x003f, 0x0011,
		0x0000, 0x0000, 0x0012,
		0x0000, 0x0308, 0x0013,
		0xa000, 0x4000, 0x0018,
		0xfe00, 0x003f, 0x0019,
		0x0000, 0x0000, 0x001a,
		0x0000, 0x0308, 0x001b,
		0xb000, 0x0000, 0x0020,
		0x0160, 0x003a, 0x0021,
		0x0000, 0x0000, 0x0022,
		0x0000, 0x0008, 0x0023,
		0x9000, 0x4000, 0x0028,
		0xfe00, 0x003f, 0x0029,
		0x0000, 0x0000, 0x002a,
		0x0000, 0x0288, 0x002b,
		0xc000, 0x0000, 0x0038,
		0x0260, 0x003a, 0x0039,
		0x0000, 0x0000, 0x003a,
		0x0000, 0x0008, 0x003b,
		0xd000, 0x4000, 0x0040,
		0xfe00, 0x003f, 0x0041,
		0x0000, 0x0000, 0x0042,
		0x0000, 0x2888, 0x0043,
		0x0000, 0x0000, 0x0044,
		0xf000, 0x4000, 0x0048,
		0xfe00, 0x003f, 0x0049,
		0x0000, 0x0000, 0x004a,
		0x0000, 0x2908, 0x004b,
		0x0080, 0x0000, 0x004c,
		0x8000, 0x4000, 0x0050,
		0xfe00, 0x003f, 0x0051,
		0x0000, 0x0000, 0x0052,
		0x0000, 0x0388, 0x0053,
		0xe000, 0x4000, 0x0058,
		0xfe00, 0x003f, 0x0059,
		0x0000, 0x0000, 0x005a,
		0x0000, 0x2888, 0x005b,
		0x0000, 0x0000, 0x005c,
		0xd000, 0x0000, 0x0060,
		0x0260, 0x003a, 0x0061,
		0x0000, 0x0000, 0x0062,
		0x0000, 0x0008, 0x0063,
		0xa000, 0x0000, 0x0068,
		0x0160, 0x003a, 0x0069,
		0x0000, 0x0000, 0x006a,
		0x0000, 0x0008, 0x006b,
		0xb000, 0x0000, 0x0070,
		0x0160, 0x003a, 0x0071,
		0x0000, 0x0000, 0x0072,
		0x0000, 0x0008, 0x0073,
		0xc000, 0x0000, 0x0078,
		0x0160, 0x003a, 0x0079,
		0x0000, 0x0000, 0x007a,
		0x0000, 0x0008, 0x007b,
		0x9000, 0x4000, 0x0080,
		0xfe00, 0x003f, 0x0081,
		0x0000, 0x0000, 0x0082,
		0x0000, 0x0188, 0x0083,
		0x0000, 0x0000, 0x00a1,
		0x0000, 0x0000, 0x00a8,
		0x0002, 0x0000, 0x00a9,
		0x0000, 0x0020, 0x00b0,
		0x0002, 0x0000, 0x00b1,
		0x1000, 0x0800, 0x00b8,
		0x0022, 0x0000, 0x00b9,
		0x0000, 0x0040, 0x00c0,
		0x0006, 0x0000, 0x00c1,
		0x0100, 0x2000, 0x00c8,
		0x0002, 0x0000, 0x00c9,
		0x4000, 0xa000, 0x00d0,
		0x0002, 0x0000, 0x00d1,
		0x8000, 0xa020, 0x00d8,
		0x000c, 0x0000, 0x00d9,
		0x0100, 0xa800, 0x00e0,
		0x0000, 0x0000, 0x00e1,
		0x0000, 0x8800, 0x00e8,
		0x0004, 0x0000, 0x00e9,
		0x4000, 0x8010, 0x00f0,
		0x0034, 0x0000, 0x00f1,
		0x4000, 0x0000, 0x00f8,
		0x0034, 0x0000, 0x00f9,
		0x0000, 0x0000, 0x0100,
		0x0004, 0x0000, 0x0101,
		0x0004, 0x0000, 0x0109,
		0x0000, 0x1008, 0x0130,
		0x0a00, 0x0000, 0x0131,
		0x0000, 0x0308, 0x0140,
		0x1100, 0x0000, 0x0141,
		0x0000, 0x002a, 0x0148,
		0x0300, 0x0000, 0x0149,
		0x0010, 0x8009, 0x014a,
		0x0005, 0x0000, 0x014b,
		0x0000, 0x3008, 0x0150,
		0x1c00, 0x0000, 0x0151,
		0x0000, 0x0008, 0x0158,
		0x0a00, 0x0000, 0x0159,
		0x0000, 0x500a, 0x0160,
		0x0c00, 0x0000, 0x0161,
		0x0000, 0x012a, 0x0170,
		0x0200, 0x0000, 0x0171,
		0x0010, 0x800a, 0x0172,
		0x0005, 0x0000, 0x0173,
		0x0000, 0x0308, 0x0178,
		0x0a00, 0x0000, 0x0179,
		0x0000, 0x0308, 0x0180,
		0x0a00, 0x0000, 0x0181,
		0x0000, 0x002a, 0x0190,
		0x0300, 0x0000, 0x0191,
		0x0010, 0x8009, 0x0192,
		0x0005, 0x0000, 0x0193,
		0x0000, 0x1800, 0x01b9,
		0x0010, 0x1100, 0x01c1,
		0x0000, 0xd200, 0x01c9,
		0x0006, 0x0000, 0x01ca,
		0x4000, 0x0400, 0x01d0,
		0x0000, 0xda00, 0x01d1,
		0x0002, 0x0000, 0x01d2,
		0x8000, 0x0000, 0x01d8,
		0x0000, 0x4204, 0x01d9,
		0x0000, 0x0000, 0x01da,
		0x0001, 0x0000, 0x01e0,
		0x0000, 0x0200, 0x01e1,
		0x4c40, 0xc200, 0x01e9,
		0x0000, 0x0000, 0x01ea,
		0x0003, 0x0600, 0x01f0,
		0xb000, 0x0001, 0x01f1,
		0x0004, 0x0000, 0x01f2,
		0x0000, 0x0600, 0x01f8,
		0x8000, 0xd801, 0x01f9,
		0x0000, 0x0000, 0x01fa,
		0x0000, 0x0400, 0x0200,
		0x800c, 0xd001, 0x0201,
		0x0000, 0x0000, 0x0202,
		0x0000, 0x0400, 0x0208,
		0x8000, 0xc001, 0x0209,
		0x0006, 0x0000, 0x020a,
		0x0000, 0x0000, 0x0210,
		0x8008, 0x0100, 0x0211,
		0x0001, 0x0000, 0x0212,
		0x2000, 0x0000, 0x0218,
		0x0000, 0xc000, 0x0219,
		0x0000, 0x0000, 0x021a,
		0x0000, 0x012a, 0x0238,
		0x0200, 0x0000, 0x0239,
		0x0010, 0x8008, 0x023a,
		0x0005, 0x0000, 0x023b,
		0x0000, 0x002a, 0x0240,
		0x0200, 0x0000, 0x0241,
		0x0010, 0x8009, 0x0242,
		0x0005, 0x0000, 0x0243,
		0x0000, 0x500a, 0x0258,
		0x0c00, 0x0000, 0x0259,
		0x0000, 0x032a, 0x0260,
		0x0200, 0x0000, 0x0261,
		0x0010, 0x800a, 0x0262,
		0x0005, 0x0000, 0x0263,
		0x0000, 0x22ef, 0x0268,
		0xd333, 0x0004, 0x0269,
		0x0010, 0x0050, 0x026a,
		0x0004, 0x0000, 0x026b,
		0x0000, 0x002a, 0x0270,
		0x0400, 0x0000, 0x0271,
		0x0010, 0x8009, 0x0272,
		0x0005, 0x0000, 0x0273,
		0x0000, 0x500a, 0x0278,
		0x0b00, 0x0000, 0x0279,
		0x0000, 0x0008, 0x0280,
		0x0a00, 0x0000, 0x0281,
		0x0000, 0x2008, 0x0288,
		0x0b00, 0x0000, 0x0289,
		0x0000, 0x0208, 0x0290,
		0x0a00, 0x0000, 0x0291,
		0x0000, 0x002a, 0x0298,
		0x0100, 0x0000, 0x0299,
		0x0010, 0x8009, 0x029a,
		0x0005, 0x0000, 0x029b,
		0x0000, 0x0000, 0x02c9,
		0x0000, 0x0200, 0x02d1,
		0x0000, 0x0100, 0x02d8,
		0x0000, 0xc200, 0x02d9,
		0x0006, 0x0000, 0x02da,
		0x0000, 0xc204, 0x02e1,
		0x0006, 0x0000, 0x02e2,
		0x0001, 0x00c0, 0x02e8,
		0x0000, 0x0200, 0x02e9,
		0x0000, 0x1002, 0x02f0,
		0x4000, 0x4000, 0x02f1,
		0x0000, 0x0000, 0x02f2,
		0x0800, 0xcc80, 0x02f9,
		0x0000, 0x0000, 0x02fa,
		0x3003, 0x0040, 0x0300,
		0x1000, 0x030c, 0x0301,
		0x0001, 0x0000, 0x0302,
		0x0000, 0x1000, 0x0308,
		0xa000, 0x9800, 0x0309,
		0x0002, 0x0000, 0x030a,
		0x5000, 0x04c0, 0x0310,
		0x0000, 0x4000, 0x0311,
		0x0008, 0x0000, 0x0312,
		0x8000, 0xc000, 0x0319,
		0x0006, 0x0000, 0x031a,
		0x0000, 0xc000, 0x0321,
		0x0000, 0x0000, 0x0322,
		0x0000, 0xc000, 0x0329,
		0x0000, 0x0000, 0x032a,
		0x0000, 0x0208, 0x0360,
		0x1900, 0x0000, 0x0361,
		0x0000, 0x012a, 0x0370,
		0x0100, 0x0000, 0x0371,
		0x0010, 0x800b, 0x0372,
		0x0005, 0x0000, 0x0373,
		0x0000, 0x12ef, 0x0378,
		0x6333, 0x0004, 0x0379,
		0x0010, 0x0050, 0x037a,
		0x0004, 0x0000, 0x037b,
		0x0000, 0x002a, 0x0388,
		0x0100, 0x0000, 0x0389,
		0x0010, 0x800c, 0x038a,
		0x0005, 0x0000, 0x038b,
		0x0000, 0x12ef, 0x0390,
		0x6343, 0x0008, 0x0391,
		0x0010, 0x0052, 0x0392,
		0x0004, 0x0000, 0x0393,
		0x0000, 0x0108, 0x0398,
		0x0900, 0x0000, 0x0399,
		0x0000, 0x002a, 0x03a0,
		0x0300, 0x0000, 0x03a1,
		0x0010, 0x8008, 0x03a2,
		0x0005, 0x0000, 0x03a3,
		0x8000, 0x0001, 0x03e8,
		0x0000, 0xc400, 0x03e9,
		0x0006, 0x0000, 0x03ea,
		0x0000, 0xc200, 0x03f1,
		0x0006, 0x0000, 0x03f2,
		0x0014, 0x0a00, 0x03f9,
		0x2000, 0x0000, 0x0400,
		0x0001, 0xc002, 0x0401,
		0x0008, 0x0000, 0x0402,
		0x0008, 0x0000, 0x0408,
		0x8000, 0xc08c, 0x0409,
		0x0000, 0x0000, 0x040a,
		0xb000, 0xc00c, 0x0411,
		0x0000, 0x0000, 0x0412,
		0x4000, 0x0000, 0x0418,
		0x3000, 0x1801, 0x0419,
		0x0008, 0x0000, 0x041a,
		0x0008, 0x0000, 0x0420,
		0x9008, 0x1381, 0x0421,
		0x0000, 0x0440, 0x0428,
		0x4000, 0xc001, 0x0429,
		0x0000, 0x0000, 0x042a,
		0x0000, 0x0000, 0x0431,
		0x0000, 0x0000, 0x0439,
		0x0000, 0x1008, 0x0470,
		0x1300, 0x0000, 0x0471,
		0x0000, 0x002a, 0x0478,
		0x0200, 0x0000, 0x0479,
		0x0010, 0x800d, 0x047a,
		0x0005, 0x0000, 0x047b,
		0x0000, 0x022a, 0x0480,
		0x0400, 0x0000, 0x0481,
		0x0010, 0x800b, 0x0482,
		0x0005, 0x0000, 0x0483,
		0x0000, 0x22ef, 0x0488,
		0xe333, 0x0002, 0x0489,
		0x0010, 0x0051, 0x048a,
		0x0004, 0x0000, 0x048b,
		0x0000, 0x0008, 0x0490,
		0x1300, 0x0000, 0x0491,
		0x0000, 0x0208, 0x0498,
		0x1c00, 0x0000, 0x0499,
		0x0000, 0x042a, 0x04a0,
		0x0200, 0x0000, 0x04a1,
		0x0010, 0x800d, 0x04a2,
		0x0005, 0x0000, 0x04a3,
		0x0000, 0x002a, 0x04a8,
		0x0300, 0x0000, 0x04a9,
		0x0010, 0x800a, 0x04aa,
		0x0005, 0x0000, 0x04ab,
		0x0000, 0x11ef, 0x04b0,
		0xc943, 0x0004, 0x04b1,
		0x0010, 0x004f, 0x04b2,
		0x0004, 0x0000, 0x04b3,
		0x0000, 0x500a, 0x04b8,
		0x1300, 0x0000, 0x04b9,
		0x0000, 0x0400, 0x04f1,
		0x2000, 0x0600, 0x04f8,
		0x0000, 0x2084, 0x04f9,
		0x0006, 0x0000, 0x04fa,
		0x0000, 0x0400, 0x0500,
		0x0000, 0x1800, 0x0501,
		0x0006, 0x0000, 0x0502,
		0x0014, 0x1100, 0x0509,
		0x0000, 0x0008, 0x0510,
		0x8000, 0xd309, 0x0511,
		0x0000, 0x0000, 0x0512,
		0x5008, 0x0040, 0x0518,
		0x8008, 0xd081, 0x0519,
		0x0000, 0x0000, 0x051a,
		0x8000, 0x0000, 0x0520,
		0xb000, 0xd101, 0x0521,
		0x0000, 0x0000, 0x0522,
		0x0001, 0x0400, 0x0528,
		0x4000, 0x0205, 0x0529,
		0x0006, 0x0000, 0x052a,
		0x1000, 0x0000, 0x0530,
		0x4000, 0x0280, 0x0531,
		0x0001, 0x0000, 0x0532,
		0x0000, 0x00c4, 0x0538,
		0x2000, 0x0080, 0x0539,
		0x0000, 0x0000, 0x0540,
		0x0000, 0x4000, 0x0541,
		0x0000, 0x0000, 0x0542,
		0x0000, 0x002a, 0x0578,
		0x0200, 0x0000, 0x0579,
		0x0010, 0x8008, 0x057a,
		0x0005, 0x0000, 0x057b,
		0x0000, 0x500a, 0x0580,
		0x0c00, 0x0000, 0x0581,
		0x0000, 0x2008, 0x0588,
		0x0a00, 0x0000, 0x0589,
		0x0000, 0x002a, 0x0590,
		0x0400, 0x0000, 0x0591,
		0x0010, 0x8007, 0x0592,
		0x0005, 0x0000, 0x0593,
		0x0000, 0x1008, 0x0598,
		0x1a00, 0x0000, 0x0599,
		0x0000, 0x002a, 0x05a0,
		0x0100, 0x0000, 0x05a1,
		0x0010, 0x8009, 0x05a2,
		0x0005, 0x0000, 0x05a3,
		0x0000, 0x012a, 0x05a8,
		0x0300, 0x0000, 0x05a9,
		0x0010, 0x800b, 0x05aa,
		0x0005, 0x0000, 0x05ab,
		0x0000, 0x0208, 0x05b0,
		0x0c00, 0x0000, 0x05b1,
		0x0000, 0x012a, 0x05b8,
		0x0300, 0x0000, 0x05b9,
		0x0010, 0x800a, 0x05ba,
		0x0005, 0x0000, 0x05bb,
		0x0000, 0x0108, 0x05c0,
		0x1900, 0x0000, 0x05c1,
		0x0000, 0x012a, 0x05c8,
		0x0300, 0x0000, 0x05c9,
		0x0010, 0x800a, 0x05ca,
		0x0005, 0x0000, 0x05cb,
		0x0004, 0x0410, 0x0601,
		0x000c, 0x4280, 0x0609,
		0x0000, 0x0000, 0x060a,
		0x0003, 0x0000, 0x0610,
		0x0000, 0x0200, 0x0611,
		0x0006, 0x0000, 0x0612,
		0x0000, 0x2200, 0x0619,
		0x8003, 0x0081, 0x0620,
		0x0008, 0x0200, 0x0621,
		0x0000, 0x0040, 0x0628,
		0x0000, 0xd080, 0x0629,
		0x0000, 0x0000, 0x062a,
		0x1000, 0x0000, 0x0630,
		0x0000, 0xd000, 0x0631,
		0x0000, 0x0000, 0x0632,
		0x0000, 0x1360, 0x0639,
		0x0008, 0x0000, 0x063a,
		0x1001, 0x0040, 0x0640,
		0x8008, 0x1480, 0x0641,
		0x0000, 0x0041, 0x0648,
		0x3000, 0x8000, 0x0649,
		0x0000, 0x0000, 0x064a,
		0x0000, 0x0000, 0x0650,
		0x4000, 0xc000, 0x0651,
		0x0002, 0x0000, 0x0652,
		0x0000, 0x002a, 0x0680,
		0x0200, 0x0000, 0x0681,
		0x0010, 0x800a, 0x0682,
		0x0005, 0x0000, 0x0683,
		0x0000, 0x0108, 0x0688,
		0x1a00, 0x0000, 0x0689,
		0x0000, 0x500a, 0x06a0,
		0x1a00, 0x0000, 0x06a1,
		0x0000, 0x032a, 0x06a8,
		0x0100, 0x0000, 0x06a9,
		0x0010, 0x800b, 0x06aa,
		0x0005, 0x0000, 0x06ab,
		0x0000, 0x1008, 0x06b0,
		0x1100, 0x0000, 0x06b1,
		0x0000, 0x0008, 0x06c0,
		0x1a00, 0x0000, 0x06c1,
		0x0000, 0x2008, 0x06c8,
		0x2100, 0x0000, 0x06c9,
		0x0000, 0x002a, 0x06d0,
		0x0100, 0x0000, 0x06d1,
		0x0010, 0x800d, 0x06d2,
		0x0005, 0x0000, 0x06d3,
		0x0000, 0x0100, 0x0701,
		0x0000, 0x0200, 0x0709,
		0x8000, 0x0001, 0x0710,
		0x0000, 0x0210, 0x0711,
		0x0000, 0x2040, 0x0718,
		0x0000, 0xc080, 0x0719,
		0x0000, 0x0000, 0x071a,
		0x0060, 0x0010, 0x0721,
		0x0006, 0x0000, 0x0722,
		0x0000, 0x0001, 0x0728,
		0x8000, 0x4061, 0x0729,
		0x0000, 0x0000, 0x072a,
		0x9000, 0x0091, 0x0731,
		0x8000, 0x1881, 0x0739,
		0x0000, 0x0080, 0x0740,
		0x8004, 0x1801, 0x0741,
		0x8000, 0x0001, 0x0748,
		0x0000, 0x1302, 0x0749,
		0x0000, 0x0040, 0x0750,
		0x0000, 0x108c, 0x0751,
		0x0018, 0x0400, 0x0758,
		0x8000, 0x1910, 0x0759,
		0x0000, 0xa800, 0x0760,
		0x0000, 0xc080, 0x0761,
		0x0000, 0x0000, 0x0762,
		0x0000, 0x002a, 0x0780,
		0x0400, 0x0000, 0x0781,
		0x0010, 0x8009, 0x0782,
		0x0005, 0x0000, 0x0783,
		0x0000, 0x10ef, 0x07a0,
		0x5142, 0x0008, 0x07a1,
		0x0010, 0x004e, 0x07a2,
		0x0004, 0x0000, 0x07a3,
		0x0000, 0x032a, 0x07a8,
		0x0400, 0x0000, 0x07a9,
		0x0010, 0x800b, 0x07aa,
		0x0005, 0x0000, 0x07ab,
		0x0000, 0x0008, 0x07b8,
		0x1c00, 0x0000, 0x07b9,
		0x0000, 0x002a, 0x07c0,
		0x0200, 0x0000, 0x07c1,
		0x0010, 0x800b, 0x07c2,
		0x0005, 0x0000, 0x07c3,
		0x0000, 0x5008, 0x07c8,
		0x1900, 0x0000, 0x07c9,
		0x0000, 0x002a, 0x07d0,
		0x0400, 0x0000, 0x07d1,
		0x0010, 0x8009, 0x07d2,
		0x0005, 0x0000, 0x07d3,
		0x0000, 0x002a, 0x07d8,
		0x0100, 0x0000, 0x07d9,
		0x0010, 0x800c, 0x07da,
		0x0005, 0x0000, 0x07db,
		0x0000, 0x0508, 0x07e0,
		0x0c00, 0x0000, 0x07e1,
		0x0000, 0x30ef, 0x07e8,
		0x4b34, 0x0002, 0x07e9,
		0x0010, 0x0051, 0x07ea,
		0x0004, 0x0000, 0x07eb,
		0x0000, 0x0000, 0x0810,
		0x0010, 0x0090, 0x0821,
		0x0040, 0xc060, 0x0829,
		0x0000, 0x0000, 0x082a,
		0x0600, 0x4000, 0x0830,
		0x4000, 0x2000, 0x0831,
		0x0000, 0x0400, 0x0838,
		0x0060, 0xd010, 0x0839,
		0x0000, 0x0000, 0x083a,
		0x8000, 0x0000, 0x0840,
		0x8010, 0x1041, 0x0841,
		0x0004, 0x0000, 0x0848,
		0xb000, 0x1081, 0x0849,
		0x0000, 0x0001, 0x0850,
		0xb004, 0x1001, 0x0851,
		0x3010, 0x1240, 0x0859,
		0x0000, 0x0400, 0x0860,
		0x4010, 0x0280, 0x0861,
		0x1010, 0x0210, 0x0869,
		0x2004, 0x0000, 0x0870,
		0x4000, 0xc080, 0x0871,
		0x0000, 0x0000, 0x0872,
		0x0000, 0x0000, 0x0878,
		0x0000, 0x0308, 0x0898,
		0x2400, 0x0000, 0x0899,
		0x0000, 0x500a, 0x08a0,
		0x1a00, 0x0000, 0x08a1,
		0x0000, 0x0108, 0x08a8,
		0x1300, 0x0000, 0x08a9,
		0x0000, 0x032a, 0x08b0,
		0x0300, 0x0000, 0x08b1,
		0x0010, 0x800a, 0x08b2,
		0x0005, 0x0000, 0x08b3,
		0x0000, 0x22ef, 0x08b8,
		0x5342, 0x0002, 0x08b9,
		0x0010, 0x0050, 0x08ba,
		0x0004, 0x0000, 0x08bb,
		0x0000, 0x1008, 0x08c0,
		0x0a00, 0x0000, 0x08c1,
		0x0000, 0x0008, 0x08c8,
		0x2400, 0x0000, 0x08c9,
		0x0000, 0x002a, 0x08d0,
		0x0200, 0x0000, 0x08d1,
		0x0010, 0x8007, 0x08d2,
		0x0005, 0x0000, 0x08d3,
		0x0000, 0x1008, 0x08d8,
		0x2200, 0x0000, 0x08d9,
		0x0000, 0x002a, 0x08e0,
		0x0200, 0x0000, 0x08e1,
		0x0010, 0x8007, 0x08e2,
		0x0005, 0x0000, 0x08e3,
		0x0000, 0x0208, 0x08e8,
		0x0a00, 0x0000, 0x08e9,
		0x0000, 0x0108, 0x08f0,
		0x1c00, 0x0000, 0x08f1,
		0x0000, 0xa00a, 0x0900,
		0x2100, 0x0000, 0x0901,
		0x0004, 0x0000, 0x0919,
		0x0008, 0x0000, 0x0921,
		0x0004, 0x0000, 0x0928,
		0x0100, 0x4c00, 0x0930,
		0x0003, 0x0000, 0x0931,
		0x0000, 0x0c20, 0x0938,
		0x0000, 0xcc00, 0x0940,
		0x0001, 0x0000, 0x0941,
		0x0000, 0x3c20, 0x0948,
		0x0000, 0x3c00, 0x0950,
		0x0004, 0x0c00, 0x0958,
		0x0000, 0x0000, 0x0959,
		0x0000, 0x0400, 0x0960,
		0x0000, 0x0000, 0x0968,
		0x0004, 0x0000, 0x0969,
		0x0000, 0x0040, 0x0970,
		0x0008, 0x0000, 0x0971,
		0x0000, 0x8c00, 0x0978,
		0x0000, 0x0c20, 0x0980,
		0x0000, 0x0000, 0x0981,
		0x0000, 0x0000, 0x0988,
		0x9000, 0x4000, 0x0998,
		0xfe00, 0x003f, 0x0999,
		0x0000, 0x0000, 0x099a,
		0x0000, 0x0188, 0x099b,
		0xe000, 0x4000, 0x09a8,
		0xfe00, 0x003f, 0x09a9,
		0x0000, 0x0000, 0x09aa,
		0x0000, 0x2688, 0x09ab,
		0x0080, 0x0000, 0x09ac,
		0xa000, 0x0000, 0x09b0,
		0x0160, 0x003a, 0x09b1,
		0x0000, 0x0000, 0x09b2,
		0x0000, 0x0008, 0x09b3,
		0xd000, 0x4000, 0x09b8,
		0xfe00, 0x003f, 0x09b9,
		0x0000, 0x0000, 0x09ba,
		0x0000, 0x2888, 0x09bb,
		0x0080, 0x0000, 0x09bc,
		0xb000, 0x0000, 0x09c0,
		0x0260, 0x003a, 0x09c1,
		0x0000, 0x0000, 0x09c2,
		0x0000, 0x0008, 0x09c3,
		0xc000, 0x4000, 0x09c8,
		0xfe00, 0x003f, 0x09c9,
		0x0000, 0x0000, 0x09ca,
		0x0000, 0x2888, 0x09cb,
		0x0080, 0x0000, 0x09cc,
		0x8000, 0x4000, 0x09d0,
		0xfe00, 0x003f, 0x09d1,
		0x0000, 0x0000, 0x09d2,
		0x0000, 0x0308, 0x09d3,
		0xb000, 0x0000, 0x09e0,
		0x0160, 0x003a, 0x09e1,
		0x0000, 0x0000, 0x09e2,
		0x0000, 0x0008, 0x09e3,
		0xc000, 0x0000, 0x09e8,
		0x0260, 0x003a, 0x09e9,
		0x0000, 0x0000, 0x09ea,
		0x0000, 0x0008, 0x09eb,
		0xe000, 0x4000, 0x09f0,
		0xfe00, 0x003f, 0x09f1,
		0x0000, 0x0000, 0x09f2,
		0x0000, 0x2908, 0x09f3,
		0x0080, 0x0000, 0x09f4,
		0xa000, 0x0000, 0x09f8,
		0x0160, 0x003a, 0x09f9,
		0x0000, 0x0000, 0x09fa,
		0x0000, 0x0008, 0x09fb,
		0xd000, 0x4000, 0x0a00,
		0xfe00, 0x003f, 0x0a01,
		0x0000, 0x0000, 0x0a02,
		0x0000, 0x2808, 0x0a03,
		0x0080, 0x0000, 0x0a04,
		0x9000, 0x0000, 0x0a08,
		0x0160, 0x003a, 0x0a09,
		0x0000, 0x0000, 0x0a0a,
		0x0000, 0x0008, 0x0a0b,
		0x8000, 0x4000, 0x0a10,
		0xfe00, 0x003f, 0x0a11,
		0x0000, 0x0000, 0x0a12,
		0x0000, 0x0108, 0x0a13,
	]


""" kernel: GEMMOS, ping-phase"""
cfgbit_GEMMOS_ping = [
		0x8000, 0x4000, 0x0010,
		0xa000, 0x4000, 0x0018,
		0xb000, 0x0000, 0x0020,
		0x9000, 0x4000, 0x0028,
		0xc000, 0x0000, 0x0038,
		0xd000, 0x4000, 0x0040,
		0xf000, 0x4000, 0x0048,
		0x8000, 0x4000, 0x0050,
		0xe000, 0x4000, 0x0058,
		0xd000, 0x0000, 0x0060,
		0xa000, 0x0000, 0x0068,
		0xb000, 0x0000, 0x0070,
		0xc000, 0x0000, 0x0078,
		0x9000, 0x4000, 0x0080,
		0x9000, 0x4000, 0x0998,
		0xe000, 0x4000, 0x09a8,
		0xa000, 0x0000, 0x09b0,
		0xd000, 0x4000, 0x09b8,
		0xb000, 0x0000, 0x09c0,
		0xc000, 0x4000, 0x09c8,
		0x8000, 0x4000, 0x09d0,
		0xb000, 0x0000, 0x09e0,
		0xc000, 0x0000, 0x09e8,
		0xe000, 0x4000, 0x09f0,
		0xa000, 0x0000, 0x09f8,
		0xd000, 0x4000, 0x0a00,
		0x9000, 0x0000, 0x0a08,
		0x8000, 0x4000, 0x0a10,
	]

""" kernel: GEMMOS, pong-phase"""

cfgbit_GEMMOS_pong = [
		0x8008, 0x4000, 0x0010,
		0xa008, 0x4000, 0x0018,
		0xbc00, 0x0000, 0x0020,
		0x9008, 0x4000, 0x0028,
		0xcc00, 0x0000, 0x0038,
		0xd008, 0x4000, 0x0040,
		0xf008, 0x4000, 0x0048,
		0x8008, 0x4000, 0x0050,
		0xe008, 0x4000, 0x0058,
		0xdc00, 0x0000, 0x0060,
		0xac00, 0x0000, 0x0068,
		0xbc00, 0x0000, 0x0070,
		0xcc00, 0x0000, 0x0078,
		0x9008, 0x4000, 0x0080,
		0x9008, 0x4000, 0x0998,
		0xe008, 0x4000, 0x09a8,
		0xac00, 0x0000, 0x09b0,
		0xd008, 0x4000, 0x09b8,
		0xbc00, 0x0000, 0x09c0,
		0xc008, 0x4000, 0x09c8,
		0x8008, 0x4000, 0x09d0,
		0xbc00, 0x0000, 0x09e0,
		0xcc00, 0x0000, 0x09e8,
		0xe008, 0x4000, 0x09f0,
		0xac00, 0x0000, 0x09f8,
		0xd008, 0x4000, 0x0a00,
		0x9c00, 0x0000, 0x0a08,
		0x8008, 0x4000, 0x0a10,
	]


async def matmul_0(runtime: DeviceRuntime, arg_0: ndarray, arg_1: ndarray, arg_2: ndarray):
    # runtime.log.info("[ADORA] Starting CGRA call (matmul_0)")
    iptrs, idata = [],[]
    optrs, odata, olen = [],[],[]
    configs, data_ptr = [],[]
    #######################################
    ### Emit GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 1, 1536, 8, 4>} : (memref<8x3072xbf16>, memref<3072x768xbf16>, memref<8x768xbf16>) -> memref<8x768xbf16>
    #######################################
    pingpong = False
    ptrs_ping, ptrs_pong = [], []
    ### Pingpong DataBlockLoadOp: %18 = ADORA.BlockLoad %arg2 [%16, %17] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "26", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x30000, 8))
    ptrs_pong.append(DeviceData(0x30000+8, 8))
    ### Pingpong DataBlockLoadOp: %40 = ADORA.BlockLoad %arg1 [%arg5, %39] : memref<3072x768xbf16> -> memref<1536x1xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x38000, 3072))
    ptrs_pong.append(DeviceData(0x38000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %3 = ADORA.BlockLoad %arg2 [%2, %arg4] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x20000, 8))
    ptrs_pong.append(DeviceData(0x20000+8, 8))
    ### Pingpong DataBlockLoadOp: %38 = ADORA.BlockLoad %arg1 [%arg5, %37] : memref<3072x768xbf16> -> memref<1536x1xbf16>  {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x26000, 3072))
    ptrs_pong.append(DeviceData(0x26000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %13 = ADORA.BlockLoad %arg2 [%11, %12] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "22", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x4000, 8))
    ptrs_pong.append(DeviceData(0x4000+8, 8))
    ### Pingpong DataBlockLoadOp: %21 = ADORA.BlockLoad %arg0 [%20, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x32000, 3072))
    ptrs_pong.append(DeviceData(0x32000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %31 = ADORA.BlockLoad %arg0 [%30, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x36000, 3072))
    ptrs_pong.append(DeviceData(0x36000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %1 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x10000, 8))
    ptrs_pong.append(DeviceData(0x10000+8, 8))
    ### Pingpong DataBlockLoadOp: %23 = ADORA.BlockLoad %arg0 [%22, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x6000, 3072))
    ptrs_pong.append(DeviceData(0x6000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %33 = ADORA.BlockLoad %arg0 [%32, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x18000, 3072))
    ptrs_pong.append(DeviceData(0x18000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %36 = ADORA.BlockLoad %arg1 [%arg5, %35] : memref<3072x768xbf16> -> memref<1536x1xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x1a000, 3072))
    ptrs_pong.append(DeviceData(0x1a000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %34 = ADORA.BlockLoad %arg1 [%arg5, %arg4] : memref<3072x768xbf16> -> memref<1536x1xbf16>  {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x8000, 3072))
    ptrs_pong.append(DeviceData(0x8000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %8 = ADORA.BlockLoad %arg2 [%6, %7] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "18", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x12000, 8))
    ptrs_pong.append(DeviceData(0x12000+8, 8))
    ### Pingpong DataBlockLoadOp: %27 = ADORA.BlockLoad %arg0 [%26, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x14000, 3072))
    ptrs_pong.append(DeviceData(0x14000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %15 = ADORA.BlockLoad %arg2 [%arg3, %14] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "24", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x22000, 8))
    ptrs_pong.append(DeviceData(0x22000+8, 8))
    ### Pingpong DataBlockLoadOp: %25 = ADORA.BlockLoad %arg0 [%24, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x34000, 3072))
    ptrs_pong.append(DeviceData(0x34000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %10 = ADORA.BlockLoad %arg2 [%arg3, %9] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "20", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x2000, 8))
    ptrs_pong.append(DeviceData(0x2000+8, 8))
    ### Pingpong DataBlockLoadOp: %29 = ADORA.BlockLoad %arg0 [%28, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x16000, 3072))
    ptrs_pong.append(DeviceData(0x16000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %19 = ADORA.BlockLoad %arg0 [%arg3, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x24000, 3072))
    ptrs_pong.append(DeviceData(0x24000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %5 = ADORA.BlockLoad %arg2 [%arg3, %4] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "16", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x0, 8))
    ptrs_pong.append(DeviceData(0x0+8, 8))
    ### Pingpong LocalMemAllocOp: %45 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "21", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x2a000, 8))
    ptrs_pong.append(DeviceData(0x2a000+8, 8))
    ### Pingpong LocalMemAllocOp: %44 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "19", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x3a000, 8))
    ptrs_pong.append(DeviceData(0x3a000+8, 8))
    ### Pingpong LocalMemAllocOp: %47 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "25", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x2c000, 8))
    ptrs_pong.append(DeviceData(0x2c000+8, 8))
    ### Pingpong LocalMemAllocOp: %48 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "27", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x3c000, 8))
    ptrs_pong.append(DeviceData(0x3c000+8, 8))
    ### Pingpong LocalMemAllocOp: %41 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x1c000, 8))
    ptrs_pong.append(DeviceData(0x1c000+8, 8))
    ### Pingpong LocalMemAllocOp: %42 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x28000, 8))
    ptrs_pong.append(DeviceData(0x28000+8, 8))
    ### Pingpong LocalMemAllocOp: %46 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "23", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0xa000, 8))
    ptrs_pong.append(DeviceData(0xa000+8, 8))
    ### Pingpong LocalMemAllocOp: %43 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "17", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x1e000, 8))
    ptrs_pong.append(DeviceData(0x1e000+8, 8))
    pingpong = False
    stream = runtime.create_stream()
    config_GEMMOS = DeviceConfig(config_values=cfgbit_GEMMOS, iob_en=[0xde,0xff,0xfd,0xfe], data_ptr=data_ptr)
    config_GEMMOS_ping = DeviceConfig(config_values=cfgbit_GEMMOS_ping, iob_en=[0xde,0xff,0xfd,0xfe], data_ptr=ptrs_ping)
    config_GEMMOS_pong = DeviceConfig(config_values=cfgbit_GEMMOS_pong, iob_en=[0xde,0xff,0xfd,0xfe], data_ptr=ptrs_pong)
    await aux_stream_pingpong_init(stream, [config_GEMMOS, config_GEMMOS_ping, config_GEMMOS_pong])

    for int_3 in range(0, 8, 8):
        for int_4 in range(0, 768, 4):
            
            ## %1 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_3:int_3+4,int_4:int_4+1])
            iptrs.append(DeviceData(0x10000+8 if pingpong else 0x10000, 8))

            int_5 = int_3 + 4
            
            ## %3 = ADORA.BlockLoad %arg2 [%2, %arg4] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_5:int_5+4,int_4:int_4+1])
            iptrs.append(DeviceData(0x20000+8 if pingpong else 0x20000, 8))

            int_6 = int_4 + 1
            
            ## %5 = ADORA.BlockLoad %arg2 [%arg3, %4] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "16", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_3:int_3+4,int_6:int_6+1])
            iptrs.append(DeviceData(0x0+8 if pingpong else 0x0, 8))

            int_7 = int_3 + 4
            int_8 = int_4 + 1
            
            ## %8 = ADORA.BlockLoad %arg2 [%6, %7] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "18", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_7:int_7+4,int_8:int_8+1])
            iptrs.append(DeviceData(0x12000+8 if pingpong else 0x12000, 8))

            int_9 = int_4 + 2
            
            ## %10 = ADORA.BlockLoad %arg2 [%arg3, %9] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "20", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_3:int_3+4,int_9:int_9+1])
            iptrs.append(DeviceData(0x2000+8 if pingpong else 0x2000, 8))

            int_10 = int_3 + 4
            int_11 = int_4 + 2
            
            ## %13 = ADORA.BlockLoad %arg2 [%11, %12] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "22", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_10:int_10+4,int_11:int_11+1])
            iptrs.append(DeviceData(0x4000+8 if pingpong else 0x4000, 8))

            int_12 = int_4 + 3
            
            ## %15 = ADORA.BlockLoad %arg2 [%arg3, %14] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "24", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_3:int_3+4,int_12:int_12+1])
            iptrs.append(DeviceData(0x22000+8 if pingpong else 0x22000, 8))

            int_13 = int_3 + 4
            int_14 = int_4 + 3
            
            ## %18 = ADORA.BlockLoad %arg2 [%16, %17] : memref<8x768xbf16> -> memref<4x1xbf16>  {ADORAGemm, Id = "26", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_13:int_13+4,int_14:int_14+1])
            iptrs.append(DeviceData(0x30000+8 if pingpong else 0x30000, 8))

            for int_15 in range(0, 3072, 1536):
                
                ## %19 = ADORA.BlockLoad %arg0 [%arg3, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_3:int_3+1,int_15:int_15+1536])
                iptrs.append(DeviceData(0x24000+3072 if pingpong else 0x24000, 3072))

                int_16 = int_3 + 1
                
                ## %21 = ADORA.BlockLoad %arg0 [%20, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_16:int_16+1,int_15:int_15+1536])
                iptrs.append(DeviceData(0x32000+3072 if pingpong else 0x32000, 3072))

                int_17 = int_3 + 2
                
                ## %23 = ADORA.BlockLoad %arg0 [%22, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_17:int_17+1,int_15:int_15+1536])
                iptrs.append(DeviceData(0x6000+3072 if pingpong else 0x6000, 3072))

                int_18 = int_3 + 3
                
                ## %25 = ADORA.BlockLoad %arg0 [%24, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_18:int_18+1,int_15:int_15+1536])
                iptrs.append(DeviceData(0x34000+3072 if pingpong else 0x34000, 3072))

                int_19 = int_3 + 4
                
                ## %27 = ADORA.BlockLoad %arg0 [%26, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_19:int_19+1,int_15:int_15+1536])
                iptrs.append(DeviceData(0x14000+3072 if pingpong else 0x14000, 3072))

                int_20 = int_3 + 5
                
                ## %29 = ADORA.BlockLoad %arg0 [%28, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_20:int_20+1,int_15:int_15+1536])
                iptrs.append(DeviceData(0x16000+3072 if pingpong else 0x16000, 3072))

                int_21 = int_3 + 6
                
                ## %31 = ADORA.BlockLoad %arg0 [%30, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_21:int_21+1,int_15:int_15+1536])
                iptrs.append(DeviceData(0x36000+3072 if pingpong else 0x36000, 3072))

                int_22 = int_3 + 7
                
                ## %33 = ADORA.BlockLoad %arg0 [%32, %arg5] : memref<8x3072xbf16> -> memref<1x1536xbf16>  {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_22:int_22+1,int_15:int_15+1536])
                iptrs.append(DeviceData(0x18000+3072 if pingpong else 0x18000, 3072))

                
                ## %34 = ADORA.BlockLoad %arg1 [%arg5, %arg4] : memref<3072x768xbf16> -> memref<1536x1xbf16>  {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_15:int_15+1536,int_4:int_4+1])
                iptrs.append(DeviceData(0x8000+3072 if pingpong else 0x8000, 3072))

                int_23 = int_4 + 1
                
                ## %36 = ADORA.BlockLoad %arg1 [%arg5, %35] : memref<3072x768xbf16> -> memref<1536x1xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_15:int_15+1536,int_23:int_23+1])
                iptrs.append(DeviceData(0x1a000+3072 if pingpong else 0x1a000, 3072))

                int_24 = int_4 + 2
                
                ## %38 = ADORA.BlockLoad %arg1 [%arg5, %37] : memref<3072x768xbf16> -> memref<1536x1xbf16>  {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_15:int_15+1536,int_24:int_24+1])
                iptrs.append(DeviceData(0x26000+3072 if pingpong else 0x26000, 3072))

                int_25 = int_4 + 3
                
                ## %40 = ADORA.BlockLoad %arg1 [%arg5, %39] : memref<3072x768xbf16> -> memref<1536x1xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_15:int_15+1536,int_25:int_25+1])
                iptrs.append(DeviceData(0x38000+3072 if pingpong else 0x38000, 3072))

                
                ## %41 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x1c000+8 if pingpong else 0x1c000, 8))
                
                ## %42 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x28000+8 if pingpong else 0x28000, 8))
                
                ## %43 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "17", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x1e000+8 if pingpong else 0x1e000, 8))
                
                ## %44 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "19", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x3a000+8 if pingpong else 0x3a000, 8))
                
                ## %45 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "21", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x2a000+8 if pingpong else 0x2a000, 8))
                
                ## %46 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "23", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0xa000+8 if pingpong else 0xa000, 8))
                
                ## %47 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "25", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x2c000+8 if pingpong else 0x2c000, 8))
                
                ## %48 = ADORA.LocalMemAlloc memref<4x1xbf16>  {ADORAGemm, Id = "27", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x3c000+8 if pingpong else 0x3c000, 8))
                
                ### GEMMOS
                data_ptr.append(iptrs)
                config_GEMMOS= DeviceConfig(
                	config_values=cfgbit_GEMMOS,
                	iob_en=[0xde,0xff,0xfd,0xfe],
                	data_ptr=data_ptr
                )
                configs.append(config_GEMMOS)
                

                
                ## ADORA.BlockStore %41, %arg2 [%arg3, %arg4] : memref<4x1xbf16> -> memref<8x768xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4,int_4:int_4+1])
                optrs.append(DeviceData(0x1c000+8 if pingpong else 0x1c000, 8))
                olen.append(8)

                int_26 = int_3 + 4
                
                ## ADORA.BlockStore %42, %arg2 [%49, %arg4] : memref<4x1xbf16> -> memref<8x768xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_26:int_26+4,int_4:int_4+1])
                optrs.append(DeviceData(0x28000+8 if pingpong else 0x28000, 8))
                olen.append(8)

                int_27 = int_4 + 1
                
                ## ADORA.BlockStore %43, %arg2 [%arg3, %50] : memref<4x1xbf16> -> memref<8x768xbf16>  {ADORAGemm, Id = "17", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4,int_27:int_27+1])
                optrs.append(DeviceData(0x1e000+8 if pingpong else 0x1e000, 8))
                olen.append(8)

                int_28 = int_3 + 4
                int_29 = int_4 + 1
                
                ## ADORA.BlockStore %44, %arg2 [%51, %52] : memref<4x1xbf16> -> memref<8x768xbf16>  {ADORAGemm, Id = "19", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_28:int_28+4,int_29:int_29+1])
                optrs.append(DeviceData(0x3a000+8 if pingpong else 0x3a000, 8))
                olen.append(8)

                int_30 = int_4 + 2
                
                ## ADORA.BlockStore %45, %arg2 [%arg3, %53] : memref<4x1xbf16> -> memref<8x768xbf16>  {ADORAGemm, Id = "21", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4,int_30:int_30+1])
                optrs.append(DeviceData(0x2a000+8 if pingpong else 0x2a000, 8))
                olen.append(8)

                int_31 = int_3 + 4
                int_32 = int_4 + 2
                
                ## ADORA.BlockStore %46, %arg2 [%54, %55] : memref<4x1xbf16> -> memref<8x768xbf16>  {ADORAGemm, Id = "23", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_31:int_31+4,int_32:int_32+1])
                optrs.append(DeviceData(0xa000+8 if pingpong else 0xa000, 8))
                olen.append(8)

                int_33 = int_4 + 3
                
                ## ADORA.BlockStore %47, %arg2 [%arg3, %56] : memref<4x1xbf16> -> memref<8x768xbf16>  {ADORAGemm, Id = "25", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4,int_33:int_33+1])
                optrs.append(DeviceData(0x2c000+8 if pingpong else 0x2c000, 8))
                olen.append(8)

                int_34 = int_3 + 4
                int_35 = int_4 + 3
                
                ## ADORA.BlockStore %48, %arg2 [%57, %58] : memref<4x1xbf16> -> memref<8x768xbf16>  {ADORAGemm, Id = "27", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_34:int_34+4,int_35:int_35+1])
                optrs.append(DeviceData(0x3c000+8 if pingpong else 0x3c000, 8))
                olen.append(8)

                await aux_stream_pingpong(stream=stream,
                	config_id = 1 if pingpong==False else 2,
                	iptrs=iptrs, idata=idata,
                	optrs=optrs, odata=odata, olen =olen,
                	pingpong=pingpong
                )

                iptrs.clear(), idata.clear()
                optrs.clear(), odata.clear(), olen.clear()

                pingpong = not pingpong



    #######################################
    ### End of GemmOp:%0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 1, 1536, 8, 4>} : (memref<8x3072xbf16>, memref<3072x768xbf16>, memref<8x768xbf16>) -> memref<8x768xbf16>
    #######################################

    await stream.synchronize()
