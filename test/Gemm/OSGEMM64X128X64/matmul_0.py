
"""
Copyright (c) 2025 ADORA
All rights reserved.
Automatically generated file for pytest/cocotb based CGRA call function from ADORA.
Generated on: 2025-09-06 20:36:31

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
""" kernel: GEMMOS,  cfgNum: 340"""
cfgbit_GEMMOS = [
		0x9000, 0x0000, 0x0008,
		0x8108, 0x005f, 0x0009,
		0x0000, 0x0000, 0x000a,
		0x0000, 0x0008, 0x000b,
		0xb000, 0x4000, 0x0028,
		0xfe00, 0x005f, 0x0029,
		0x0000, 0x0000, 0x002a,
		0x0000, 0x2808, 0x002b,
		0x0080, 0x0000, 0x002c,
		0xa000, 0x4000, 0x0030,
		0xfe00, 0x005f, 0x0031,
		0x0000, 0x0000, 0x0032,
		0x0000, 0x0308, 0x0033,
		0x8000, 0x0000, 0x0040,
		0x8108, 0x005f, 0x0041,
		0x0000, 0x0000, 0x0042,
		0x0000, 0x0008, 0x0043,
		0x8000, 0x0000, 0x0050,
		0x8108, 0x005f, 0x0051,
		0x0000, 0x0000, 0x0052,
		0x0000, 0x0008, 0x0053,
		0x1000, 0x0001, 0x0058,
		0x0308, 0x005f, 0x0059,
		0x0000, 0x0000, 0x005a,
		0x0000, 0x0008, 0x005b,
		0xa000, 0x4000, 0x0060,
		0xfe00, 0x005f, 0x0061,
		0x0000, 0x0000, 0x0062,
		0x0000, 0x2788, 0x0063,
		0x0000, 0x0000, 0x0064,
		0x0000, 0x0000, 0x0098,
		0x0000, 0x0008, 0x00a0,
		0x0100, 0x0000, 0x00a8,
		0x0003, 0x0012, 0x00b8,
		0x0000, 0x0002, 0x00c0,
		0x0000, 0x0032, 0x00c8,
		0x0000, 0x0002, 0x00d0,
		0x0100, 0x0032, 0x00d8,
		0x0000, 0x0000, 0x00e0,
		0x0130, 0x0000, 0x00e8,
		0x0000, 0x002c, 0x0120,
		0x0300, 0x0000, 0x0121,
		0x0010, 0x2009, 0x0122,
		0x0008, 0x0000, 0x0123,
		0x0000, 0x020a, 0x0130,
		0x1100, 0x0000, 0x0131,
		0x0000, 0x002c, 0x0138,
		0x0300, 0x0000, 0x0139,
		0x0010, 0x2009, 0x013a,
		0x0008, 0x0000, 0x013b,
		0x0000, 0x010a, 0x0160,
		0x2100, 0x0000, 0x0161,
		0x0000, 0x002c, 0x0168,
		0x0300, 0x0000, 0x0169,
		0x0010, 0x2007, 0x016a,
		0x0008, 0x0000, 0x016b,
		0x0000, 0x020a, 0x0170,
		0x1900, 0x0000, 0x0171,
		0x0000, 0x002c, 0x0178,
		0x0300, 0x0000, 0x0179,
		0x0010, 0x2008, 0x017a,
		0x0008, 0x0000, 0x017b,
		0x0100, 0x0080, 0x01a8,
		0x0060, 0x0000, 0x01a9,
		0x0000, 0x0000, 0x01b1,
		0x0000, 0x0000, 0x01c0,
		0x0000, 0x0002, 0x01c8,
		0x0000, 0x0000, 0x01c9,
		0x0008, 0x0000, 0x01d1,
		0x0068, 0x0000, 0x01d9,
		0x0000, 0x0001, 0x01e0,
		0x0060, 0x0000, 0x01e1,
		0x0000, 0x00c0, 0x01e8,
		0x000c, 0x0000, 0x01e9,
		0x0004, 0x0000, 0x01f0,
		0x0068, 0x0000, 0x01f1,
		0x0000, 0x2000, 0x01f8,
		0x0082, 0x0000, 0x01f9,
		0x0000, 0x0000, 0x0200,
		0x0000, 0x020a, 0x0228,
		0x2200, 0x0000, 0x0229,
		0x0000, 0x500c, 0x0250,
		0x0b00, 0x0000, 0x0251,
		0x0000, 0x12f2, 0x0268,
		0x0a42, 0x0009, 0x0269,
		0x0010, 0x004e, 0x026a,
		0x0004, 0x0000, 0x026b,
		0x0008, 0x0000, 0x02b8,
		0x0070, 0x0000, 0x02b9,
		0x0068, 0x0000, 0x02c1,
		0x0008, 0x0000, 0x02c9,
		0x0000, 0x0001, 0x02d0,
		0x0010, 0x0000, 0x02d1,
		0x0200, 0x00c0, 0x02d8,
		0x0000, 0x3000, 0x02e0,
		0x0000, 0x4000, 0x02e8,
		0x0060, 0x0000, 0x02e9,
		0x0060, 0x0000, 0x02f1,
		0x0010, 0x0000, 0x02f8,
		0x0000, 0x0000, 0x02f9,
		0x4000, 0x3000, 0x0300,
		0x0060, 0x0000, 0x0301,
		0x0000, 0xa000, 0x0308,
		0x0000, 0x0000, 0x0309,
		0x0000, 0x100a, 0x0358,
		0x0a00, 0x0000, 0x0359,
		0x0000, 0x002c, 0x0360,
		0x0300, 0x0000, 0x0361,
		0x0010, 0x200c, 0x0362,
		0x0008, 0x0000, 0x0363,
		0x0000, 0x002c, 0x0378,
		0x0300, 0x0000, 0x0379,
		0x0010, 0x2009, 0x037a,
		0x0008, 0x0000, 0x037b,
		0x0000, 0x500c, 0x0388,
		0x1900, 0x0000, 0x0389,
		0x0000, 0x0000, 0x03c8,
		0x0062, 0x0000, 0x03c9,
		0x000c, 0x0000, 0x03d1,
		0x0000, 0x0001, 0x03d8,
		0x0000, 0x8600, 0x03e0,
		0x0000, 0x0000, 0x03e1,
		0x0000, 0x0000, 0x03e8,
		0x0080, 0x0000, 0x03e9,
		0x0000, 0x4000, 0x03f0,
		0x0000, 0x0002, 0x03f8,
		0x0002, 0x0000, 0x03f9,
		0x0100, 0x0000, 0x0400,
		0x0060, 0x0000, 0x0401,
		0x0400, 0x0000, 0x0410,
		0x0060, 0x0000, 0x0411,
		0x0000, 0x21f2, 0x0460,
		0x8c32, 0x0006, 0x0461,
		0x0010, 0x0050, 0x0462,
		0x0004, 0x0000, 0x0463,
		0x0000, 0x000a, 0x0480,
		0x0c00, 0x0000, 0x0481,
		0x0000, 0x0000, 0x04d8,
		0x0062, 0x0000, 0x04d9,
		0x2000, 0x0040, 0x04e8,
		0x0002, 0x0000, 0x04f0,
		0x0080, 0x0000, 0x04f1,
		0x0000, 0x3000, 0x04f8,
		0x0060, 0x0000, 0x04f9,
		0x0000, 0xb040, 0x0500,
		0x0000, 0x0000, 0x0501,
		0x0000, 0x30c0, 0x0508,
		0x0002, 0x0000, 0x0509,
		0x0002, 0x2000, 0x0510,
		0x0060, 0x0000, 0x0511,
		0x0000, 0x0000, 0x0520,
		0x0062, 0x0000, 0x0521,
		0x0000, 0x012c, 0x0568,
		0x0200, 0x0000, 0x0569,
		0x0010, 0x200b, 0x056a,
		0x0008, 0x0000, 0x056b,
		0x0000, 0x100a, 0x0570,
		0x2300, 0x0000, 0x0571,
		0x0000, 0x012c, 0x0580,
		0x0200, 0x0000, 0x0581,
		0x0010, 0x2009, 0x0582,
		0x0008, 0x0000, 0x0583,
		0x0000, 0x000a, 0x0588,
		0x1a00, 0x0000, 0x0589,
		0x0000, 0x002c, 0x05a0,
		0x0400, 0x0000, 0x05a1,
		0x0010, 0x200d, 0x05a2,
		0x0008, 0x0000, 0x05a3,
		0x0000, 0x0000, 0x05e8,
		0x000e, 0x0000, 0x05e9,
		0x0008, 0x0000, 0x05f1,
		0x0200, 0x8000, 0x05f8,
		0x0009, 0x0000, 0x05f9,
		0x0004, 0x4080, 0x0600,
		0x0008, 0x0000, 0x0601,
		0x8000, 0x3000, 0x0608,
		0x0008, 0x0000, 0x0609,
		0x0400, 0x4000, 0x0610,
		0x0088, 0x0000, 0x0611,
		0x0000, 0xb000, 0x0618,
		0x0009, 0x0000, 0x0619,
		0x0000, 0x3000, 0x0620,
		0x006a, 0x0000, 0x0621,
		0x0000, 0x3000, 0x0628,
		0x0008, 0x0000, 0x0629,
		0x4000, 0x2000, 0x0630,
		0x000e, 0x0000, 0x0631,
		0x0088, 0x0000, 0x0639,
		0x4000, 0x1000, 0x0640,
		0x0000, 0x200a, 0x0680,
		0x1a00, 0x0000, 0x0681,
		0x0000, 0x002c, 0x0688,
		0x0300, 0x0000, 0x0689,
		0x0010, 0x200a, 0x068a,
		0x0008, 0x0000, 0x068b,
		0x0000, 0x22f2, 0x0690,
		0x1942, 0x0009, 0x0691,
		0x0010, 0x0051, 0x0692,
		0x0004, 0x0000, 0x0693,
		0x0000, 0xa00c, 0x0698,
		0x1b00, 0x0000, 0x0699,
		0x0000, 0x500a, 0x06b8,
		0x2100, 0x0000, 0x06b9,
		0x0000, 0x200a, 0x06c8,
		0x2100, 0x0000, 0x06c9,
		0x0000, 0x0000, 0x06f8,
		0x0012, 0x0000, 0x06f9,
		0x0008, 0x0000, 0x0701,
		0x0000, 0x0000, 0x0708,
		0x004c, 0x0000, 0x0709,
		0x0000, 0x0000, 0x0710,
		0x0008, 0x0000, 0x0711,
		0x0000, 0x0000, 0x0718,
		0x0090, 0x0000, 0x0719,
		0x0410, 0x0000, 0x0720,
		0x0061, 0x0000, 0x0721,
		0x0000, 0x1000, 0x0728,
		0x0010, 0x0000, 0x0729,
		0x4000, 0x0000, 0x0730,
		0x0062, 0x0000, 0x0731,
		0x0080, 0x0000, 0x0739,
		0x0000, 0x3000, 0x0740,
		0x000e, 0x0000, 0x0741,
		0x0004, 0x3041, 0x0748,
		0x000c, 0x0000, 0x0749,
		0x4000, 0x3200, 0x0750,
		0x0008, 0x4000, 0x0758,
		0x0000, 0x002c, 0x0798,
		0x0400, 0x0000, 0x0799,
		0x0010, 0x200b, 0x079a,
		0x0008, 0x0000, 0x079b,
		0x0000, 0x052c, 0x07a0,
		0x0400, 0x0000, 0x07a1,
		0x0010, 0x200c, 0x07a2,
		0x0008, 0x0000, 0x07a3,
		0x0000, 0x002c, 0x07b0,
		0x0300, 0x0000, 0x07b1,
		0x0010, 0x200c, 0x07b2,
		0x0008, 0x0000, 0x07b3,
		0x0000, 0x002c, 0x07b8,
		0x0100, 0x0000, 0x07b9,
		0x0010, 0x200c, 0x07ba,
		0x0008, 0x0000, 0x07bb,
		0x0000, 0x500c, 0x07c8,
		0x2200, 0x0000, 0x07c9,
		0x0000, 0x13f2, 0x07d0,
		0x8c33, 0x0006, 0x07d1,
		0x0010, 0x0052, 0x07d2,
		0x0004, 0x0000, 0x07d3,
		0x0000, 0x022c, 0x07d8,
		0x0100, 0x0000, 0x07d9,
		0x0010, 0x200d, 0x07da,
		0x0008, 0x0000, 0x07db,
		0x0000, 0x002c, 0x07e0,
		0x0300, 0x0000, 0x07e1,
		0x0010, 0x200b, 0x07e2,
		0x0008, 0x0000, 0x07e3,
		0x0000, 0x0000, 0x0808,
		0x0002, 0x0000, 0x0809,
		0x000c, 0x0000, 0x0819,
		0x0000, 0x0001, 0x0820,
		0x0010, 0x0000, 0x0821,
		0x0001, 0x0001, 0x0828,
		0x006a, 0x0000, 0x0829,
		0x4000, 0xc080, 0x0830,
		0x0005, 0x0000, 0x0831,
		0x0200, 0xc000, 0x0838,
		0x0001, 0x0000, 0x0839,
		0x0000, 0x1000, 0x0840,
		0x000e, 0x0000, 0x0841,
		0x0000, 0x0000, 0x0848,
		0x0008, 0x0000, 0x0849,
		0x0000, 0x0000, 0x0850,
		0x000a, 0x0000, 0x0851,
		0x2004, 0x0000, 0x0858,
		0x0008, 0x0000, 0x0859,
		0x4001, 0x4000, 0x0860,
		0x0100, 0x8100, 0x0868,
		0x0001, 0x0000, 0x0869,
		0x0000, 0x4000, 0x0870,
		0x0000, 0x030a, 0x08a8,
		0x0c00, 0x0000, 0x08a9,
		0x0000, 0x400a, 0x08b0,
		0x0a00, 0x0000, 0x08b1,
		0x0000, 0x100a, 0x08b8,
		0x2100, 0x0000, 0x08b9,
		0x0000, 0x030a, 0x08c8,
		0x1300, 0x0000, 0x08c9,
		0x0000, 0x400a, 0x08e8,
		0x1100, 0x0000, 0x08e9,
		0x0000, 0x0004, 0x0918,
		0x0000, 0x0000, 0x0930,
		0x0301, 0x0004, 0x0938,
		0x0000, 0x0009, 0x0940,
		0x0000, 0x001c, 0x0948,
		0x0020, 0x0009, 0x0950,
		0x0000, 0x0030, 0x0958,
		0x0000, 0x0020, 0x0960,
		0x0300, 0x0008, 0x0968,
		0x0000, 0x000c, 0x0970,
		0x0000, 0x0003, 0x0978,
		0x0000, 0x0005, 0x0980,
		0x2000, 0x0001, 0x0998,
		0x0308, 0x005f, 0x0999,
		0x0000, 0x0000, 0x099a,
		0x0000, 0x0008, 0x099b,
		0x1000, 0x0001, 0x09b8,
		0x0308, 0x005f, 0x09b9,
		0x0000, 0x0000, 0x09ba,
		0x0000, 0x0008, 0x09bb,
		0xb000, 0x4000, 0x09c0,
		0xfe00, 0x005f, 0x09c1,
		0x0000, 0x0000, 0x09c2,
		0x0000, 0x2888, 0x09c3,
		0x0000, 0x0000, 0x09c4,
		0x8000, 0x0000, 0x09c8,
		0x8108, 0x005f, 0x09c9,
		0x0000, 0x0000, 0x09ca,
		0x0000, 0x0008, 0x09cb,
		0xb000, 0x4000, 0x09d8,
		0xfe00, 0x005f, 0x09d9,
		0x0000, 0x0000, 0x09da,
		0x0000, 0x0008, 0x09db,
		0xa000, 0x4000, 0x09e8,
		0xfe00, 0x005f, 0x09e9,
		0x0000, 0x0000, 0x09ea,
		0x0000, 0x0188, 0x09eb,
		0xc000, 0x4000, 0x09f0,
		0xfe00, 0x005f, 0x09f1,
		0x0000, 0x0000, 0x09f2,
		0x0000, 0x2888, 0x09f3,
		0x0000, 0x0000, 0x09f4,
		0x0000, 0x0001, 0x0a00,
		0x0308, 0x005f, 0x0a01,
		0x0000, 0x0000, 0x0a02,
		0x0000, 0x0008, 0x0a03,
		0x9000, 0x4000, 0x0a08,
		0xfe00, 0x005f, 0x0a09,
		0x0000, 0x0000, 0x0a0a,
		0x0000, 0x0308, 0x0a0b,
	]


""" kernel: GEMMOS, ping-phase"""
cfgbit_GEMMOS_ping = [
		0x9000, 0x0000, 0x0008,
		0xb000, 0x4000, 0x0028,
		0xa000, 0x4000, 0x0030,
		0x8000, 0x0000, 0x0040,
		0x8000, 0x0000, 0x0050,
		0x1000, 0x0001, 0x0058,
		0xa000, 0x4000, 0x0060,
		0x2000, 0x0001, 0x0998,
		0x1000, 0x0001, 0x09b8,
		0xb000, 0x4000, 0x09c0,
		0x8000, 0x0000, 0x09c8,
		0xb000, 0x4000, 0x09d8,
		0xa000, 0x4000, 0x09e8,
		0xc000, 0x4000, 0x09f0,
		0x0000, 0x0001, 0x0a00,
		0x9000, 0x4000, 0x0a08,
	]

""" kernel: GEMMOS, pong-phase"""

cfgbit_GEMMOS_pong = [
		0x9100, 0x0000, 0x0008,
		0xb010, 0x4000, 0x0028,
		0xa010, 0x4000, 0x0030,
		0x8100, 0x0000, 0x0040,
		0x8100, 0x0000, 0x0050,
		0x1200, 0x0001, 0x0058,
		0xa010, 0x4000, 0x0060,
		0x2200, 0x0001, 0x0998,
		0x1200, 0x0001, 0x09b8,
		0xb010, 0x4000, 0x09c0,
		0x8100, 0x0000, 0x09c8,
		0xb010, 0x4000, 0x09d8,
		0xa010, 0x4000, 0x09e8,
		0xc010, 0x4000, 0x09f0,
		0x0200, 0x0001, 0x0a00,
		0x9010, 0x4000, 0x0a08,
	]


async def matmul_0(runtime: DeviceRuntime, arg_0: ndarray, arg_1: ndarray, arg_2: ndarray):
    # runtime.log.info("[ADORA] Starting CGRA call (matmul_0)")
    iptrs, idata = [],[]
    optrs, odata, olen = [],[],[]
    configs, data_ptr = [],[]
    #######################################
    ### Emit GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 2, 128, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    #######################################
    ptrs_ping, ptrs_pong = [], []
    ### Pingpong DataBlockLoadOp: %10 = ADORA.BlockLoad %arg1 [%arg5, %9] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x12000, 512))
    ptrs_pong.append(DeviceData(0x12000+512, 512))
    ### Pingpong DataBlockLoadOp: %8 = ADORA.BlockLoad %arg1 [%arg5, %arg4] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x30000, 512))
    ptrs_pong.append(DeviceData(0x30000+512, 512))
    ### Pingpong DataBlockLoadOp: %18 = ADORA.BlockLoad %arg2 [%arg3, %17] : memref<64x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x34000, 16))
    ptrs_pong.append(DeviceData(0x34000+16, 16))
    ### Pingpong DataBlockLoadOp: %1 = ADORA.BlockLoad %arg0 [%arg3, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x0, 256))
    ptrs_pong.append(DeviceData(0x0+256, 256))
    ### Pingpong DataBlockLoadOp: %21 = ADORA.BlockLoad %arg2 [%arg3, %20] : memref<64x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x36000, 16))
    ptrs_pong.append(DeviceData(0x36000+16, 16))
    ### Pingpong DataBlockLoadOp: %7 = ADORA.BlockLoad %arg0 [%6, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x20000, 256))
    ptrs_pong.append(DeviceData(0x20000+256, 256))
    ### Pingpong DataBlockLoadOp: %5 = ADORA.BlockLoad %arg0 [%4, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x10000, 256))
    ptrs_pong.append(DeviceData(0x10000+256, 256))
    ### Pingpong DataBlockLoadOp: %3 = ADORA.BlockLoad %arg0 [%2, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x2000, 256))
    ptrs_pong.append(DeviceData(0x2000+256, 256))
    ### Pingpong DataBlockLoadOp: %14 = ADORA.BlockLoad %arg1 [%arg5, %13] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x24000, 512))
    ptrs_pong.append(DeviceData(0x24000+512, 512))
    ### Pingpong DataBlockLoadOp: %15 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<64x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x32000, 16))
    ptrs_pong.append(DeviceData(0x32000+16, 16))
    ### Pingpong DataBlockLoadOp: %24 = ADORA.BlockLoad %arg2 [%arg3, %23] : memref<64x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x4000, 16))
    ptrs_pong.append(DeviceData(0x4000+16, 16))
    ### Pingpong DataBlockLoadOp: %12 = ADORA.BlockLoad %arg1 [%arg5, %11] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x22000, 512))
    ptrs_pong.append(DeviceData(0x22000+512, 512))
    ### Pingpong LocalMemAllocOp: %22 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x26000, 16))
    ptrs_pong.append(DeviceData(0x26000+16, 16))
    ### Pingpong LocalMemAllocOp: %16 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x38000, 16))
    ptrs_pong.append(DeviceData(0x38000+16, 16))
    ### Pingpong LocalMemAllocOp: %25 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x6000, 16))
    ptrs_pong.append(DeviceData(0x6000+16, 16))
    ### Pingpong LocalMemAllocOp: %19 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
    ptrs_ping.append(DeviceData(0x14000, 16))
    ptrs_pong.append(DeviceData(0x14000+16, 16))
    pingpong = False
    stream = runtime.create_stream(enable_prior_heap=True)
    config_GEMMOS = DeviceConfig(config_values=cfgbit_GEMMOS, iob_en=[0xb1,0x0e,0x71,0x6d], data_ptr=data_ptr)
    config_GEMMOS_ping = DeviceConfig(config_values=cfgbit_GEMMOS_ping, iob_en=[0xb1,0x0e,0x71,0x6d], data_ptr=ptrs_ping)
    config_GEMMOS_pong = DeviceConfig(config_values=cfgbit_GEMMOS_pong, iob_en=[0xb1,0x0e,0x71,0x6d], data_ptr=ptrs_pong)
    await aux_stream_pingpong_init(stream, [config_GEMMOS, config_GEMMOS_ping, config_GEMMOS_pong])

    for int_3 in range(0, 64, 4):
        for int_4 in range(0, 64, 8):
            for int_5 in range(0, 128, 128):
                
                ## %1 = ADORA.BlockLoad %arg0 [%arg3, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_3:int_3+1,int_5:int_5+128])
                iptrs.append(DeviceData(0x0+256 if pingpong else 0x0, 256))

                int_6 = int_3 + 1
                
                ## %3 = ADORA.BlockLoad %arg0 [%2, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_6:int_6+1,int_5:int_5+128])
                iptrs.append(DeviceData(0x2000+256 if pingpong else 0x2000, 256))

                int_7 = int_3 + 2
                
                ## %5 = ADORA.BlockLoad %arg0 [%4, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_7:int_7+1,int_5:int_5+128])
                iptrs.append(DeviceData(0x10000+256 if pingpong else 0x10000, 256))

                int_8 = int_3 + 3
                
                ## %7 = ADORA.BlockLoad %arg0 [%6, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_0[int_8:int_8+1,int_5:int_5+128])
                iptrs.append(DeviceData(0x20000+256 if pingpong else 0x20000, 256))

                
                ## %8 = ADORA.BlockLoad %arg1 [%arg5, %arg4] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_5:int_5+128:1,int_4:int_4+8:4])
                iptrs.append(DeviceData(0x30000+512 if pingpong else 0x30000, 512))

                int_9 = int_4 + 1
                
                ## %10 = ADORA.BlockLoad %arg1 [%arg5, %9] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_5:int_5+128:1,int_9:int_9+8:4])
                iptrs.append(DeviceData(0x12000+512 if pingpong else 0x12000, 512))

                int_10 = int_4 + 2
                
                ## %12 = ADORA.BlockLoad %arg1 [%arg5, %11] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_5:int_5+128:1,int_10:int_10+8:4])
                iptrs.append(DeviceData(0x22000+512 if pingpong else 0x22000, 512))

                int_11 = int_4 + 3
                
                ## %14 = ADORA.BlockLoad %arg1 [%arg5, %13] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_1[int_5:int_5+128:1,int_11:int_11+8:4])
                iptrs.append(DeviceData(0x24000+512 if pingpong else 0x24000, 512))

                
                ## %15 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<64x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_2[int_3:int_3+4:1,int_4:int_4+8:4])
                iptrs.append(DeviceData(0x32000+16 if pingpong else 0x32000, 16))

                
                ## %16 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x38000+16 if pingpong else 0x38000, 16))
                int_12 = int_4 + 1
                
                ## %18 = ADORA.BlockLoad %arg2 [%arg3, %17] : memref<64x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_2[int_3:int_3+4:1,int_12:int_12+8:4])
                iptrs.append(DeviceData(0x34000+16 if pingpong else 0x34000, 16))

                
                ## %19 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x14000+16 if pingpong else 0x14000, 16))
                int_13 = int_4 + 2
                
                ## %21 = ADORA.BlockLoad %arg2 [%arg3, %20] : memref<64x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_2[int_3:int_3+4:1,int_13:int_13+8:4])
                iptrs.append(DeviceData(0x36000+16 if pingpong else 0x36000, 16))

                
                ## %22 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x26000+16 if pingpong else 0x26000, 16))
                int_14 = int_4 + 3
                
                ## %24 = ADORA.BlockLoad %arg2 [%arg3, %23] : memref<64x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
                idata.append(arg_2[int_3:int_3+4:1,int_14:int_14+8:4])
                iptrs.append(DeviceData(0x4000+16 if pingpong else 0x4000, 16))

                
                ## %25 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
                data_ptr.append(DeviceData(0x6000+16 if pingpong else 0x6000, 16))
                
                ### GEMMOS
                data_ptr.append(iptrs)
                config_GEMMOS= DeviceConfig(
                	config_values=cfgbit_GEMMOS,
                	iob_en=[0xb1,0x0e,0x71,0x6d],
                	data_ptr=data_ptr
                )
                configs.append(config_GEMMOS)
                

                
                ## ADORA.BlockStore %16, %arg2 [%arg3, %arg4] : memref<4x2xbf16> -> memref<64x64xbf16> , stride [1, 4] {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4:1,int_4:int_4+8:4])
                optrs.append(DeviceData(0x38000+16 if pingpong else 0x38000, 16))
                olen.append(16)

                int_15 = int_4 + 1
                
                ## ADORA.BlockStore %19, %arg2 [%arg3, %26] : memref<4x2xbf16> -> memref<64x64xbf16> , stride [1, 4] {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4:1,int_15:int_15+8:4])
                optrs.append(DeviceData(0x14000+16 if pingpong else 0x14000, 16))
                olen.append(16)

                int_16 = int_4 + 2
                
                ## ADORA.BlockStore %22, %arg2 [%arg3, %27] : memref<4x2xbf16> -> memref<64x64xbf16> , stride [1, 4] {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4:1,int_16:int_16+8:4])
                optrs.append(DeviceData(0x26000+16 if pingpong else 0x26000, 16))
                olen.append(16)

                int_17 = int_4 + 3
                
                ## ADORA.BlockStore %25, %arg2 [%arg3, %28] : memref<4x2xbf16> -> memref<64x64xbf16> , stride [1, 4] {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
                odata.append(arg_2[int_3:int_3+4:1,int_17:int_17+8:4])
                optrs.append(DeviceData(0x6000+16 if pingpong else 0x6000, 16))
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
    ### End of GemmOp:%0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 2, 128, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    #######################################

    await stream.synchronize()
