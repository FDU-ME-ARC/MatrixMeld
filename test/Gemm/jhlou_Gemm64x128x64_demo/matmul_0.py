
"""
Copyright (c) 2025 ADORA
All rights reserved.
Automatically generated file for pytest/cocotb based CGRA call function from ADORA.
Generated on: 2025-09-05 12:30:53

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
""" kernel: GEMMIS,  cfgNum: 312"""
cfgbit_GEMMIS = [
		0x9000, 0x0000, 0x0010,
		0xc104, 0x009f, 0x0011,
		0x0000, 0x0000, 0x0012,
		0x0000, 0x0088, 0x0013,
		0xa000, 0x0000, 0x0018,
		0x0104, 0x0080, 0x0019,
		0x0000, 0x0000, 0x001a,
		0x0000, 0x0408, 0x001b,
		0x8000, 0x0000, 0x0028,
		0x0500, 0x0080, 0x0029,
		0x0000, 0x0000, 0x002a,
		0x0000, 0x0008, 0x002b,
		0xc000, 0x0000, 0x0030,
		0x0104, 0x0080, 0x0031,
		0x0000, 0x0000, 0x0032,
		0x0000, 0x2988, 0x0033,
		0x0000, 0x0000, 0x0034,
		0xb000, 0x0000, 0x0038,
		0x0104, 0x0080, 0x0039,
		0x0000, 0x0000, 0x003a,
		0x0000, 0x0488, 0x003b,
		0xa000, 0x0000, 0x0048,
		0x0104, 0x0080, 0x0049,
		0x0000, 0x0000, 0x004a,
		0x0000, 0x0488, 0x004b,
		0x9000, 0x0000, 0x0050,
		0xc104, 0x009f, 0x0051,
		0x0000, 0x0000, 0x0052,
		0x0000, 0x0008, 0x0053,
		0xb000, 0x0000, 0x0060,
		0x0104, 0x0080, 0x0061,
		0x0000, 0x0000, 0x0062,
		0x0000, 0x2b88, 0x0063,
		0x0000, 0x0000, 0x0064,
		0x8000, 0x0000, 0x0070,
		0x0500, 0x0080, 0x0071,
		0x0000, 0x0000, 0x0072,
		0x0000, 0x0008, 0x0073,
		0x0000, 0x0000, 0x0098,
		0x2000, 0x0004, 0x00a0,
		0x0000, 0x000a, 0x00a8,
		0x0000, 0x000a, 0x00b0,
		0x0030, 0x0039, 0x00b8,
		0x0100, 0x0004, 0x00c0,
		0x0000, 0x0008, 0x00c8,
		0x0100, 0x0011, 0x00d0,
		0x0000, 0x0030, 0x00d8,
		0x2000, 0x0002, 0x00e0,
		0x0030, 0x0002, 0x00e8,
		0x0000, 0x0002, 0x00f0,
		0x0000, 0x0002, 0x00f8,
		0x0000, 0x0001, 0x0100,
		0x0000, 0x500a, 0x0120,
		0x0a00, 0x0000, 0x0121,
		0x0000, 0x00f5, 0x0140,
		0x0100, 0x0000, 0x0141,
		0x0010, 0x0043, 0x0142,
		0x0004, 0x0000, 0x0143,
		0x0000, 0x300c, 0x0148,
		0x1100, 0x0000, 0x0149,
		0x0000, 0x400a, 0x0158,
		0x2100, 0x0000, 0x0159,
		0x0000, 0x100a, 0x0160,
		0x1a00, 0x0000, 0x0161,
		0x0000, 0x00f5, 0x0188,
		0x0100, 0x0000, 0x0189,
		0x0010, 0x0043, 0x018a,
		0x0004, 0x0000, 0x018b,
		0x006c, 0x0000, 0x01b1,
		0x0068, 0x0000, 0x01b9,
		0x0008, 0x0000, 0x01c1,
		0x0000, 0x0000, 0x01c8,
		0x0068, 0x0000, 0x01c9,
		0x0000, 0x00c0, 0x01d0,
		0x0008, 0x0000, 0x01d1,
		0x0000, 0x3000, 0x01d8,
		0x0008, 0x0000, 0x01d9,
		0x0000, 0x2000, 0x01e0,
		0x0008, 0x0000, 0x01e1,
		0x8004, 0x0000, 0x01e8,
		0x0080, 0x0000, 0x01e9,
		0x0000, 0x2000, 0x01f0,
		0x0000, 0x0000, 0x01f8,
		0x0002, 0x0000, 0x01f9,
		0x0020, 0x0000, 0x0211,
		0x0000, 0x020c, 0x0238,
		0x2300, 0x0000, 0x0239,
		0x0000, 0x300a, 0x0240,
		0x2300, 0x0000, 0x0241,
		0x0000, 0x050c, 0x0250,
		0x2200, 0x0000, 0x0251,
		0x0000, 0x020a, 0x0258,
		0x2100, 0x0000, 0x0259,
		0x0000, 0x020c, 0x0268,
		0x2200, 0x0000, 0x0269,
		0x0000, 0x700a, 0x0270,
		0x1100, 0x0000, 0x0271,
		0x0010, 0x0000, 0x02b0,
		0x0088, 0x0000, 0x02b9,
		0x0300, 0x0000, 0x02c0,
		0x0068, 0x0000, 0x02c1,
		0x0208, 0x0000, 0x02c8,
		0x0060, 0x0000, 0x02c9,
		0x0004, 0x0000, 0x02d0,
		0x0000, 0x0000, 0x02d1,
		0x0000, 0x3000, 0x02d8,
		0x0060, 0x0000, 0x02d9,
		0x0000, 0x4000, 0x02e0,
		0x0060, 0x0000, 0x02e1,
		0x0004, 0x0000, 0x02e8,
		0x0060, 0x0000, 0x02e9,
		0x0000, 0x3000, 0x02f0,
		0x0080, 0x0000, 0x02f1,
		0x0008, 0x3000, 0x02f8,
		0x0060, 0x0000, 0x02f9,
		0x0000, 0x3000, 0x0300,
		0x0008, 0x0000, 0x0301,
		0x0000, 0x3001, 0x0308,
		0x0002, 0x0000, 0x0309,
		0x0000, 0x3000, 0x0310,
		0x0000, 0x3000, 0x0318,
		0x0000, 0x4000, 0x0320,
		0x0060, 0x0000, 0x0321,
		0x0000, 0x050c, 0x0360,
		0x2200, 0x0000, 0x0361,
		0x0000, 0x040c, 0x0390,
		0x0c00, 0x0000, 0x0391,
		0x0008, 0x0000, 0x03c0,
		0x0000, 0x0100, 0x03c8,
		0x0064, 0x0000, 0x03c9,
		0x0000, 0x2000, 0x03d0,
		0x0061, 0x0000, 0x03d1,
		0x0000, 0x8000, 0x03d8,
		0x0061, 0x0000, 0x03d9,
		0x0000, 0x2000, 0x03e0,
		0x0080, 0x0000, 0x03e1,
		0x0000, 0x1000, 0x03e8,
		0x000c, 0x0000, 0x03e9,
		0x0008, 0x8100, 0x03f0,
		0x0069, 0x0000, 0x03f1,
		0x0000, 0x3000, 0x03f8,
		0x0068, 0x0000, 0x03f9,
		0x0000, 0x3000, 0x0400,
		0x0068, 0x0000, 0x0401,
		0x0000, 0xa000, 0x0408,
		0x0009, 0x0000, 0x0409,
		0x0000, 0x2001, 0x0410,
		0x0000, 0x8000, 0x0418,
		0x0000, 0x0000, 0x0419,
		0x0002, 0x0000, 0x0420,
		0x0000, 0x0000, 0x0421,
		0x0000, 0x0000, 0x0430,
		0x0062, 0x0000, 0x0431,
		0x0000, 0x300a, 0x0448,
		0x1300, 0x0000, 0x0449,
		0x0000, 0x500a, 0x0470,
		0x1300, 0x0000, 0x0471,
		0x0000, 0x500c, 0x0498,
		0x0c00, 0x0000, 0x0499,
		0x0008, 0x0000, 0x04d0,
		0x000c, 0x0000, 0x04d9,
		0x0068, 0x0000, 0x04e1,
		0x0000, 0x0001, 0x04e8,
		0x000c, 0x0000, 0x04e9,
		0x0000, 0x0002, 0x04f0,
		0x0040, 0x0000, 0x04f1,
		0x0300, 0x0000, 0x04f8,
		0x0000, 0x0000, 0x0500,
		0x0060, 0x0000, 0x0501,
		0x0000, 0x0080, 0x0508,
		0x0080, 0x0000, 0x0509,
		0x0000, 0x2000, 0x0510,
		0x0001, 0x0000, 0x0528,
		0x0000, 0x3000, 0x0530,
		0x0060, 0x0000, 0x0531,
		0x0000, 0x40c0, 0x0538,
		0x0000, 0x2000, 0x0540,
		0x0062, 0x0000, 0x0541,
		0x0000, 0x060c, 0x0570,
		0x0b00, 0x0000, 0x0571,
		0x0000, 0x030c, 0x0578,
		0x0b00, 0x0000, 0x0579,
		0x0000, 0x400c, 0x0588,
		0x2200, 0x0000, 0x0589,
		0x0000, 0x200a, 0x05b8,
		0x1a00, 0x0000, 0x05b9,
		0x0008, 0x0000, 0x05e0,
		0x0000, 0x0002, 0x05f0,
		0x0090, 0x0000, 0x05f1,
		0x0200, 0x3000, 0x05f8,
		0x0004, 0x0000, 0x05f9,
		0x0200, 0x3002, 0x0600,
		0x0024, 0x0000, 0x0601,
		0x0000, 0x3000, 0x0608,
		0x0042, 0x0000, 0x0609,
		0x8000, 0x3000, 0x0610,
		0x0000, 0x4000, 0x0618,
		0x0070, 0x0000, 0x0619,
		0x0008, 0x0000, 0x0621,
		0x0008, 0x0000, 0x0629,
		0x0008, 0x0000, 0x0631,
		0x0008, 0x0000, 0x0639,
		0x0000, 0x0000, 0x0640,
		0x000c, 0x0000, 0x0641,
		0x0000, 0x0001, 0x0648,
		0x0000, 0x0000, 0x0649,
		0x0000, 0x0000, 0x0650,
		0x0062, 0x0000, 0x0651,
		0x0000, 0x300a, 0x0678,
		0x0c00, 0x0000, 0x0679,
		0x0000, 0x020c, 0x0680,
		0x0c00, 0x0000, 0x0681,
		0x0000, 0x500c, 0x0688,
		0x0c00, 0x0000, 0x0689,
		0x0000, 0x020c, 0x0690,
		0x1c00, 0x0000, 0x0691,
		0x0000, 0x500a, 0x0698,
		0x2100, 0x0000, 0x0699,
		0x0000, 0x060c, 0x06d0,
		0x0c00, 0x0000, 0x06d1,
		0x0008, 0x0000, 0x06f0,
		0x0000, 0x8000, 0x0700,
		0x0000, 0x0000, 0x0701,
		0x0002, 0x0000, 0x0708,
		0x0002, 0x0000, 0x0710,
		0x000c, 0x0000, 0x0711,
		0x0000, 0x0000, 0x0718,
		0x000e, 0x0000, 0x0719,
		0x4001, 0x0000, 0x0720,
		0x0008, 0x1000, 0x0728,
		0x0062, 0x0000, 0x0729,
		0x8000, 0x0000, 0x0760,
		0x0002, 0x0000, 0x0761,
		0x0000, 0x010a, 0x0780,
		0x1300, 0x0000, 0x0781,
		0x0000, 0x030c, 0x07a0,
		0x0c00, 0x0000, 0x07a1,
		0x0000, 0xa00c, 0x07a8,
		0x2100, 0x0000, 0x07a9,
		0x0000, 0x700a, 0x07b0,
		0x1b00, 0x0000, 0x07b1,
		0x0000, 0x700a, 0x07e8,
		0x1900, 0x0000, 0x07e9,
		0x0000, 0x0000, 0x0800,
		0x0100, 0x0000, 0x0808,
		0x0010, 0x0000, 0x0811,
		0x4000, 0x0000, 0x0818,
		0x0000, 0x0000, 0x0819,
		0x0000, 0x0000, 0x0820,
		0x0004, 0x0000, 0x0821,
		0x0000, 0x0100, 0x0828,
		0x0069, 0x0000, 0x0829,
		0x4000, 0x3000, 0x0830,
		0x0028, 0x0000, 0x0831,
		0x0604, 0x2000, 0x0838,
		0x0002, 0x0000, 0x0839,
		0x0000, 0x3000, 0x0840,
		0x0000, 0x3000, 0x0848,
		0x0000, 0x4000, 0x0850,
		0x0400, 0x0000, 0x0870,
		0x0002, 0x0000, 0x0871,
		0x0000, 0x00f5, 0x0888,
		0x0400, 0x0000, 0x0889,
		0x0010, 0x0043, 0x088a,
		0x0004, 0x0000, 0x088b,
		0x0000, 0x00f5, 0x08a0,
		0x0100, 0x0000, 0x08a1,
		0x0010, 0x0045, 0x08a2,
		0x0004, 0x0000, 0x08a3,
		0x0000, 0x040a, 0x08a8,
		0x1300, 0x0000, 0x08a9,
		0x0000, 0x020a, 0x08b8,
		0x1100, 0x0000, 0x08b9,
		0x0000, 0x0000, 0x0918,
		0x0000, 0x002c, 0x0920,
		0x0000, 0x0021, 0x0928,
		0x0020, 0x0000, 0x0930,
		0x0300, 0x0000, 0x0938,
		0x0300, 0x0000, 0x0940,
		0x0000, 0x0000, 0x0948,
		0x0000, 0x0000, 0x0960,
		0x0000, 0x0000, 0x0980,
		0x9000, 0x0000, 0x09a0,
		0x0500, 0x0080, 0x09a1,
		0x0000, 0x0000, 0x09a2,
		0x0000, 0x0008, 0x09a3,
		0x8000, 0x0000, 0x09b0,
		0x0500, 0x0080, 0x09b1,
		0x0000, 0x0000, 0x09b2,
		0x0000, 0x0008, 0x09b3,
		0xb000, 0x0000, 0x09c0,
		0x0104, 0x0080, 0x09c1,
		0x0000, 0x0000, 0x09c2,
		0x0000, 0x2a88, 0x09c3,
		0x0000, 0x0000, 0x09c4,
		0xc000, 0x0000, 0x09c8,
		0x0104, 0x0080, 0x09c9,
		0x0000, 0x0000, 0x09ca,
		0x0000, 0x2c08, 0x09cb,
		0x0000, 0x0000, 0x09cc,
		0xa000, 0x0000, 0x09d0,
		0xc104, 0x009f, 0x09d1,
		0x0000, 0x0000, 0x09d2,
		0x0000, 0x0008, 0x09d3,
		0x9000, 0x0000, 0x09e8,
		0x0104, 0x0080, 0x09e9,
		0x0000, 0x0000, 0x09ea,
		0x0000, 0x0388, 0x09eb,
		0x8000, 0x0000, 0x0a08,
		0xc104, 0x009f, 0x0a09,
		0x0000, 0x0000, 0x0a0a,
		0x0000, 0x0008, 0x0a0b,
	]


""" kernel: GEMMIS, ping-phase"""
cfgbit_GEMMIS_ping = [
		0x9000, 0x0000, 0x0010,
		0xa000, 0x0000, 0x0018,
		0x8000, 0x0000, 0x0028,
		0xc000, 0x0000, 0x0030,
		0xb000, 0x0000, 0x0038,
		0xa000, 0x0000, 0x0048,
		0x9000, 0x0000, 0x0050,
		0xb000, 0x0000, 0x0060,
		0x8000, 0x0000, 0x0070,
		0x9000, 0x0000, 0x09a0,
		0x8000, 0x0000, 0x09b0,
		0xb000, 0x0000, 0x09c0,
		0xc000, 0x0000, 0x09c8,
		0xa000, 0x0000, 0x09d0,
		0x9000, 0x0000, 0x09e8,
		0x8000, 0x0000, 0x0a08,
	]

""" kernel: GEMMIS, pong-phase"""

cfgbit_GEMMIS_pong = [
		0x9080, 0x0000, 0x0010,
		0xa200, 0x0000, 0x0018,
		0x8020, 0x0000, 0x0028,
		0xc200, 0x0000, 0x0030,
		0xb200, 0x0000, 0x0038,
		0xa200, 0x0000, 0x0048,
		0x9080, 0x0000, 0x0050,
		0xb200, 0x0000, 0x0060,
		0x8020, 0x0000, 0x0070,
		0x9020, 0x0000, 0x09a0,
		0x8020, 0x0000, 0x09b0,
		0xb200, 0x0000, 0x09c0,
		0xc200, 0x0000, 0x09c8,
		0xa080, 0x0000, 0x09d0,
		0x9200, 0x0000, 0x09e8,
		0x8080, 0x0000, 0x0a08,
	]


async def matmul_0(runtime: DeviceRuntime, arg_0: ndarray, arg_1: ndarray, arg_2: ndarray):
    # runtime.log.info("[ADORA] Starting CGRA call (matmul_0)")
    iptrs, idata = [],[]
    optrs, odata, olen = [],[],[]
    configs, data_ptr = [],[]
    #######################################
    ### Emit GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 4, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    #######################################
    ptrs_ping, ptrs_pong = [], []
    ### Pingpong DataBlockLoadOp: %8 = ADORA.BlockLoad %arg1 [%arg3, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x12000, 128))
    ptrs_pong.append(DeviceData(0x12000+128, 128))
    ### Pingpong DataBlockLoadOp: %24 = ADORA.BlockLoad %arg2 [%23, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "14", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x32000, 512))
    ptrs_pong.append(DeviceData(0x32000+512, 512))
    ### Pingpong DataBlockLoadOp: %12 = ADORA.BlockLoad %arg1 [%11, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "6", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x24000, 128))
    ptrs_pong.append(DeviceData(0x24000+128, 128))
    ### Pingpong DataBlockLoadOp: %3 = ADORA.BlockLoad %arg0 [%2, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "1", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x20000, 32))
    ptrs_pong.append(DeviceData(0x20000+32, 32))
    ### Pingpong DataBlockLoadOp: %18 = ADORA.BlockLoad %arg2 [%17, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "10", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x4000, 512))
    ptrs_pong.append(DeviceData(0x4000+512, 512))
    ### Pingpong DataBlockLoadOp: %1 = ADORA.BlockLoad %arg0 [%arg4, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "0", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x0, 32))
    ptrs_pong.append(DeviceData(0x0+32, 32))
    ### Pingpong DataBlockLoadOp: %21 = ADORA.BlockLoad %arg2 [%20, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "12", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x6000, 512))
    ptrs_pong.append(DeviceData(0x6000+512, 512))
    ### Pingpong DataBlockLoadOp: %14 = ADORA.BlockLoad %arg1 [%13, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "7", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x30000, 128))
    ptrs_pong.append(DeviceData(0x30000+128, 128))
    ### Pingpong DataBlockLoadOp: %10 = ADORA.BlockLoad %arg1 [%9, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "5", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x2000, 128))
    ptrs_pong.append(DeviceData(0x2000+128, 128))
    ### Pingpong DataBlockLoadOp: %5 = ADORA.BlockLoad %arg0 [%4, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "2", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x10000, 32))
    ptrs_pong.append(DeviceData(0x10000+32, 32))
    ### Pingpong DataBlockLoadOp: %7 = ADORA.BlockLoad %arg0 [%6, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "3", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x22000, 32))
    ptrs_pong.append(DeviceData(0x22000+32, 32))
    ### Pingpong DataBlockLoadOp: %15 = ADORA.BlockLoad %arg2 [%arg4, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "8", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x14000, 512))
    ptrs_pong.append(DeviceData(0x14000+512, 512))
    ### Pingpong LocalMemAllocOp: %16 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x8000, 512))
    ptrs_pong.append(DeviceData(0x8000+512, 512))
    ### Pingpong LocalMemAllocOp: %22 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x16000, 512))
    ptrs_pong.append(DeviceData(0x16000+512, 512))
    ### Pingpong LocalMemAllocOp: %19 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x26000, 512))
    ptrs_pong.append(DeviceData(0x26000+512, 512))
    ### Pingpong LocalMemAllocOp: %25 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x28000, 512))
    ptrs_pong.append(DeviceData(0x28000+512, 512))
    pingpong = False
    stream = runtime.create_stream()
    config_GEMMIS = DeviceConfig(config_values=cfgbit_GEMMIS, iob_en=[0x76,0x2b,0xea,0x44], data_ptr=data_ptr)
    config_GEMMIS_ping = DeviceConfig(config_values=cfgbit_GEMMIS_ping, iob_en=[0x76,0x2b,0xea,0x44], data_ptr=ptrs_ping)
    config_GEMMIS_pong = DeviceConfig(config_values=cfgbit_GEMMIS_pong, iob_en=[0x76,0x2b,0xea,0x44], data_ptr=ptrs_pong)
    await aux_stream_pingpong_init(stream, [config_GEMMIS, config_GEMMIS_ping, config_GEMMIS_pong])

    for int_3 in range(0, 128, 128):
        for int_4 in range(0, 64, 4):
            for int_5 in range(0, 64, 64):
                
                ## %1 = ADORA.BlockLoad %arg0 [%arg4, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "0", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_0[int_4:int_4+16:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x0+32 if pingpong else 0x0, 32))

                int_6 = int_4 + 1
                
                ## %3 = ADORA.BlockLoad %arg0 [%2, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "1", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_0[int_6:int_6+16:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x20000+32 if pingpong else 0x20000, 32))

                int_7 = int_4 + 2
                
                ## %5 = ADORA.BlockLoad %arg0 [%4, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "2", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_0[int_7:int_7+16:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x10000+32 if pingpong else 0x10000, 32))

                int_8 = int_4 + 3
                
                ## %7 = ADORA.BlockLoad %arg0 [%6, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "3", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_0[int_8:int_8+16:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x22000+32 if pingpong else 0x22000, 32))

                
                ## %8 = ADORA.BlockLoad %arg1 [%arg3, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_1[int_3:int_3+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x12000+128 if pingpong else 0x12000, 128))

                int_9 = int_3 + 1
                
                ## %10 = ADORA.BlockLoad %arg1 [%9, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "5", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_1[int_9:int_9+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x2000+128 if pingpong else 0x2000, 128))

                int_10 = int_3 + 2
                
                ## %12 = ADORA.BlockLoad %arg1 [%11, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "6", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_1[int_10:int_10+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x24000+128 if pingpong else 0x24000, 128))

                int_11 = int_3 + 3
                
                ## %14 = ADORA.BlockLoad %arg1 [%13, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "7", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_1[int_11:int_11+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x30000+128 if pingpong else 0x30000, 128))

                
                ## %15 = ADORA.BlockLoad %arg2 [%arg4, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "8", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_2[int_4:int_4+16:4,int_5:int_5+64:1])
                iptrs.append(DeviceData(0x14000+512 if pingpong else 0x14000, 512))

                
                ## %16 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x8000+512 if pingpong else 0x8000, 512))
                int_12 = int_4 + 1
                
                ## %18 = ADORA.BlockLoad %arg2 [%17, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "10", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_2[int_12:int_12+16:4,int_5:int_5+64:1])
                iptrs.append(DeviceData(0x4000+512 if pingpong else 0x4000, 512))

                
                ## %19 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x26000+512 if pingpong else 0x26000, 512))
                int_13 = int_4 + 2
                
                ## %21 = ADORA.BlockLoad %arg2 [%20, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "12", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_2[int_13:int_13+16:4,int_5:int_5+64:1])
                iptrs.append(DeviceData(0x6000+512 if pingpong else 0x6000, 512))

                
                ## %22 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x16000+512 if pingpong else 0x16000, 512))
                int_14 = int_4 + 3
                
                ## %24 = ADORA.BlockLoad %arg2 [%23, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "14", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_2[int_14:int_14+16:4,int_5:int_5+64:1])
                iptrs.append(DeviceData(0x32000+512 if pingpong else 0x32000, 512))

                
                ## %25 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x28000+512 if pingpong else 0x28000, 512))
                
                ### GEMMIS
                data_ptr.append(iptrs)
                config_GEMMIS= DeviceConfig(
                	config_values=cfgbit_GEMMIS,
                	iob_en=[0x76,0x2b,0xea,0x44],
                	data_ptr=data_ptr
                )
                configs.append(config_GEMMIS)
                

                
                ## ADORA.BlockStore %16, %arg2 [%arg4, %arg5] : memref<4x64xbf16> -> memref<64x64xbf16> , stride [4, 1] {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
                odata.append(arg_2[int_4:int_4+16:4,int_5:int_5+64:1])
                optrs.append(DeviceData(0x8000+512 if pingpong else 0x8000, 512))
                olen.append(512)

                int_15 = int_4 + 1
                
                ## ADORA.BlockStore %19, %arg2 [%26, %arg5] : memref<4x64xbf16> -> memref<64x64xbf16> , stride [4, 1] {ADORAGemm, Id = "11", KernelName = "GEMMIS", Pingpong}
                odata.append(arg_2[int_15:int_15+16:4,int_5:int_5+64:1])
                optrs.append(DeviceData(0x26000+512 if pingpong else 0x26000, 512))
                olen.append(512)

                int_16 = int_4 + 2
                
                ## ADORA.BlockStore %22, %arg2 [%27, %arg5] : memref<4x64xbf16> -> memref<64x64xbf16> , stride [4, 1] {ADORAGemm, Id = "13", KernelName = "GEMMIS", Pingpong}
                odata.append(arg_2[int_16:int_16+16:4,int_5:int_5+64:1])
                optrs.append(DeviceData(0x16000+512 if pingpong else 0x16000, 512))
                olen.append(512)

                int_17 = int_4 + 3
                
                ## ADORA.BlockStore %25, %arg2 [%28, %arg5] : memref<4x64xbf16> -> memref<64x64xbf16> , stride [4, 1] {ADORAGemm, Id = "15", KernelName = "GEMMIS", Pingpong}
                odata.append(arg_2[int_17:int_17+16:4,int_5:int_5+64:1])
                optrs.append(DeviceData(0x28000+512 if pingpong else 0x28000, 512))
                olen.append(512)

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
    ### End of GemmOp:%0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 4, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    #######################################
    runtime.log.info("[ADORA] waiting for sync")
    await stream.synchronize()
