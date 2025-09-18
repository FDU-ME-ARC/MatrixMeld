
"""
Copyright (c) 2025 ADORA
All rights reserved.
Automatically generated file for pytest/cocotb based CGRA call function from ADORA.
Generated on: 2025-09-09 13:46:40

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
        await stream.memcpyDeviceToHost(d_data=optrs[i], h_data=odata[i], size=olen[i], dtype='i')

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
""" kernel: GEMMOS,  cfgNum: 336"""
cfgbit_GEMMOS = [
		0x1000, 0x0001, 0x0010,
		0x0308, 0x005f, 0x0011,
		0x0000, 0x0000, 0x0012,
		0x0000, 0x0008, 0x0013,
		0xa000, 0x4000, 0x0038,
		0xfe00, 0x005f, 0x0039,
		0x0000, 0x0000, 0x003a,
		0x0000, 0x2788, 0x003b,
		0x0080, 0x0000, 0x003c,
		0x8000, 0x0000, 0x0040,
		0x8108, 0x005f, 0x0041,
		0x0000, 0x0000, 0x0042,
		0x0000, 0x0008, 0x0043,
		0x0000, 0x0001, 0x0048,
		0x0308, 0x005f, 0x0049,
		0x0000, 0x0000, 0x004a,
		0x0000, 0x0008, 0x004b,
		0x1000, 0x0001, 0x0058,
		0x0308, 0x005f, 0x0059,
		0x0000, 0x0000, 0x005a,
		0x0000, 0x0008, 0x005b,
		0xc000, 0x4000, 0x0060,
		0xfe00, 0x005f, 0x0061,
		0x0000, 0x0000, 0x0062,
		0x0000, 0x0008, 0x0063,
		0xd000, 0x4000, 0x0068,
		0xfe00, 0x005f, 0x0069,
		0x0000, 0x0000, 0x006a,
		0x0000, 0x2808, 0x006b,
		0x0080, 0x0000, 0x006c,
		0xa000, 0x4000, 0x0070,
		0xfe00, 0x005f, 0x0071,
		0x0000, 0x0000, 0x0072,
		0x0000, 0x0088, 0x0073,
		0xb000, 0x4000, 0x0080,
		0xfe00, 0x005f, 0x0081,
		0x0000, 0x0000, 0x0082,
		0x0000, 0x0308, 0x0083,
		0x0000, 0x0000, 0x0098,
		0x2000, 0x0000, 0x00a0,
		0x0000, 0x0002, 0x00a8,
		0x0000, 0x0002, 0x00b0,
		0x0000, 0x0002, 0x00b8,
		0x0000, 0x0002, 0x00c0,
		0x0003, 0x0030, 0x00c8,
		0x0000, 0x0011, 0x00d0,
		0x1100, 0x0038, 0x00d8,
		0x0000, 0x001a, 0x00e0,
		0x0100, 0x0022, 0x00e8,
		0x0000, 0x0002, 0x00f0,
		0x0000, 0x0000, 0x00f8,
		0x0000, 0x0000, 0x0108,
		0x0000, 0x300a, 0x0120,
		0x0a00, 0x0000, 0x0121,
		0x0000, 0x300a, 0x0148,
		0x2300, 0x0000, 0x0149,
		0x0000, 0x002c, 0x0150,
		0x0300, 0x0000, 0x0151,
		0x0010, 0x200a, 0x0152,
		0x0008, 0x0000, 0x0153,
		0x0000, 0x012c, 0x0158,
		0x0200, 0x0000, 0x0159,
		0x0010, 0x2008, 0x015a,
		0x0008, 0x0000, 0x015b,
		0x0000, 0x010a, 0x0160,
		0x1900, 0x0000, 0x0161,
		0x0000, 0x000a, 0x0170,
		0x1900, 0x0000, 0x0171,
		0x0000, 0x500c, 0x0180,
		0x1300, 0x0000, 0x0181,
		0x0000, 0x0000, 0x01b0,
		0x0060, 0x0000, 0x01b1,
		0x0010, 0x0000, 0x01c9,
		0x0200, 0x0000, 0x01d0,
		0x0004, 0x0080, 0x01d8,
		0x0082, 0x0000, 0x01d9,
		0x0000, 0x2000, 0x01e0,
		0x008c, 0x0000, 0x01e1,
		0x0000, 0x2000, 0x01e8,
		0x0080, 0x0000, 0x01e9,
		0x0000, 0x2000, 0x01f0,
		0x008c, 0x0000, 0x01f1,
		0x0000, 0x2000, 0x01f8,
		0x0024, 0x0000, 0x01f9,
		0x0068, 0x0000, 0x0201,
		0x0200, 0x0000, 0x0208,
		0x0000, 0x002c, 0x0238,
		0x0100, 0x0000, 0x0239,
		0x0010, 0x2009, 0x023a,
		0x0008, 0x0000, 0x023b,
		0x0000, 0x12f2, 0x0258,
		0x9a43, 0x0008, 0x0259,
		0x0010, 0x004f, 0x025a,
		0x0004, 0x0000, 0x025b,
		0x0000, 0x22f2, 0x0278,
		0xdc42, 0x0008, 0x0279,
		0x0010, 0x0050, 0x027a,
		0x0004, 0x0000, 0x027b,
		0x0060, 0x0000, 0x02c1,
		0x0000, 0x0000, 0x02c9,
		0x0000, 0x0000, 0x02d8,
		0x0002, 0x0000, 0x02d9,
		0x0400, 0x0000, 0x02e0,
		0x0040, 0x0000, 0x02e8,
		0x006c, 0x0000, 0x02e9,
		0x0000, 0x3001, 0x02f0,
		0x0010, 0x0000, 0x02f1,
		0x0000, 0x1000, 0x02f8,
		0x0068, 0x0000, 0x02f9,
		0x1400, 0x0000, 0x0300,
		0x0060, 0x0000, 0x0301,
		0x8000, 0x0000, 0x0308,
		0x0060, 0x0000, 0x0311,
		0x0000, 0x002c, 0x0358,
		0x0400, 0x0000, 0x0359,
		0x0010, 0x2009, 0x035a,
		0x0008, 0x0000, 0x035b,
		0x0000, 0x500c, 0x0370,
		0x1100, 0x0000, 0x0371,
		0x0000, 0x100a, 0x0378,
		0x0c00, 0x0000, 0x0379,
		0x0000, 0x002c, 0x0380,
		0x0300, 0x0000, 0x0381,
		0x0010, 0x2009, 0x0382,
		0x0008, 0x0000, 0x0383,
		0x0000, 0x032c, 0x0388,
		0x0300, 0x0000, 0x0389,
		0x0010, 0x200b, 0x038a,
		0x0008, 0x0000, 0x038b,
		0x0000, 0x032c, 0x0390,
		0x0100, 0x0000, 0x0391,
		0x0010, 0x200a, 0x0392,
		0x0008, 0x0000, 0x0393,
		0x0000, 0x0042, 0x03d0,
		0x0060, 0x0000, 0x03d1,
		0x0070, 0x0000, 0x03d9,
		0x0040, 0x0000, 0x03e1,
		0x0000, 0x0000, 0x03e8,
		0x0002, 0x0000, 0x03e9,
		0x0000, 0x0100, 0x03f0,
		0x000a, 0x0000, 0x03f1,
		0x0000, 0x3000, 0x03f8,
		0x0068, 0x0000, 0x03f9,
		0x0000, 0x3000, 0x0400,
		0x0001, 0x0000, 0x0401,
		0x0002, 0x2002, 0x0408,
		0x0060, 0x0000, 0x0409,
		0x0100, 0x0000, 0x0410,
		0x0062, 0x0000, 0x0411,
		0x0060, 0x0000, 0x0421,
		0x0000, 0x012c, 0x0450,
		0x0200, 0x0000, 0x0451,
		0x0010, 0x2009, 0x0452,
		0x0008, 0x0000, 0x0453,
		0x0000, 0x100a, 0x0458,
		0x0c00, 0x0000, 0x0459,
		0x0000, 0x010a, 0x0470,
		0x1300, 0x0000, 0x0471,
		0x0000, 0x000a, 0x0490,
		0x0b00, 0x0000, 0x0491,
		0x0060, 0x0000, 0x04e1,
		0x8001, 0x0001, 0x04e8,
		0x0002, 0x0000, 0x04e9,
		0x0000, 0x4400, 0x04f0,
		0x0300, 0x0000, 0x04f8,
		0x0002, 0x0000, 0x04f9,
		0x0000, 0x0000, 0x0500,
		0x0002, 0x0000, 0x0501,
		0x0060, 0x0000, 0x0509,
		0x0300, 0x0000, 0x0518,
		0x0002, 0x0000, 0x0519,
		0x0000, 0x0000, 0x0520,
		0x0062, 0x0000, 0x0521,
		0x0000, 0x0002, 0x0530,
		0x0000, 0x31f2, 0x0570,
		0x8932, 0x0006, 0x0571,
		0x0010, 0x004f, 0x0572,
		0x0004, 0x0000, 0x0573,
		0x0000, 0x100a, 0x0598,
		0x1300, 0x0000, 0x0599,
		0x0000, 0x800c, 0x05b8,
		0x0b00, 0x0000, 0x05b9,
		0x006c, 0x0000, 0x05f1,
		0x2000, 0x0000, 0x05f8,
		0x0008, 0x0000, 0x05f9,
		0x0000, 0x0001, 0x0600,
		0x0002, 0x0000, 0x0601,
		0x0000, 0x00c0, 0x0608,
		0x0002, 0x0000, 0x0609,
		0x0000, 0x3000, 0x0610,
		0x0002, 0x0000, 0x0611,
		0x0000, 0x3000, 0x0618,
		0x0070, 0x0000, 0x0619,
		0x0200, 0x3000, 0x0620,
		0x0000, 0x4000, 0x0628,
		0x0002, 0x0000, 0x0629,
		0x0000, 0x8000, 0x0630,
		0x0060, 0x0000, 0x0631,
		0x0300, 0x0000, 0x0640,
		0x0000, 0x0000, 0x0649,
		0x0000, 0x002c, 0x0680,
		0x0300, 0x0000, 0x0681,
		0x0010, 0x2009, 0x0682,
		0x0008, 0x0000, 0x0683,
		0x0000, 0x100a, 0x0688,
		0x0a00, 0x0000, 0x0689,
		0x0000, 0x002c, 0x06b0,
		0x0100, 0x0000, 0x06b1,
		0x0010, 0x2009, 0x06b2,
		0x0008, 0x0000, 0x06b3,
		0x0000, 0x0002, 0x0700,
		0x0100, 0x00c0, 0x0708,
		0x0000, 0x0000, 0x0709,
		0x8000, 0x3000, 0x0710,
		0x0002, 0x0000, 0x0711,
		0x0000, 0x4000, 0x0718,
		0x0002, 0x0000, 0x0719,
		0x0000, 0x8040, 0x0720,
		0x0010, 0x0000, 0x0721,
		0x0000, 0x0000, 0x0728,
		0x0001, 0x0000, 0x0729,
		0x0000, 0x0000, 0x0738,
		0x0012, 0x0000, 0x0739,
		0x0068, 0x0000, 0x0741,
		0x0008, 0x0000, 0x0749,
		0x0000, 0x0000, 0x0750,
		0x0008, 0x0000, 0x0751,
		0x0000, 0x0600, 0x0758,
		0x004c, 0x0000, 0x0759,
		0x0000, 0x1000, 0x0760,
		0x0040, 0x0000, 0x0761,
		0x0000, 0x010a, 0x0788,
		0x0a00, 0x0000, 0x0789,
		0x0000, 0x002c, 0x0790,
		0x0200, 0x0000, 0x0791,
		0x0010, 0x200a, 0x0792,
		0x0008, 0x0000, 0x0793,
		0x0000, 0x500c, 0x0798,
		0x2100, 0x0000, 0x0799,
		0x0000, 0x002c, 0x07a0,
		0x0200, 0x0000, 0x07a1,
		0x0010, 0x2009, 0x07a2,
		0x0008, 0x0000, 0x07a3,
		0x0000, 0x020a, 0x07a8,
		0x1300, 0x0000, 0x07a9,
		0x0000, 0x10f2, 0x07d8,
		0x9b33, 0x0008, 0x07d9,
		0x0010, 0x004f, 0x07da,
		0x0004, 0x0000, 0x07db,
		0x0000, 0x002c, 0x07e8,
		0x0300, 0x0000, 0x07e9,
		0x0010, 0x200a, 0x07ea,
		0x0008, 0x0000, 0x07eb,
		0x0000, 0x002c, 0x07f0,
		0x0300, 0x0000, 0x07f1,
		0x0010, 0x200a, 0x07f2,
		0x0008, 0x0000, 0x07f3,
		0x0080, 0x0000, 0x0819,
		0x0000, 0x0000, 0x0820,
		0x0012, 0x0000, 0x0821,
		0x0004, 0x0000, 0x0828,
		0x000a, 0x0000, 0x0829,
		0x4200, 0x4000, 0x0830,
		0x0001, 0x0000, 0x0831,
		0x0004, 0x0000, 0x0841,
		0x0000, 0x0000, 0x0848,
		0x000a, 0x0000, 0x0849,
		0x8000, 0x0000, 0x0850,
		0x0008, 0x0000, 0x0851,
		0x0008, 0x0000, 0x0859,
		0x0100, 0x0000, 0x0860,
		0x0010, 0x0000, 0x0861,
		0x0040, 0x0001, 0x0868,
		0x000c, 0x0000, 0x0869,
		0x4100, 0x3000, 0x0870,
		0x0060, 0x0000, 0x0871,
		0x0100, 0x0000, 0x0878,
		0x0000, 0x020a, 0x08b8,
		0x2100, 0x0000, 0x08b9,
		0x0000, 0x002c, 0x08c0,
		0x0300, 0x0000, 0x08c1,
		0x0010, 0x2009, 0x08c2,
		0x0008, 0x0000, 0x08c3,
		0x0000, 0x400a, 0x08d8,
		0x2100, 0x0000, 0x08d9,
		0x0000, 0x002c, 0x08e0,
		0x0300, 0x0000, 0x08e1,
		0x0010, 0x200b, 0x08e2,
		0x0008, 0x0000, 0x08e3,
		0x0000, 0x200a, 0x08f0,
		0x0b00, 0x0000, 0x08f1,
		0x0000, 0x400a, 0x08f8,
		0x2100, 0x0000, 0x08f9,
		0x2000, 0x0000, 0x0928,
		0x0000, 0x0004, 0x0930,
		0x0000, 0x0014, 0x0938,
		0x0000, 0x0024, 0x0940,
		0x0002, 0x0020, 0x0948,
		0x0000, 0x0023, 0x0950,
		0x0000, 0x0023, 0x0958,
		0x0000, 0x0023, 0x0960,
		0x0002, 0x0023, 0x0968,
		0x0000, 0x002f, 0x0970,
		0x0020, 0x0003, 0x0978,
		0x2000, 0x0001, 0x0980,
		0x0000, 0x0000, 0x0988,
		0xb000, 0x4000, 0x09a8,
		0xfe00, 0x005f, 0x09a9,
		0x0000, 0x0000, 0x09aa,
		0x0000, 0x2808, 0x09ab,
		0x0080, 0x0000, 0x09ac,
		0x8000, 0x0000, 0x09b0,
		0x8108, 0x005f, 0x09b1,
		0x0000, 0x0000, 0x09b2,
		0x0000, 0x0008, 0x09b3,
		0x9000, 0x0000, 0x09b8,
		0x8108, 0x005f, 0x09b9,
		0x0000, 0x0000, 0x09ba,
		0x0000, 0x0008, 0x09bb,
		0xa000, 0x4000, 0x09c0,
		0xfe00, 0x005f, 0x09c1,
		0x0000, 0x0000, 0x09c2,
		0x0000, 0x0288, 0x09c3,
		0x8000, 0x0000, 0x09e0,
		0x8108, 0x005f, 0x09e1,
		0x0000, 0x0000, 0x09e2,
		0x0000, 0x0008, 0x09e3,
		0xa000, 0x4000, 0x0a00,
		0xfe00, 0x005f, 0x0a01,
		0x0000, 0x0000, 0x0a02,
		0x0000, 0x2808, 0x0a03,
		0x0080, 0x0000, 0x0a04,
		0x1000, 0x0001, 0x0a08,
		0x0308, 0x005f, 0x0a09,
		0x0000, 0x0000, 0x0a0a,
		0x0000, 0x0008, 0x0a0b,
	]


""" kernel: GEMMOS, ping-phase"""
cfgbit_GEMMOS_ping = [
		0x1000, 0x0001, 0x0010,
		0xa000, 0x4000, 0x0038,
		0x8000, 0x0000, 0x0040,
		0x0000, 0x0001, 0x0048,
		0x1000, 0x0001, 0x0058,
		0xc000, 0x4000, 0x0060,
		0xd000, 0x4000, 0x0068,
		0xa000, 0x4000, 0x0070,
		0xb000, 0x4000, 0x0080,
		0xb000, 0x4000, 0x09a8,
		0x8000, 0x0000, 0x09b0,
		0x9000, 0x0000, 0x09b8,
		0xa000, 0x4000, 0x09c0,
		0x8000, 0x0000, 0x09e0,
		0xa000, 0x4000, 0x0a00,
		0x1000, 0x0001, 0x0a08,
	]

""" kernel: GEMMOS, pong-phase"""

cfgbit_GEMMOS_pong = [
		0x1200, 0x0001, 0x0010,
		0xa010, 0x4000, 0x0038,
		0x8100, 0x0000, 0x0040,
		0x0200, 0x0001, 0x0048,
		0x1200, 0x0001, 0x0058,
		0xc010, 0x4000, 0x0060,
		0xd010, 0x4000, 0x0068,
		0xa010, 0x4000, 0x0070,
		0xb010, 0x4000, 0x0080,
		0xb010, 0x4000, 0x09a8,
		0x8100, 0x0000, 0x09b0,
		0x9100, 0x0000, 0x09b8,
		0xa010, 0x4000, 0x09c0,
		0x8100, 0x0000, 0x09e0,
		0xa010, 0x4000, 0x0a00,
		0x1200, 0x0001, 0x0a08,
	]


async def matmul_0(runtime: DeviceRuntime, arg_0: ndarray, arg_1: ndarray, arg_2: ndarray):
    # runtime.log.info("[ADORA] Starting CGRA call (matmul_0)")
    iptrs, idata = [],[]
    optrs, odata, olen = [],[],[]
    configs, data_ptr = [],[]
    #######################################
    ### Emit GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 2, 128, 4, 4>} : (memref<32x128xbf16>, memref<128x64xbf16>, memref<32x64xbf16>) -> memref<32x64xbf16>
    #######################################
    ptrs_ping, ptrs_pong = [], []
    ### Pingpong DataBlockLoadOp: %10 = ADORA.BlockLoad %arg1 [%arg5, %9] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x12000, 512))
    ptrs_pong.append(DeviceData(0x12000+512, 512))
    ### Pingpong DataBlockLoadOp: %8 = ADORA.BlockLoad %arg1 [%arg5, %arg4] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x10000, 512))
    ptrs_pong.append(DeviceData(0x10000+512, 512))
    ### Pingpong DataBlockLoadOp: %1 = ADORA.BlockLoad %arg0 [%arg3, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x0, 256))
    ptrs_pong.append(DeviceData(0x0+256, 256))
    ### Pingpong DataBlockLoadOp: %18 = ADORA.BlockLoad %arg2 [%arg3, %17] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x16000, 16))
    ptrs_pong.append(DeviceData(0x16000+16, 16))
    ### Pingpong DataBlockLoadOp: %12 = ADORA.BlockLoad %arg1 [%arg5, %11] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x2000, 512))
    ptrs_pong.append(DeviceData(0x2000+512, 512))
    ### Pingpong DataBlockLoadOp: %14 = ADORA.BlockLoad %arg1 [%arg5, %13] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x32000, 512))
    ptrs_pong.append(DeviceData(0x32000+512, 512))
    ### Pingpong DataBlockLoadOp: %24 = ADORA.BlockLoad %arg2 [%arg3, %23] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x18000, 16))
    ptrs_pong.append(DeviceData(0x18000+16, 16))
    ### Pingpong DataBlockLoadOp: %15 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x14000, 16))
    ptrs_pong.append(DeviceData(0x14000+16, 16))
    ### Pingpong DataBlockLoadOp: %3 = ADORA.BlockLoad %arg0 [%2, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x20000, 256))
    ptrs_pong.append(DeviceData(0x20000+256, 256))
    ### Pingpong DataBlockLoadOp: %21 = ADORA.BlockLoad %arg2 [%arg3, %20] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x24000, 16))
    ptrs_pong.append(DeviceData(0x24000+16, 16))
    ### Pingpong DataBlockLoadOp: %5 = ADORA.BlockLoad %arg0 [%4, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x22000, 256))
    ptrs_pong.append(DeviceData(0x22000+256, 256))
    ### Pingpong DataBlockLoadOp: %7 = ADORA.BlockLoad %arg0 [%6, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x30000, 256))
    ptrs_pong.append(DeviceData(0x30000+256, 256))
    ### Pingpong LocalMemAllocOp: %19 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x1a000, 16))
    ptrs_pong.append(DeviceData(0x1a000+16, 16))
    ### Pingpong LocalMemAllocOp: %25 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x34000, 16))
    ptrs_pong.append(DeviceData(0x34000+16, 16))
    ### Pingpong LocalMemAllocOp: %16 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x4000, 16))
    ptrs_pong.append(DeviceData(0x4000+16, 16))
    ### Pingpong LocalMemAllocOp: %22 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x26000, 16))
    ptrs_pong.append(DeviceData(0x26000+16, 16))
    pingpong = False
    stream = runtime.create_stream()
    config_GEMMOS = DeviceConfig(config_values=cfgbit_GEMMOS, iob_en=[0xc2,0xbd,0x3c,0x62], data_ptr=data_ptr)
    config_GEMMOS_ping = DeviceConfig(config_values=cfgbit_GEMMOS_ping, iob_en=[0xc2,0xbd,0x3c,0x62], data_ptr=ptrs_ping)
    config_GEMMOS_pong = DeviceConfig(config_values=cfgbit_GEMMOS_pong, iob_en=[0xc2,0xbd,0x3c,0x62], data_ptr=ptrs_pong)
    await aux_stream_pingpong_init(stream, [config_GEMMOS, config_GEMMOS_ping, config_GEMMOS_pong])

    for int_3 in range(0, 32, 4):
        for int_4 in range(0, 64, 8):

    # for int_3 in range(0, 32, 32):
    #     for int_4 in range(0, 64, 32):
            for int_5 in range(0, 128, 128):
                
                ## %1 = ADORA.BlockLoad %arg0 [%arg3, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_3:int_3+1,int_5:int_5+128])
                iptrs.append(DeviceData(0x0+256 if pingpong else 0x0, 256))

                int_6 = int_3 + 1
                
                ## %3 = ADORA.BlockLoad %arg0 [%2, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_6:int_6+1,int_5:int_5+128])
                iptrs.append(DeviceData(0x20000+256 if pingpong else 0x20000, 256))

                int_7 = int_3 + 2
                
                ## %5 = ADORA.BlockLoad %arg0 [%4, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_7:int_7+1,int_5:int_5+128])
                iptrs.append(DeviceData(0x22000+256 if pingpong else 0x22000, 256))

                int_8 = int_3 + 3
                
                ## %7 = ADORA.BlockLoad %arg0 [%6, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_8:int_8+1,int_5:int_5+128])
                iptrs.append(DeviceData(0x30000+256 if pingpong else 0x30000, 256))

                
                ## %8 = ADORA.BlockLoad %arg1 [%arg5, %arg4] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_5:int_5+128:1,int_4:int_4+8:4])
                iptrs.append(DeviceData(0x10000+512 if pingpong else 0x10000, 512))

                int_9 = int_4 + 1
                
                ## %10 = ADORA.BlockLoad %arg1 [%arg5, %9] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_5:int_5+128:1,int_9:int_9+8:4])
                iptrs.append(DeviceData(0x12000+512 if pingpong else 0x12000, 512))

                int_10 = int_4 + 2
                
                ## %12 = ADORA.BlockLoad %arg1 [%arg5, %11] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_5:int_5+128:1,int_10:int_10+8:4])
                iptrs.append(DeviceData(0x2000+512 if pingpong else 0x2000, 512))

                int_11 = int_4 + 3
                
                ## %14 = ADORA.BlockLoad %arg1 [%arg5, %13] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_5:int_5+128:1,int_11:int_11+8:4])
                iptrs.append(DeviceData(0x32000+512 if pingpong else 0x32000, 512))

                
                ## %15 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_2[int_3:int_3+4:1,int_4:int_4+8:4])
                iptrs.append(DeviceData(0x14000+16 if pingpong else 0x14000, 16))

                
                ## %16 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x4000+16 if pingpong else 0x4000, 16))
                int_12 = int_4 + 1
                
                ## %18 = ADORA.BlockLoad %arg2 [%arg3, %17] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_2[int_3:int_3+4:1,int_12:int_12+8:4])
                iptrs.append(DeviceData(0x16000+16 if pingpong else 0x16000, 16))

                
                ## %19 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x1a000+16 if pingpong else 0x1a000, 16))
                int_13 = int_4 + 2
                
                ## %21 = ADORA.BlockLoad %arg2 [%arg3, %20] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_2[int_3:int_3+4:1,int_13:int_13+8:4])
                iptrs.append(DeviceData(0x24000+16 if pingpong else 0x24000, 16))

                
                ## %22 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x26000+16 if pingpong else 0x26000, 16))
                int_14 = int_4 + 3
                
                ## %24 = ADORA.BlockLoad %arg2 [%arg3, %23] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_2[int_3:int_3+4:1,int_14:int_14+8:4])
                iptrs.append(DeviceData(0x18000+16 if pingpong else 0x18000, 16))

                
                ## %25 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x34000+16 if pingpong else 0x34000, 16))
                
                ### GEMMOS
                data_ptr.append(iptrs)
                config_GEMMOS= DeviceConfig(
                	config_values=cfgbit_GEMMOS,
                	iob_en=[0xc2,0xbd,0x3c,0x62],
                	data_ptr=data_ptr
                )
                configs.append(config_GEMMOS)
                

                
                ## ADORA.BlockStore %16, %arg2 [%arg3, %arg4] : memref<4x2xbf16> -> memref<32x64xbf16> , stride [1, 4] {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4:1,int_4:int_4+8:4])
                optrs.append(DeviceData(0x4000+16 if pingpong else 0x4000, 16))
                olen.append(16)

                int_15 = int_4 + 1
                
                ## ADORA.BlockStore %19, %arg2 [%arg3, %26] : memref<4x2xbf16> -> memref<32x64xbf16> , stride [1, 4] {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4:1,int_15:int_15+8:4])
                optrs.append(DeviceData(0x1a000+16 if pingpong else 0x1a000, 16))
                olen.append(16)

                int_16 = int_4 + 2
                
                ## ADORA.BlockStore %22, %arg2 [%arg3, %27] : memref<4x2xbf16> -> memref<32x64xbf16> , stride [1, 4] {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4:1,int_16:int_16+8:4])
                optrs.append(DeviceData(0x26000+16 if pingpong else 0x26000, 16))
                olen.append(16)

                int_17 = int_4 + 3
                
                ## ADORA.BlockStore %25, %arg2 [%arg3, %28] : memref<4x2xbf16> -> memref<32x64xbf16> , stride [1, 4] {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4:1,int_17:int_17+8:4])
                optrs.append(DeviceData(0x34000+16 if pingpong else 0x34000, 16))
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
    ### End of GemmOp:%0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 2, 128, 4, 4>} : (memref<32x128xbf16>, memref<128x64xbf16>, memref<32x64xbf16>) -> memref<32x64xbf16>
    #######################################

    await stream.synchronize()
