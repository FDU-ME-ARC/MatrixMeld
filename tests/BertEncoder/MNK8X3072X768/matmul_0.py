
"""
Copyright (c) 2025 ADORA
All rights reserved.
Automatically generated file for pytest/cocotb based CGRA call function from ADORA.
Generated on: 2025-09-14 20:25:35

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
""" kernel: GEMMOS,  cfgNum: 601"""
cfgbit_GEMMOS = [
		0xf000, 0x4000, 0x0008,
		0xfe00, 0x005f, 0x0009,
		0x0000, 0x0000, 0x000a,
		0x0000, 0x2988, 0x000b,
		0x0080, 0x0000, 0x000c,
		0xa000, 0x0000, 0x0010,
		0x0130, 0x005d, 0x0011,
		0x0000, 0x0000, 0x0012,
		0x0000, 0x0008, 0x0013,
		0xd000, 0x4000, 0x0018,
		0xfe00, 0x005f, 0x0019,
		0x0000, 0x0000, 0x001a,
		0x0000, 0x0308, 0x001b,
		0xc000, 0x4000, 0x0020,
		0xfe00, 0x005f, 0x0021,
		0x0000, 0x0000, 0x0022,
		0x0000, 0x0408, 0x0023,
		0x8000, 0x0000, 0x0028,
		0x0130, 0x005d, 0x0029,
		0x0000, 0x0000, 0x002a,
		0x0000, 0x0008, 0x002b,
		0x9000, 0x0000, 0x0030,
		0x0130, 0x005d, 0x0031,
		0x0000, 0x0000, 0x0032,
		0x0000, 0x0008, 0x0033,
		0xe000, 0x4000, 0x0038,
		0xfe00, 0x005f, 0x0039,
		0x0000, 0x0000, 0x003a,
		0x0000, 0x2a08, 0x003b,
		0x0000, 0x0000, 0x003c,
		0x3000, 0x0001, 0x0040,
		0x0330, 0x005a, 0x0041,
		0x0000, 0x0000, 0x0042,
		0x0000, 0x0008, 0x0043,
		0xb000, 0x0000, 0x0048,
		0x0130, 0x005d, 0x0049,
		0x0000, 0x0000, 0x004a,
		0x0000, 0x0008, 0x004b,
		0xe000, 0x4000, 0x0050,
		0xfe00, 0x005f, 0x0051,
		0x0000, 0x0000, 0x0052,
		0x0000, 0x2888, 0x0053,
		0x0000, 0x0000, 0x0054,
		0xd000, 0x4000, 0x0058,
		0xfe00, 0x005f, 0x0059,
		0x0000, 0x0000, 0x005a,
		0x0000, 0x0408, 0x005b,
		0xa000, 0x0000, 0x0060,
		0x0130, 0x005d, 0x0061,
		0x0000, 0x0000, 0x0062,
		0x0000, 0x0008, 0x0063,
		0x9000, 0x0000, 0x0068,
		0x0130, 0x005d, 0x0069,
		0x0000, 0x0000, 0x006a,
		0x0000, 0x0008, 0x006b,
		0x4000, 0x0001, 0x0078,
		0x0330, 0x005a, 0x0079,
		0x0000, 0x0000, 0x007a,
		0x0000, 0x0008, 0x007b,
		0x8000, 0x0000, 0x0080,
		0x0130, 0x005d, 0x0081,
		0x0000, 0x0000, 0x0082,
		0x0000, 0x0008, 0x0083,
		0x0002, 0x0000, 0x0098,
		0x0000, 0x0810, 0x00a0,
		0x0003, 0x0000, 0x00a1,
		0x2000, 0x8c00, 0x00a8,
		0x0000, 0x0000, 0x00a9,
		0x0000, 0x8000, 0x00b0,
		0x0030, 0x0000, 0x00b1,
		0x1000, 0x1000, 0x00b8,
		0x0030, 0x0000, 0x00b9,
		0x1100, 0x2000, 0x00c0,
		0x0000, 0x0000, 0x00c1,
		0x0000, 0x0000, 0x00c8,
		0x0000, 0x0000, 0x00d0,
		0x001c, 0x0000, 0x00d1,
		0x4040, 0x0840, 0x00d8,
		0x0002, 0x0000, 0x00d9,
		0x0000, 0x8820, 0x00e0,
		0x003a, 0x0000, 0x00e1,
		0x8000, 0x2800, 0x00e8,
		0x0024, 0x0000, 0x00e9,
		0x0000, 0x2800, 0x00f0,
		0x0034, 0x0000, 0x00f1,
		0x0000, 0x2800, 0x00f8,
		0x0030, 0x0000, 0x00f9,
		0x1000, 0xc810, 0x0100,
		0x1000, 0x0000, 0x0108,
		0x0004, 0x0000, 0x0109,
		0x0000, 0x002a, 0x0120,
		0x0200, 0x0000, 0x0121,
		0x0010, 0xc009, 0x0122,
		0x0008, 0x0000, 0x0123,
		0x0000, 0x0308, 0x0128,
		0x2100, 0x0000, 0x0129,
		0x0000, 0x002a, 0x0130,
		0x0100, 0x0000, 0x0131,
		0x0010, 0xc009, 0x0132,
		0x0008, 0x0000, 0x0133,
		0x0000, 0x012a, 0x0138,
		0x0300, 0x0000, 0x0139,
		0x0010, 0xc00a, 0x013a,
		0x0008, 0x0000, 0x013b,
		0x0000, 0x0308, 0x0140,
		0x2100, 0x0000, 0x0141,
		0x0000, 0x0308, 0x0148,
		0x2100, 0x0000, 0x0149,
		0x0000, 0x002a, 0x0150,
		0x0300, 0x0000, 0x0151,
		0x0010, 0xc00a, 0x0152,
		0x0008, 0x0000, 0x0153,
		0x0000, 0x500a, 0x0158,
		0x1300, 0x0000, 0x0159,
		0x0000, 0x3008, 0x0160,
		0x0a00, 0x0000, 0x0161,
		0x0000, 0x002a, 0x0168,
		0x0300, 0x0000, 0x0169,
		0x0010, 0xc009, 0x016a,
		0x0008, 0x0000, 0x016b,
		0x0000, 0x0108, 0x0170,
		0x0a00, 0x0000, 0x0171,
		0x0000, 0x022a, 0x0178,
		0x0400, 0x0000, 0x0179,
		0x0010, 0xc00b, 0x017a,
		0x0008, 0x0000, 0x017b,
		0x0000, 0x042a, 0x0180,
		0x0200, 0x0000, 0x0181,
		0x0010, 0xc00b, 0x0182,
		0x0008, 0x0000, 0x0183,
		0x0000, 0x1008, 0x0188,
		0x0900, 0x0000, 0x0189,
		0x0000, 0x022a, 0x0190,
		0x0100, 0x0000, 0x0191,
		0x0010, 0xc00a, 0x0192,
		0x0008, 0x0000, 0x0193,
		0x0000, 0xc060, 0x01b1,
		0x0000, 0x0000, 0x01b2,
		0x0010, 0x0000, 0x01b8,
		0x1000, 0x8080, 0x01b9,
		0x0006, 0x0000, 0x01ba,
		0x4000, 0x0000, 0x01c0,
		0x8070, 0xc301, 0x01c1,
		0x0008, 0x0000, 0x01c2,
		0x0000, 0x0040, 0x01c8,
		0x2000, 0xd001, 0x01c9,
		0x0000, 0x0000, 0x01ca,
		0x0010, 0x1080, 0x01d0,
		0x0000, 0xd810, 0x01d1,
		0x0000, 0x0000, 0x01d2,
		0x0010, 0x0000, 0x01d8,
		0x8040, 0x1001, 0x01d9,
		0x4000, 0x0000, 0x01e0,
		0xb00c, 0xd001, 0x01e1,
		0x0006, 0x0000, 0x01e2,
		0x0000, 0x0080, 0x01e8,
		0xb004, 0x0a01, 0x01e9,
		0x0000, 0x0600, 0x01f0,
		0x0020, 0x1201, 0x01f1,
		0x0007, 0x0000, 0x01f2,
		0x0000, 0x2040, 0x01f8,
		0x2008, 0x1b00, 0x01f9,
		0x0009, 0x0000, 0x01fa,
		0x0000, 0x0880, 0x0200,
		0x8c40, 0xc200, 0x0201,
		0x0000, 0x0000, 0x0202,
		0x0000, 0x0840, 0x0208,
		0x3000, 0x0000, 0x0209,
		0x3000, 0x000c, 0x0211,
		0x0000, 0x08c0, 0x0218,
		0x8000, 0xc000, 0x0219,
		0x0000, 0x0000, 0x021a,
		0x0000, 0x0108, 0x0240,
		0x1200, 0x0000, 0x0241,
		0x0000, 0x002a, 0x0250,
		0x0100, 0x0000, 0x0251,
		0x0010, 0xc00c, 0x0252,
		0x0008, 0x0000, 0x0253,
		0x0000, 0x11ef, 0x0258,
		0x5133, 0x0008, 0x0259,
		0x0010, 0x004f, 0x025a,
		0x0004, 0x0000, 0x025b,
		0x0000, 0x0308, 0x0260,
		0x1a00, 0x0000, 0x0261,
		0x0000, 0x022a, 0x0268,
		0x0200, 0x0000, 0x0269,
		0x0010, 0xc00a, 0x026a,
		0x0008, 0x0000, 0x026b,
		0x0000, 0x0008, 0x0270,
		0x1100, 0x0000, 0x0271,
		0x0000, 0x0008, 0x0278,
		0x0a00, 0x0000, 0x0279,
		0x0000, 0x20ef, 0x0280,
		0x5143, 0x0004, 0x0281,
		0x0010, 0x0050, 0x0282,
		0x0004, 0x0000, 0x0283,
		0x0000, 0x0008, 0x0288,
		0x0900, 0x0000, 0x0289,
		0x0000, 0x2008, 0x0290,
		0x0900, 0x0000, 0x0291,
		0x0000, 0x0008, 0x02a0,
		0x0900, 0x0000, 0x02a1,
		0x0000, 0xc000, 0x02c1,
		0x0000, 0x0000, 0x02c2,
		0x0000, 0xc080, 0x02c9,
		0x0006, 0x0000, 0x02ca,
		0x0000, 0x0800, 0x02d0,
		0x0000, 0x1b00, 0x02d1,
		0x0008, 0x0000, 0x02d2,
		0x8010, 0xd001, 0x02d9,
		0x0004, 0x0000, 0x02da,
		0x0000, 0x0400, 0x02e0,
		0x2000, 0xc000, 0x02e1,
		0x0000, 0x0000, 0x02e2,
		0x0400, 0x0001, 0x02e8,
		0x0000, 0x8000, 0x02e9,
		0x0000, 0x0000, 0x02ea,
		0x0000, 0x0000, 0x02f0,
		0x800c, 0xc011, 0x02f1,
		0x0006, 0x0000, 0x02f2,
		0x8000, 0x0001, 0x02f9,
		0x0001, 0x0000, 0x02fa,
		0x0000, 0x0800, 0x0300,
		0xb000, 0xc001, 0x0301,
		0x0002, 0x0000, 0x0302,
		0x8000, 0xc301, 0x0309,
		0x0000, 0x0000, 0x030a,
		0x0000, 0x0040, 0x0310,
		0x8000, 0xc301, 0x0311,
		0x0000, 0x0000, 0x0312,
		0x0000, 0x0040, 0x0318,
		0x8000, 0x0000, 0x0319,
		0x0000, 0xc000, 0x0329,
		0x0000, 0x0000, 0x032a,
		0x0000, 0x0208, 0x0358,
		0x0a00, 0x0000, 0x0359,
		0x0000, 0x500a, 0x0368,
		0x0c00, 0x0000, 0x0369,
		0x0000, 0x0408, 0x0370,
		0x1a00, 0x0000, 0x0371,
		0x0000, 0x002a, 0x0378,
		0x0100, 0x0000, 0x0379,
		0x0010, 0xc009, 0x037a,
		0x0008, 0x0000, 0x037b,
		0x0000, 0x1008, 0x0388,
		0x0b00, 0x0000, 0x0389,
		0x0000, 0x022a, 0x0398,
		0x0100, 0x0000, 0x0399,
		0x0010, 0xc00b, 0x039a,
		0x0008, 0x0000, 0x039b,
		0x0000, 0x002a, 0x03a0,
		0x0100, 0x0000, 0x03a1,
		0x0010, 0xc008, 0x03a2,
		0x0008, 0x0000, 0x03a3,
		0x0000, 0xc000, 0x03d1,
		0x0000, 0x0000, 0x03d2,
		0x0000, 0x0800, 0x03d8,
		0x0000, 0x1800, 0x03d9,
		0x0010, 0x1000, 0x03e1,
		0x0006, 0x0000, 0x03e2,
		0x3000, 0xd300, 0x03e9,
		0x0008, 0x0000, 0x03ea,
		0x0000, 0x0400, 0x03f0,
		0x9000, 0xc201, 0x03f1,
		0x0004, 0x0000, 0x03f2,
		0x0001, 0x0000, 0x03f8,
		0x8000, 0x5811, 0x03f9,
		0x0000, 0x0000, 0x03fa,
		0x3008, 0x1010, 0x0401,
		0x0006, 0x0000, 0x0402,
		0x3014, 0xd400, 0x0409,
		0x0000, 0x0000, 0x040a,
		0x2000, 0x0400, 0x0410,
		0x1000, 0xc001, 0x0411,
		0x0002, 0x0000, 0x0412,
		0x0290, 0x0000, 0x0419,
		0x0000, 0xc002, 0x0421,
		0x0000, 0x0000, 0x0422,
		0x0000, 0xc000, 0x0439,
		0x0000, 0x0000, 0x043a,
		0x0000, 0x500a, 0x0460,
		0x0a00, 0x0000, 0x0461,
		0x0000, 0x002a, 0x0468,
		0x0400, 0x0000, 0x0469,
		0x0010, 0xc00b, 0x046a,
		0x0008, 0x0000, 0x046b,
		0x0000, 0x22ef, 0x0478,
		0xcc33, 0x0008, 0x0479,
		0x0010, 0x0051, 0x047a,
		0x0004, 0x0000, 0x047b,
		0x0000, 0x3008, 0x0480,
		0x1a00, 0x0000, 0x0481,
		0x0000, 0x032a, 0x0488,
		0x0200, 0x0000, 0x0489,
		0x0010, 0xc00b, 0x048a,
		0x0008, 0x0000, 0x048b,
		0x0000, 0x12ef, 0x0498,
		0x8a43, 0x0004, 0x0499,
		0x0010, 0x0052, 0x049a,
		0x0004, 0x0000, 0x049b,
		0x0000, 0xd800, 0x04e1,
		0x0000, 0x0000, 0x04e2,
		0x0000, 0x0080, 0x04e8,
		0x0006, 0x0000, 0x04f2,
		0x0000, 0x0000, 0x04f8,
		0x0400, 0xc000, 0x04f9,
		0x0000, 0x0000, 0x04fa,
		0x0000, 0x0004, 0x0500,
		0x0020, 0xc400, 0x0501,
		0x0000, 0x0000, 0x0502,
		0x0601, 0x00c0, 0x0508,
		0x0000, 0x0808, 0x0509,
		0x0000, 0x8310, 0x0511,
		0x0000, 0x0000, 0x0512,
		0x0008, 0x0010, 0x0519,
		0x0004, 0x0000, 0x051a,
		0x0000, 0x0100, 0x0520,
		0x0000, 0xc100, 0x0521,
		0x0000, 0x0000, 0x0522,
		0x0000, 0x0100, 0x0529,
		0x0004, 0x0000, 0x052a,
		0x0000, 0xc008, 0x0531,
		0x0000, 0x0000, 0x0532,
		0x0008, 0x0000, 0x0549,
		0x0000, 0x0508, 0x0570,
		0x2100, 0x0000, 0x0571,
		0x0000, 0x20ef, 0x0578,
		0xdc43, 0x0004, 0x0579,
		0x0010, 0x0050, 0x057a,
		0x0004, 0x0000, 0x057b,
		0x0000, 0x0208, 0x0580,
		0x1400, 0x0000, 0x0581,
		0x0000, 0x002a, 0x0588,
		0x0200, 0x0000, 0x0589,
		0x0010, 0xc00b, 0x058a,
		0x0008, 0x0000, 0x058b,
		0x0000, 0x002a, 0x0590,
		0x0100, 0x0000, 0x0591,
		0x0010, 0xc00b, 0x0592,
		0x0008, 0x0000, 0x0593,
		0x0000, 0x500a, 0x0598,
		0x1a00, 0x0000, 0x0599,
		0x0000, 0x3008, 0x05a0,
		0x2300, 0x0000, 0x05a1,
		0x0000, 0x002a, 0x05a8,
		0x0100, 0x0000, 0x05a9,
		0x0010, 0xc00b, 0x05aa,
		0x0008, 0x0000, 0x05ab,
		0x0000, 0x20ef, 0x05b0,
		0xe343, 0x0006, 0x05b1,
		0x0010, 0x0051, 0x05b2,
		0x0004, 0x0000, 0x05b3,
		0x0000, 0x052a, 0x05b8,
		0x0300, 0x0000, 0x05b9,
		0x0010, 0xc00f, 0x05ba,
		0x0008, 0x0000, 0x05bb,
		0x0000, 0x0008, 0x05c8,
		0x1a00, 0x0000, 0x05c9,
		0x0000, 0x00c0, 0x05f0,
		0x0004, 0x0100, 0x05f1,
		0x0060, 0x0200, 0x05f9,
		0x0008, 0x0008, 0x0600,
		0x800c, 0x0001, 0x0601,
		0x0001, 0x0000, 0x0608,
		0xc000, 0xdc01, 0x0609,
		0x0000, 0x0000, 0x060a,
		0x0002, 0x0000, 0x0610,
		0x3000, 0xd212, 0x0611,
		0x0000, 0x0000, 0x0612,
		0xb000, 0x1211, 0x0619,
		0x0000, 0x0000, 0x0620,
		0x4000, 0x5406, 0x0621,
		0x0000, 0x0000, 0x0622,
		0x3000, 0x0000, 0x0628,
		0x0040, 0x0108, 0x0629,
		0x0007, 0x0000, 0x062a,
		0x0008, 0x0040, 0x0630,
		0x3014, 0xd900, 0x0631,
		0x0000, 0x0000, 0x0632,
		0x2000, 0x00a2, 0x0638,
		0x3000, 0x0001, 0x0639,
		0x1008, 0x0000, 0x0640,
		0x4000, 0xe000, 0x0641,
		0x0000, 0x0000, 0x0642,
		0x1000, 0x1000, 0x0649,
		0x0000, 0x0000, 0x064a,
		0x8000, 0x0000, 0x0650,
		0x0000, 0x0000, 0x0651,
		0x0000, 0x012a, 0x0670,
		0x0200, 0x0000, 0x0671,
		0x0010, 0xc00a, 0x0672,
		0x0008, 0x0000, 0x0673,
		0x0000, 0x0108, 0x0678,
		0x1100, 0x0000, 0x0679,
		0x0000, 0x500a, 0x0680,
		0x1a00, 0x0000, 0x0681,
		0x0000, 0x002a, 0x0688,
		0x0100, 0x0000, 0x0689,
		0x0010, 0xc00d, 0x068a,
		0x0008, 0x0000, 0x068b,
		0x0000, 0x500a, 0x0690,
		0x2100, 0x0000, 0x0691,
		0x0000, 0x012a, 0x0698,
		0x0300, 0x0000, 0x0699,
		0x0010, 0xc00a, 0x069a,
		0x0008, 0x0000, 0x069b,
		0x0000, 0x12ef, 0x06a0,
		0xd343, 0x0008, 0x06a1,
		0x0010, 0x0050, 0x06a2,
		0x0004, 0x0000, 0x06a3,
		0x0000, 0x1008, 0x06a8,
		0x1300, 0x0000, 0x06a9,
		0x0000, 0x002a, 0x06b0,
		0x0200, 0x0000, 0x06b1,
		0x0010, 0xc00c, 0x06b2,
		0x0008, 0x0000, 0x06b3,
		0x0000, 0x022a, 0x06b8,
		0x0100, 0x0000, 0x06b9,
		0x0010, 0xc00c, 0x06ba,
		0x0008, 0x0000, 0x06bb,
		0x0000, 0x3008, 0x06c0,
		0x2100, 0x0000, 0x06c1,
		0x0000, 0x062a, 0x06c8,
		0x0300, 0x0000, 0x06c9,
		0x0010, 0xc010, 0x06ca,
		0x0008, 0x0000, 0x06cb,
		0x0000, 0x042a, 0x06d0,
		0x0200, 0x0000, 0x06d1,
		0x0010, 0xc00c, 0x06d2,
		0x0008, 0x0000, 0x06d3,
		0x0000, 0x0400, 0x0701,
		0x0000, 0x0000, 0x0708,
		0x0000, 0x4400, 0x0709,
		0x0000, 0x0000, 0x070a,
		0x0000, 0x0210, 0x0711,
		0x0000, 0x00c0, 0x0718,
		0x0000, 0x4068, 0x0719,
		0x0000, 0x0000, 0x071a,
		0x1008, 0x0000, 0x0720,
		0x4000, 0xda10, 0x0721,
		0x0000, 0x0000, 0x0722,
		0x0000, 0x0008, 0x0728,
		0x4000, 0x120c, 0x0729,
		0x3200, 0x0000, 0x0730,
		0x0000, 0xc811, 0x0731,
		0x0004, 0x0000, 0x0732,
		0x0000, 0x0700, 0x0738,
		0x3000, 0xd000, 0x0739,
		0x0000, 0x0000, 0x073a,
		0x1000, 0xd100, 0x0741,
		0x0000, 0x0000, 0x0742,
		0x0000, 0x1210, 0x0749,
		0x2020, 0x2000, 0x0750,
		0x0008, 0xc080, 0x0751,
		0x0006, 0x0000, 0x0752,
		0x0008, 0x0000, 0x0759,
		0x0000, 0x3008, 0x07a0,
		0x2100, 0x0000, 0x07a1,
		0x0000, 0x0408, 0x07a8,
		0x2400, 0x0000, 0x07a9,
		0x0000, 0x032a, 0x07b0,
		0x0300, 0x0000, 0x07b1,
		0x0010, 0xc00e, 0x07b2,
		0x0008, 0x0000, 0x07b3,
		0x0000, 0x002a, 0x07b8,
		0x0400, 0x0000, 0x07b9,
		0x0010, 0xc00a, 0x07ba,
		0x0008, 0x0000, 0x07bb,
		0x0000, 0x0008, 0x07c0,
		0x0900, 0x0000, 0x07c1,
		0x0000, 0x012a, 0x07c8,
		0x0400, 0x0000, 0x07c9,
		0x0010, 0xc00a, 0x07ca,
		0x0008, 0x0000, 0x07cb,
		0x0000, 0x3008, 0x07d0,
		0x2200, 0x0000, 0x07d1,
		0x0000, 0x12ef, 0x07d8,
		0x5a43, 0x0002, 0x07d9,
		0x0010, 0x0055, 0x07da,
		0x0004, 0x0000, 0x07db,
		0x0000, 0xa00a, 0x07e0,
		0x1b00, 0x0000, 0x07e1,
		0x0000, 0x0010, 0x0811,
		0x0000, 0xc010, 0x0819,
		0x0000, 0x0000, 0x081a,
		0x0000, 0x0000, 0x0821,
		0x0004, 0xc000, 0x0829,
		0x0000, 0x0000, 0x082a,
		0x0018, 0x00c0, 0x0830,
		0x0000, 0x0070, 0x0831,
		0x000b, 0x0000, 0x0838,
		0x3000, 0x0480, 0x0839,
		0x3000, 0xc308, 0x0841,
		0x0000, 0x0000, 0x0842,
		0x0000, 0x0000, 0x0848,
		0x2000, 0x0200, 0x0849,
		0x0008, 0x0200, 0x0851,
		0x0000, 0x0000, 0x0858,
		0x0000, 0x0204, 0x0859,
		0x0020, 0x0100, 0x0860,
		0x0008, 0x0480, 0x0861,
		0x0000, 0x0000, 0x0868,
		0x0000, 0x0000, 0x0871,
		0x0000, 0x0000, 0x0872,
		0x0000, 0x042a, 0x08a8,
		0x0200, 0x0000, 0x08a9,
		0x0010, 0xc00a, 0x08aa,
		0x0008, 0x0000, 0x08ab,
		0x0000, 0x0008, 0x08b0,
		0x2400, 0x0000, 0x08b1,
		0x0000, 0x3008, 0x08b8,
		0x2100, 0x0000, 0x08b9,
		0x0000, 0x022a, 0x08c0,
		0x0300, 0x0000, 0x08c1,
		0x0010, 0xc00b, 0x08c2,
		0x0008, 0x0000, 0x08c3,
		0x0000, 0x3008, 0x08d0,
		0x1a00, 0x0000, 0x08d1,
		0x0000, 0x022a, 0x08d8,
		0x0200, 0x0000, 0x08d9,
		0x0010, 0xc00b, 0x08da,
		0x0008, 0x0000, 0x08db,
		0x0000, 0x1008, 0x08e0,
		0x1a00, 0x0000, 0x08e1,
		0x0000, 0x500a, 0x08e8,
		0x1900, 0x0000, 0x08e9,
		0x0000, 0x4000, 0x0920,
		0x0000, 0x4001, 0x0928,
		0x0000, 0x0020, 0x0938,
		0x0000, 0x0000, 0x0940,
		0x0004, 0x0000, 0x0941,
		0x0000, 0x8000, 0x0948,
		0x0004, 0x0000, 0x0949,
		0x0000, 0x0001, 0x0950,
		0x0008, 0x0000, 0x0951,
		0x0000, 0x0000, 0x0958,
		0x0008, 0x0000, 0x0959,
		0x0018, 0x0000, 0x0961,
		0x0000, 0x0000, 0x0968,
		0x0024, 0x0000, 0x0969,
		0x0400, 0x8000, 0x0970,
		0x0000, 0x0000, 0x0971,
		0x0000, 0x0000, 0x0978,
		0x0000, 0x0001, 0x0980,
		0xc000, 0x4000, 0x09a0,
		0xfe00, 0x005f, 0x09a1,
		0x0000, 0x0000, 0x09a2,
		0x0000, 0x0308, 0x09a3,
		0xb000, 0x4000, 0x09a8,
		0xfe00, 0x005f, 0x09a9,
		0x0000, 0x0000, 0x09aa,
		0x0000, 0x0208, 0x09ab,
		0xe000, 0x4000, 0x09b0,
		0xfe00, 0x005f, 0x09b1,
		0x0000, 0x0000, 0x09b2,
		0x0000, 0x2888, 0x09b3,
		0x0000, 0x0000, 0x09b4,
		0xd000, 0x4000, 0x09b8,
		0xfe00, 0x005f, 0x09b9,
		0x0000, 0x0000, 0x09ba,
		0x0000, 0x2808, 0x09bb,
		0x0080, 0x0000, 0x09bc,
		0x8000, 0x0000, 0x09c0,
		0x0130, 0x005d, 0x09c1,
		0x0000, 0x0000, 0x09c2,
		0x0000, 0x0008, 0x09c3,
		0x1000, 0x0001, 0x09c8,
		0x0330, 0x005a, 0x09c9,
		0x0000, 0x0000, 0x09ca,
		0x0000, 0x0008, 0x09cb,
		0xa000, 0x4000, 0x09d0,
		0xfe00, 0x005f, 0x09d1,
		0x0000, 0x0000, 0x09d2,
		0x0000, 0x0208, 0x09d3,
		0xb000, 0x4000, 0x09d8,
		0xfe00, 0x005f, 0x09d9,
		0x0000, 0x0000, 0x09da,
		0x0000, 0x2988, 0x09db,
		0x0000, 0x0000, 0x09dc,
		0x9000, 0x4000, 0x09e0,
		0xfe00, 0x005f, 0x09e1,
		0x0000, 0x0000, 0x09e2,
		0x0000, 0x0388, 0x09e3,
		0xa000, 0x4000, 0x09e8,
		0xfe00, 0x005f, 0x09e9,
		0x0000, 0x0000, 0x09ea,
		0x0000, 0x0208, 0x09eb,
		0x0000, 0x0001, 0x09f8,
		0x0330, 0x005a, 0x09f9,
		0x0000, 0x0000, 0x09fa,
		0x0000, 0x0008, 0x09fb,
		0xc000, 0x4000, 0x0a00,
		0xfe00, 0x005f, 0x0a01,
		0x0000, 0x0000, 0x0a02,
		0x0000, 0x2888, 0x0a03,
		0x0000, 0x0000, 0x0a04,
		0xd000, 0x4000, 0x0a08,
		0xfe00, 0x005f, 0x0a09,
		0x0000, 0x0000, 0x0a0a,
		0x0000, 0x2a88, 0x0a0b,
		0x0000, 0x0000, 0x0a0c,
	]


""" kernel: GEMMOS, ping-phase"""
cfgbit_GEMMOS_ping = [
		0xf000, 0x4000, 0x0008,
		0xa000, 0x0000, 0x0010,
		0xd000, 0x4000, 0x0018,
		0xc000, 0x4000, 0x0020,
		0x8000, 0x0000, 0x0028,
		0x9000, 0x0000, 0x0030,
		0xe000, 0x4000, 0x0038,
		0x3000, 0x0001, 0x0040,
		0xb000, 0x0000, 0x0048,
		0xe000, 0x4000, 0x0050,
		0xd000, 0x4000, 0x0058,
		0xa000, 0x0000, 0x0060,
		0x9000, 0x0000, 0x0068,
		0x4000, 0x0001, 0x0078,
		0x8000, 0x0000, 0x0080,
		0xc000, 0x4000, 0x09a0,
		0xb000, 0x4000, 0x09a8,
		0xe000, 0x4000, 0x09b0,
		0xd000, 0x4000, 0x09b8,
		0x8000, 0x0000, 0x09c0,
		0x1000, 0x0001, 0x09c8,
		0xa000, 0x4000, 0x09d0,
		0xb000, 0x4000, 0x09d8,
		0x9000, 0x4000, 0x09e0,
		0xa000, 0x4000, 0x09e8,
		0x0000, 0x0001, 0x09f8,
		0xc000, 0x4000, 0x0a00,
		0xd000, 0x4000, 0x0a08,
	]

""" kernel: GEMMOS, pong-phase"""

cfgbit_GEMMOS_pong = [
		0xf010, 0x4000, 0x0008,
		0xa600, 0x0000, 0x0010,
		0xd010, 0x4000, 0x0018,
		0xc010, 0x4000, 0x0020,
		0x8600, 0x0000, 0x0028,
		0x9600, 0x0000, 0x0030,
		0xe010, 0x4000, 0x0038,
		0x3c00, 0x0001, 0x0040,
		0xb600, 0x0000, 0x0048,
		0xe010, 0x4000, 0x0050,
		0xd010, 0x4000, 0x0058,
		0xa600, 0x0000, 0x0060,
		0x9600, 0x0000, 0x0068,
		0x4c00, 0x0001, 0x0078,
		0x8600, 0x0000, 0x0080,
		0xc010, 0x4000, 0x09a0,
		0xb010, 0x4000, 0x09a8,
		0xe010, 0x4000, 0x09b0,
		0xd010, 0x4000, 0x09b8,
		0x8600, 0x0000, 0x09c0,
		0x1c00, 0x0001, 0x09c8,
		0xa010, 0x4000, 0x09d0,
		0xb010, 0x4000, 0x09d8,
		0x9010, 0x4000, 0x09e0,
		0xa010, 0x4000, 0x09e8,
		0x0c00, 0x0001, 0x09f8,
		0xc010, 0x4000, 0x0a00,
		0xd010, 0x4000, 0x0a08,
	]


async def matmul_0(runtime: DeviceRuntime, arg_0: ndarray, arg_1: ndarray, arg_2: ndarray):
    # runtime.log.info("[ADORA] Starting CGRA call (matmul_0)")
    iptrs, idata = [],[]
    optrs, odata, olen = [],[],[]
    configs, data_ptr = [],[]
    #######################################
    ### Emit GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 2, 768, 8, 4>} : (memref<8x768xbf16>, memref<768x3072xbf16>, memref<8x3072xbf16>) -> memref<8x3072xbf16>
    #######################################
    pingpong = False
    ptrs_ping, ptrs_pong = [], []
    ### Pingpong DataBlockLoadOp: %26 = ADORA.BlockLoad %arg2 [%25, %arg4] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x24000, 16))
    ptrs_pong.append(DeviceData(0x24000+16, 16))
    ### Pingpong DataBlockLoadOp: %36 = ADORA.BlockLoad %arg2 [%arg3, %35] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "20", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x28000, 16))
    ptrs_pong.append(DeviceData(0x28000+16, 16))
    ### Pingpong DataBlockLoadOp: %29 = ADORA.BlockLoad %arg2 [%arg3, %28] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "16", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x26000, 16))
    ptrs_pong.append(DeviceData(0x26000+16, 16))
    ### Pingpong DataBlockLoadOp: %15 = ADORA.BlockLoad %arg0 [%14, %c0_5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x16000, 1536))
    ptrs_pong.append(DeviceData(0x16000+1536, 1536))
    ### Pingpong DataBlockLoadOp: %16 = ADORA.BlockLoad %arg1 [%c0_6, %arg4] : memref<768x3072xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x22000, 3072))
    ptrs_pong.append(DeviceData(0x22000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %18 = ADORA.BlockLoad %arg1 [%c0_6, %17] : memref<768x3072xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x18000, 3072))
    ptrs_pong.append(DeviceData(0x18000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %11 = ADORA.BlockLoad %arg0 [%10, %c0_3] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x4000, 1536))
    ptrs_pong.append(DeviceData(0x4000+1536, 1536))
    ### Pingpong DataBlockLoadOp: %9 = ADORA.BlockLoad %arg0 [%8, %c0_2] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x14000, 1536))
    ptrs_pong.append(DeviceData(0x14000+1536, 1536))
    ### Pingpong DataBlockLoadOp: %1 = ADORA.BlockLoad %arg0 [%arg3, 0] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x0, 1536))
    ptrs_pong.append(DeviceData(0x0+1536, 1536))
    ### Pingpong DataBlockLoadOp: %47 = ADORA.BlockLoad %arg2 [%45, %46] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "26", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x34000, 16))
    ptrs_pong.append(DeviceData(0x34000+16, 16))
    ### Pingpong DataBlockLoadOp: %33 = ADORA.BlockLoad %arg2 [%31, %32] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "18", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x8000, 16))
    ptrs_pong.append(DeviceData(0x8000+16, 16))
    ### Pingpong DataBlockLoadOp: %3 = ADORA.BlockLoad %arg0 [%2, %c0] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x10000, 1536))
    ptrs_pong.append(DeviceData(0x10000+1536, 1536))
    ### Pingpong DataBlockLoadOp: %43 = ADORA.BlockLoad %arg2 [%arg3, %42] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "24", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x32000, 16))
    ptrs_pong.append(DeviceData(0x32000+16, 16))
    ### Pingpong DataBlockLoadOp: %22 = ADORA.BlockLoad %arg1 [%c0_6, %21] : memref<768x3072xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x30000, 3072))
    ptrs_pong.append(DeviceData(0x30000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %23 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x1a000, 16))
    ptrs_pong.append(DeviceData(0x1a000+16, 16))
    ### Pingpong DataBlockLoadOp: %13 = ADORA.BlockLoad %arg0 [%12, %c0_4] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x20000, 1536))
    ptrs_pong.append(DeviceData(0x20000+1536, 1536))
    ### Pingpong DataBlockLoadOp: %7 = ADORA.BlockLoad %arg0 [%6, %c0_1] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x12000, 1536))
    ptrs_pong.append(DeviceData(0x12000+1536, 1536))
    ### Pingpong DataBlockLoadOp: %40 = ADORA.BlockLoad %arg2 [%38, %39] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "22", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0xa000, 16))
    ptrs_pong.append(DeviceData(0xa000+16, 16))
    ### Pingpong DataBlockLoadOp: %20 = ADORA.BlockLoad %arg1 [%c0_6, %19] : memref<768x3072xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x6000, 3072))
    ptrs_pong.append(DeviceData(0x6000+3072, 3072))
    ### Pingpong DataBlockLoadOp: %5 = ADORA.BlockLoad %arg0 [%4, %c0_0] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x2000, 1536))
    ptrs_pong.append(DeviceData(0x2000+1536, 1536))
    ### Pingpong LocalMemAllocOp: %41 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "23", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0xe000, 16))
    ptrs_pong.append(DeviceData(0xe000+16, 16))
    ### Pingpong LocalMemAllocOp: %44 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "25", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x38000, 16))
    ptrs_pong.append(DeviceData(0x38000+16, 16))
    ### Pingpong LocalMemAllocOp: %34 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "19", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0xc000, 16))
    ptrs_pong.append(DeviceData(0xc000+16, 16))
    ### Pingpong LocalMemAllocOp: %48 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "27", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x3a000, 16))
    ptrs_pong.append(DeviceData(0x3a000+16, 16))
    ### Pingpong LocalMemAllocOp: %24 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x1c000, 16))
    ptrs_pong.append(DeviceData(0x1c000+16, 16))
    ### Pingpong LocalMemAllocOp: %30 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "17", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x36000, 16))
    ptrs_pong.append(DeviceData(0x36000+16, 16))
    ### Pingpong LocalMemAllocOp: %37 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "21", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x2c000, 16))
    ptrs_pong.append(DeviceData(0x2c000+16, 16))
    ### Pingpong LocalMemAllocOp: %27 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x2a000, 16))
    ptrs_pong.append(DeviceData(0x2a000+16, 16))
    pingpong = False
    stream = runtime.create_stream()
    config_GEMMOS = DeviceConfig(config_values=cfgbit_GEMMOS, iob_en=[0xff,0xdf,0xfe,0x77], data_ptr=data_ptr)
    config_GEMMOS_ping = DeviceConfig(config_values=cfgbit_GEMMOS_ping, iob_en=[0xff,0xdf,0xfe,0x77], data_ptr=ptrs_ping)
    config_GEMMOS_pong = DeviceConfig(config_values=cfgbit_GEMMOS_pong, iob_en=[0xff,0xdf,0xfe,0x77], data_ptr=ptrs_pong)
    await aux_stream_pingpong_init(stream, [config_GEMMOS, config_GEMMOS_ping, config_GEMMOS_pong])

    for int_3 in range(0, 8, 8):
        
        ## %1 = ADORA.BlockLoad %arg0 [%arg3, 0] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
        idata.append(arg_0[int_3:int_3+1,0:0+768])
        iptrs.append(DeviceData(0x0+1536 if pingpong else 0x0, 1536))

        int_4 = int_3 + 1
        
        ## %3 = ADORA.BlockLoad %arg0 [%2, %c0] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
        idata.append(arg_0[int_4:int_4+1,:+768])
        iptrs.append(DeviceData(0x10000+1536 if pingpong else 0x10000, 1536))

        int_5 = int_3 + 2
        
        ## %5 = ADORA.BlockLoad %arg0 [%4, %c0_0] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
        idata.append(arg_0[int_5:int_5+1,:+768])
        iptrs.append(DeviceData(0x2000+1536 if pingpong else 0x2000, 1536))

        int_6 = int_3 + 3
        
        ## %7 = ADORA.BlockLoad %arg0 [%6, %c0_1] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
        idata.append(arg_0[int_6:int_6+1,:+768])
        iptrs.append(DeviceData(0x12000+1536 if pingpong else 0x12000, 1536))

        int_7 = int_3 + 4
        
        ## %9 = ADORA.BlockLoad %arg0 [%8, %c0_2] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
        idata.append(arg_0[int_7:int_7+1,:+768])
        iptrs.append(DeviceData(0x14000+1536 if pingpong else 0x14000, 1536))

        int_8 = int_3 + 5
        
        ## %11 = ADORA.BlockLoad %arg0 [%10, %c0_3] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
        idata.append(arg_0[int_8:int_8+1,:+768])
        iptrs.append(DeviceData(0x4000+1536 if pingpong else 0x4000, 1536))

        int_9 = int_3 + 6
        
        ## %13 = ADORA.BlockLoad %arg0 [%12, %c0_4] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
        idata.append(arg_0[int_9:int_9+1,:+768])
        iptrs.append(DeviceData(0x20000+1536 if pingpong else 0x20000, 1536))

        int_10 = int_3 + 7
        
        ## %15 = ADORA.BlockLoad %arg0 [%14, %c0_5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
        idata.append(arg_0[int_10:int_10+1,:+768])
        iptrs.append(DeviceData(0x16000+1536 if pingpong else 0x16000, 1536))

        for int_11 in range(0, 3072, 8):
            
            ## %16 = ADORA.BlockLoad %arg1 [%c0_6, %arg4] : memref<768x3072xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_1[:+768:1,int_11:int_11+8:4])
            iptrs.append(DeviceData(0x22000+3072 if pingpong else 0x22000, 3072))

            int_12 = int_11 + 1
            
            ## %18 = ADORA.BlockLoad %arg1 [%c0_6, %17] : memref<768x3072xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_1[:+768:1,int_12:int_12+8:4])
            iptrs.append(DeviceData(0x18000+3072 if pingpong else 0x18000, 3072))

            int_13 = int_11 + 2
            
            ## %20 = ADORA.BlockLoad %arg1 [%c0_6, %19] : memref<768x3072xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_1[:+768:1,int_13:int_13+8:4])
            iptrs.append(DeviceData(0x6000+3072 if pingpong else 0x6000, 3072))

            int_14 = int_11 + 3
            
            ## %22 = ADORA.BlockLoad %arg1 [%c0_6, %21] : memref<768x3072xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_1[:+768:1,int_14:int_14+8:4])
            iptrs.append(DeviceData(0x30000+3072 if pingpong else 0x30000, 3072))

            
            ## %23 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_3:int_3+4:1,int_11:int_11+8:4])
            iptrs.append(DeviceData(0x1a000+16 if pingpong else 0x1a000, 16))

            
            ## %24 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
            data_ptr.append(DeviceData(0x1c000+16 if pingpong else 0x1c000, 16))
            int_15 = int_3 + 4
            
            ## %26 = ADORA.BlockLoad %arg2 [%25, %arg4] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_15:int_15+4:1,int_11:int_11+8:4])
            iptrs.append(DeviceData(0x24000+16 if pingpong else 0x24000, 16))

            
            ## %27 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
            data_ptr.append(DeviceData(0x2a000+16 if pingpong else 0x2a000, 16))
            int_16 = int_11 + 1
            
            ## %29 = ADORA.BlockLoad %arg2 [%arg3, %28] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "16", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_3:int_3+4:1,int_16:int_16+8:4])
            iptrs.append(DeviceData(0x26000+16 if pingpong else 0x26000, 16))

            
            ## %30 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "17", KernelName = "GEMMOS", Pingpong}
            data_ptr.append(DeviceData(0x36000+16 if pingpong else 0x36000, 16))
            int_17 = int_3 + 4
            int_18 = int_11 + 1
            
            ## %33 = ADORA.BlockLoad %arg2 [%31, %32] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "18", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_17:int_17+4:1,int_18:int_18+8:4])
            iptrs.append(DeviceData(0x8000+16 if pingpong else 0x8000, 16))

            
            ## %34 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "19", KernelName = "GEMMOS", Pingpong}
            data_ptr.append(DeviceData(0xc000+16 if pingpong else 0xc000, 16))
            int_19 = int_11 + 2
            
            ## %36 = ADORA.BlockLoad %arg2 [%arg3, %35] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "20", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_3:int_3+4:1,int_19:int_19+8:4])
            iptrs.append(DeviceData(0x28000+16 if pingpong else 0x28000, 16))

            
            ## %37 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "21", KernelName = "GEMMOS", Pingpong}
            data_ptr.append(DeviceData(0x2c000+16 if pingpong else 0x2c000, 16))
            int_20 = int_3 + 4
            int_21 = int_11 + 2
            
            ## %40 = ADORA.BlockLoad %arg2 [%38, %39] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "22", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_20:int_20+4:1,int_21:int_21+8:4])
            iptrs.append(DeviceData(0xa000+16 if pingpong else 0xa000, 16))

            
            ## %41 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "23", KernelName = "GEMMOS", Pingpong}
            data_ptr.append(DeviceData(0xe000+16 if pingpong else 0xe000, 16))
            int_22 = int_11 + 3
            
            ## %43 = ADORA.BlockLoad %arg2 [%arg3, %42] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "24", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_3:int_3+4:1,int_22:int_22+8:4])
            iptrs.append(DeviceData(0x32000+16 if pingpong else 0x32000, 16))

            
            ## %44 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "25", KernelName = "GEMMOS", Pingpong}
            data_ptr.append(DeviceData(0x38000+16 if pingpong else 0x38000, 16))
            int_23 = int_3 + 4
            int_24 = int_11 + 3
            
            ## %47 = ADORA.BlockLoad %arg2 [%45, %46] : memref<8x3072xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "26", KernelName = "GEMMOS", Pingpong}
            idata.append(arg_2[int_23:int_23+4:1,int_24:int_24+8:4])
            iptrs.append(DeviceData(0x34000+16 if pingpong else 0x34000, 16))

            
            ## %48 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "27", KernelName = "GEMMOS", Pingpong}
            data_ptr.append(DeviceData(0x3a000+16 if pingpong else 0x3a000, 16))
            
            ### GEMMOS
            data_ptr.append(iptrs)
            config_GEMMOS= DeviceConfig(
            	config_values=cfgbit_GEMMOS,
            	iob_en=[0xff,0xdf,0xfe,0x77],
            	data_ptr=data_ptr
            )
            configs.append(config_GEMMOS)
            

            
            ## ADORA.BlockStore %24, %arg2 [%arg3, %arg4] : memref<4x2xbf16> -> memref<8x3072xbf16> , stride [1, 4] {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
            odata.append(arg_2[int_3:int_3+4:1,int_11:int_11+8:4])
            optrs.append(DeviceData(0x1c000+16 if pingpong else 0x1c000, 16))
            olen.append(16)

            int_25 = int_3 + 4
            
            ## ADORA.BlockStore %27, %arg2 [%49, %arg4] : memref<4x2xbf16> -> memref<8x3072xbf16> , stride [1, 4] {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
            odata.append(arg_2[int_25:int_25+4:1,int_11:int_11+8:4])
            optrs.append(DeviceData(0x2a000+16 if pingpong else 0x2a000, 16))
            olen.append(16)

            int_26 = int_11 + 1
            
            ## ADORA.BlockStore %30, %arg2 [%arg3, %50] : memref<4x2xbf16> -> memref<8x3072xbf16> , stride [1, 4] {ADORAGemm, Id = "17", KernelName = "GEMMOS", Pingpong}
            odata.append(arg_2[int_3:int_3+4:1,int_26:int_26+8:4])
            optrs.append(DeviceData(0x36000+16 if pingpong else 0x36000, 16))
            olen.append(16)

            int_27 = int_3 + 4
            int_28 = int_11 + 1
            
            ## ADORA.BlockStore %34, %arg2 [%51, %52] : memref<4x2xbf16> -> memref<8x3072xbf16> , stride [1, 4] {ADORAGemm, Id = "19", KernelName = "GEMMOS", Pingpong}
            odata.append(arg_2[int_27:int_27+4:1,int_28:int_28+8:4])
            optrs.append(DeviceData(0xc000+16 if pingpong else 0xc000, 16))
            olen.append(16)

            int_29 = int_11 + 2
            
            ## ADORA.BlockStore %37, %arg2 [%arg3, %53] : memref<4x2xbf16> -> memref<8x3072xbf16> , stride [1, 4] {ADORAGemm, Id = "21", KernelName = "GEMMOS", Pingpong}
            odata.append(arg_2[int_3:int_3+4:1,int_29:int_29+8:4])
            optrs.append(DeviceData(0x2c000+16 if pingpong else 0x2c000, 16))
            olen.append(16)

            int_30 = int_3 + 4
            int_31 = int_11 + 2
            
            ## ADORA.BlockStore %41, %arg2 [%54, %55] : memref<4x2xbf16> -> memref<8x3072xbf16> , stride [1, 4] {ADORAGemm, Id = "23", KernelName = "GEMMOS", Pingpong}
            odata.append(arg_2[int_30:int_30+4:1,int_31:int_31+8:4])
            optrs.append(DeviceData(0xe000+16 if pingpong else 0xe000, 16))
            olen.append(16)

            int_32 = int_11 + 3
            
            ## ADORA.BlockStore %44, %arg2 [%arg3, %56] : memref<4x2xbf16> -> memref<8x3072xbf16> , stride [1, 4] {ADORAGemm, Id = "25", KernelName = "GEMMOS", Pingpong}
            odata.append(arg_2[int_3:int_3+4:1,int_32:int_32+8:4])
            optrs.append(DeviceData(0x38000+16 if pingpong else 0x38000, 16))
            olen.append(16)

            int_33 = int_3 + 4
            int_34 = int_11 + 3
            
            ## ADORA.BlockStore %48, %arg2 [%57, %58] : memref<4x2xbf16> -> memref<8x3072xbf16> , stride [1, 4] {ADORAGemm, Id = "27", KernelName = "GEMMOS", Pingpong}
            odata.append(arg_2[int_33:int_33+4:1,int_34:int_34+8:4])
            optrs.append(DeviceData(0x3a000+16 if pingpong else 0x3a000, 16))
            olen.append(16)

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
    ### End of GemmOp:%0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 2, 768, 8, 4>} : (memref<8x768xbf16>, memref<768x3072xbf16>, memref<8x3072xbf16>) -> memref<8x3072xbf16>
    #######################################

    await stream.synchronize()
