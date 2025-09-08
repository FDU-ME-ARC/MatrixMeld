
"""
Copyright (c) 2025 ADORA
All rights reserved.
Automatically generated file for pytest/cocotb based CGRA call function from ADORA.
Generated on: 2025-09-06 16:17:47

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
""" kernel: GEMMWS,  cfgNum: 304"""
cfgbit_GEMMWS = [
		0x9000, 0x0000, 0x0020,
		0x0500, 0x0080, 0x0021,
		0x0000, 0x0000, 0x0022,
		0x0000, 0x0008, 0x0023,
		0x0000, 0x0002, 0x0040,
		0x0504, 0x009f, 0x0041,
		0x0000, 0x0000, 0x0042,
		0x0000, 0x0008, 0x0043,
		0xc000, 0x0000, 0x0048,
		0xc104, 0x009f, 0x0049,
		0x0000, 0x0000, 0x004a,
		0x0000, 0x2a88, 0x004b,
		0x0080, 0x0000, 0x004c,
		0x0000, 0x0002, 0x0050,
		0x0504, 0x009f, 0x0051,
		0x0000, 0x0000, 0x0052,
		0x0000, 0x0008, 0x0053,
		0xa000, 0x0000, 0x0058,
		0x0500, 0x0080, 0x0059,
		0x0000, 0x0000, 0x005a,
		0x0000, 0x0008, 0x005b,
		0x9000, 0x0000, 0x0060,
		0x0500, 0x0080, 0x0061,
		0x0000, 0x0000, 0x0062,
		0x0000, 0x0008, 0x0063,
		0xb000, 0x0000, 0x0070,
		0xc104, 0x009f, 0x0071,
		0x0000, 0x0000, 0x0072,
		0x0000, 0x0208, 0x0073,
		0x0000, 0x0004, 0x00a8,
		0x2200, 0x0030, 0x00b0,
		0x2000, 0x0006, 0x00b8,
		0x0000, 0x0022, 0x00c0,
		0x0000, 0x0030, 0x00c8,
		0x0000, 0x0002, 0x00d0,
		0x0003, 0x0001, 0x00d8,
		0x1000, 0x0001, 0x00e0,
		0x0100, 0x0000, 0x00e8,
		0x0000, 0x0038, 0x00f0,
		0x0100, 0x0000, 0x00f8,
		0x0000, 0x00f5, 0x0128,
		0x0200, 0x0000, 0x0129,
		0x0010, 0x0043, 0x012a,
		0x0004, 0x0000, 0x012b,
		0x0000, 0x040a, 0x0130,
		0x1a00, 0x0000, 0x0131,
		0x0000, 0x040a, 0x0138,
		0x0a00, 0x0000, 0x0139,
		0x0000, 0x050a, 0x0148,
		0x1a00, 0x0000, 0x0149,
		0x0000, 0x040a, 0x0158,
		0x1200, 0x0000, 0x0159,
		0x0000, 0x400a, 0x0160,
		0x0a00, 0x0000, 0x0161,
		0x0000, 0x00f5, 0x0168,
		0x0200, 0x0000, 0x0169,
		0x0010, 0x0043, 0x016a,
		0x0004, 0x0000, 0x016b,
		0x0000, 0x060a, 0x0170,
		0x1900, 0x0000, 0x0171,
		0x0000, 0x00f5, 0x0180,
		0x0100, 0x0000, 0x0181,
		0x0010, 0x0044, 0x0182,
		0x0004, 0x0000, 0x0183,
		0x0020, 0x0000, 0x01b1,
		0x0400, 0x0000, 0x01b8,
		0x0000, 0x0000, 0x01b9,
		0x0000, 0x0080, 0x01c0,
		0x0008, 0x0000, 0x01c1,
		0x0000, 0x00c0, 0x01c8,
		0x0008, 0x0000, 0x01c9,
		0x0000, 0x3000, 0x01d0,
		0x0024, 0x0000, 0x01d1,
		0x0000, 0x20c1, 0x01d8,
		0x0004, 0x0000, 0x01d9,
		0x0000, 0x00c0, 0x01e0,
		0x0040, 0x0000, 0x01e1,
		0x0000, 0x3000, 0x01e8,
		0x0000, 0x0000, 0x01e9,
		0x8000, 0x3000, 0x01f0,
		0x0020, 0x0000, 0x01f1,
		0x0400, 0x0000, 0x01f8,
		0x0080, 0x0000, 0x01f9,
		0x0000, 0x3100, 0x0200,
		0x0060, 0x0000, 0x0201,
		0x0000, 0x0000, 0x0208,
		0x0020, 0x0000, 0x0209,
		0x0000, 0x030a, 0x0240,
		0x1a00, 0x0000, 0x0241,
		0x0000, 0x030c, 0x0248,
		0x1a00, 0x0000, 0x0249,
		0x0000, 0x000c, 0x0250,
		0x1300, 0x0000, 0x0251,
		0x0000, 0x040c, 0x0258,
		0x1a00, 0x0000, 0x0259,
		0x0000, 0x010c, 0x0260,
		0x0a00, 0x0000, 0x0261,
		0x0000, 0xa00c, 0x0270,
		0x2300, 0x0000, 0x0271,
		0x0000, 0x040a, 0x0278,
		0x0900, 0x0000, 0x0279,
		0x0000, 0x020a, 0x0280,
		0x1300, 0x0000, 0x0281,
		0x000c, 0x0000, 0x02c1,
		0x0000, 0x0000, 0x02c8,
		0x0005, 0x0000, 0x02c9,
		0x0000, 0x0002, 0x02d0,
		0x0000, 0x0000, 0x02d1,
		0x0300, 0x0000, 0x02d8,
		0x0004, 0x0000, 0x02d9,
		0x0000, 0x0000, 0x02e0,
		0x0060, 0x0000, 0x02e1,
		0x0080, 0x0000, 0x02e9,
		0x0000, 0x3000, 0x02f0,
		0x0000, 0x0000, 0x02f1,
		0x0100, 0x3001, 0x02f8,
		0x0004, 0x0000, 0x0300,
		0x000c, 0x0000, 0x0301,
		0x0300, 0x3000, 0x0308,
		0x0021, 0x0000, 0x0309,
		0x0000, 0x2000, 0x0310,
		0x0060, 0x0000, 0x0319,
		0x0000, 0x200c, 0x0348,
		0x2300, 0x0000, 0x0349,
		0x0000, 0x000c, 0x0358,
		0x0b00, 0x0000, 0x0359,
		0x0000, 0x030c, 0x0370,
		0x1400, 0x0000, 0x0371,
		0x0000, 0x060c, 0x0378,
		0x1c00, 0x0000, 0x0379,
		0x0000, 0x000c, 0x0380,
		0x0c00, 0x0000, 0x0381,
		0x0000, 0x030a, 0x0388,
		0x1400, 0x0000, 0x0389,
		0x0010, 0x0000, 0x03c9,
		0x0200, 0x0000, 0x03d0,
		0x0004, 0x0000, 0x03d8,
		0x0300, 0x2000, 0x03e0,
		0x0000, 0x0000, 0x03e8,
		0x008e, 0x0000, 0x03e9,
		0x0000, 0x3000, 0x03f0,
		0x0068, 0x0000, 0x03f1,
		0x0000, 0x3000, 0x03f8,
		0x0068, 0x0000, 0x03f9,
		0x0002, 0x3000, 0x0400,
		0x0000, 0x0000, 0x0401,
		0x0001, 0x0000, 0x0408,
		0x0001, 0x0000, 0x0410,
		0x0002, 0x3080, 0x0418,
		0x0002, 0x0000, 0x0419,
		0x0000, 0x4100, 0x0420,
		0x0000, 0x2000, 0x0428,
		0x0060, 0x0000, 0x0429,
		0x0000, 0x060c, 0x0498,
		0x1a00, 0x0000, 0x0499,
		0x0000, 0x040a, 0x04a0,
		0x1300, 0x0000, 0x04a1,
		0x0000, 0x0000, 0x04d8,
		0x0002, 0x0000, 0x04d9,
		0x0000, 0x0000, 0x04f0,
		0x0002, 0x0000, 0x04f1,
		0x0000, 0x0080, 0x04f8,
		0x0002, 0x0000, 0x04f9,
		0x0060, 0x0000, 0x0501,
		0x0000, 0x0080, 0x0508,
		0x0004, 0x0000, 0x0509,
		0x0000, 0x8000, 0x0510,
		0x0069, 0x0000, 0x0511,
		0x0000, 0x3000, 0x0518,
		0x0008, 0x0000, 0x0519,
		0x0000, 0x3000, 0x0520,
		0x0300, 0x0000, 0x0528,
		0x0002, 0x0000, 0x0529,
		0x0000, 0x0000, 0x0530,
		0x0002, 0x0000, 0x0531,
		0x0060, 0x0000, 0x0539,
		0x0000, 0x500c, 0x0578,
		0x1a00, 0x0000, 0x0579,
		0x0000, 0x030c, 0x0588,
		0x2200, 0x0000, 0x0589,
		0x0000, 0x050c, 0x05a8,
		0x0b00, 0x0000, 0x05a9,
		0x0000, 0x0000, 0x05e8,
		0x0002, 0x0000, 0x05e9,
		0x0010, 0x0000, 0x05f9,
		0x0400, 0x0001, 0x0600,
		0x0000, 0x0000, 0x0601,
		0x0000, 0x0000, 0x0608,
		0x0002, 0x0000, 0x0609,
		0x0000, 0x0000, 0x0610,
		0x0008, 0x0000, 0x0618,
		0x0060, 0x0000, 0x0621,
		0x0300, 0x0000, 0x0630,
		0x0000, 0x0000, 0x0638,
		0x0002, 0x0000, 0x0639,
		0x0000, 0x0000, 0x0640,
		0x0002, 0x0000, 0x0641,
		0x0060, 0x0000, 0x0649,
		0x0000, 0x050a, 0x0688,
		0x0c00, 0x0000, 0x0689,
		0x0000, 0x000c, 0x0690,
		0x1300, 0x0000, 0x0691,
		0x0000, 0x0000, 0x06f8,
		0x0002, 0x0000, 0x06f9,
		0x0090, 0x0000, 0x0701,
		0x0000, 0x3000, 0x0708,
		0x0051, 0x0000, 0x0709,
		0x0000, 0x3000, 0x0710,
		0x000a, 0x0000, 0x0711,
		0x0201, 0x3000, 0x0718,
		0x0062, 0x0000, 0x0719,
		0x0000, 0x4000, 0x0720,
		0x0000, 0x0000, 0x0721,
		0x0000, 0x0000, 0x0728,
		0x0001, 0x0000, 0x0729,
		0x000c, 0x0000, 0x0731,
		0x4000, 0x0000, 0x0738,
		0x0000, 0x0100, 0x0740,
		0x0002, 0x0000, 0x0741,
		0x0000, 0x3000, 0x0748,
		0x0062, 0x0000, 0x0749,
		0x0000, 0x4000, 0x0750,
		0x0000, 0x0000, 0x0751,
		0x0000, 0x0000, 0x0758,
		0x0000, 0x500c, 0x07c0,
		0x1100, 0x0000, 0x07c1,
		0x0000, 0x060a, 0x07d8,
		0x1300, 0x0000, 0x07d9,
		0x0000, 0x0000, 0x0808,
		0x0000, 0x0000, 0x0809,
		0x0000, 0x0180, 0x0810,
		0x0000, 0x0000, 0x0811,
		0x0000, 0x2002, 0x0818,
		0x0004, 0x0000, 0x0819,
		0x0000, 0x0001, 0x0820,
		0x0002, 0x0000, 0x0821,
		0x0000, 0x8000, 0x0828,
		0x0060, 0x0000, 0x0829,
		0x0000, 0x0000, 0x0830,
		0x0002, 0x0000, 0x0831,
		0x0020, 0x0000, 0x0849,
		0x0000, 0x8000, 0x0850,
		0x0011, 0x0000, 0x0851,
		0x0000, 0x4000, 0x0858,
		0x0069, 0x0000, 0x0859,
		0x0200, 0x0000, 0x0860,
		0x0002, 0x0000, 0x0861,
		0x0000, 0x030a, 0x0890,
		0x1200, 0x0000, 0x0891,
		0x0000, 0x00f5, 0x0898,
		0x0400, 0x0000, 0x0899,
		0x0010, 0x0043, 0x089a,
		0x0004, 0x0000, 0x089b,
		0x0000, 0x050a, 0x08a0,
		0x0c00, 0x0000, 0x08a1,
		0x0000, 0x040a, 0x08a8,
		0x0c00, 0x0000, 0x08a9,
		0x0001, 0x0000, 0x0928,
		0x0001, 0x0005, 0x0930,
		0x0301, 0x0003, 0x0938,
		0x0000, 0x0001, 0x0940,
		0x2000, 0x0000, 0x0958,
		0x0000, 0x0004, 0x0960,
		0x0300, 0x0004, 0x0968,
		0x0000, 0x0000, 0x0970,
		0xa000, 0x0000, 0x09b0,
		0xc104, 0x009f, 0x09b1,
		0x0000, 0x0000, 0x09b2,
		0x0000, 0x0488, 0x09b3,
		0x9000, 0x0000, 0x09b8,
		0x0500, 0x0080, 0x09b9,
		0x0000, 0x0000, 0x09ba,
		0x0000, 0x0008, 0x09bb,
		0xb000, 0x0000, 0x09c0,
		0xc104, 0x009f, 0x09c1,
		0x0000, 0x0000, 0x09c2,
		0x0000, 0x2a08, 0x09c3,
		0x0000, 0x0000, 0x09c4,
		0x0000, 0x0002, 0x09c8,
		0x0504, 0x009f, 0x09c9,
		0x0000, 0x0000, 0x09ca,
		0x0000, 0x0008, 0x09cb,
		0xc000, 0x0000, 0x09d8,
		0xc104, 0x009f, 0x09d9,
		0x0000, 0x0000, 0x09da,
		0x0000, 0x2a88, 0x09db,
		0x0080, 0x0000, 0x09dc,
		0x0000, 0x0002, 0x09e0,
		0x0504, 0x009f, 0x09e1,
		0x0000, 0x0000, 0x09e2,
		0x0000, 0x0008, 0x09e3,
		0x9000, 0x0000, 0x09e8,
		0xc104, 0x009f, 0x09e9,
		0x0000, 0x0000, 0x09ea,
		0x0000, 0x0488, 0x09eb,
		0xb000, 0x0000, 0x09f0,
		0xc104, 0x009f, 0x09f1,
		0x0000, 0x0000, 0x09f2,
		0x0000, 0x2a88, 0x09f3,
		0x0000, 0x0000, 0x09f4,
		0xa000, 0x0000, 0x09f8,
		0xc104, 0x009f, 0x09f9,
		0x0000, 0x0000, 0x09fa,
		0x0000, 0x0508, 0x09fb,
	]


""" kernel: GEMMWS, ping-phase"""
cfgbit_GEMMWS_ping = [
		0x9000, 0x0000, 0x0020,
		0x0000, 0x0002, 0x0040,
		0xc000, 0x0000, 0x0048,
		0x0000, 0x0002, 0x0050,
		0xa000, 0x0000, 0x0058,
		0x9000, 0x0000, 0x0060,
		0xb000, 0x0000, 0x0070,
		0xa000, 0x0000, 0x09b0,
		0x9000, 0x0000, 0x09b8,
		0xb000, 0x0000, 0x09c0,
		0x0000, 0x0002, 0x09c8,
		0xc000, 0x0000, 0x09d8,
		0x0000, 0x0002, 0x09e0,
		0x9000, 0x0000, 0x09e8,
		0xb000, 0x0000, 0x09f0,
		0xa000, 0x0000, 0x09f8,
	]

""" kernel: GEMMWS, pong-phase"""

cfgbit_GEMMWS_pong = [
		0x9020, 0x0000, 0x0020,
		0x0200, 0x0002, 0x0040,
		0xc080, 0x0000, 0x0048,
		0x0200, 0x0002, 0x0050,
		0xa020, 0x0000, 0x0058,
		0x9020, 0x0000, 0x0060,
		0xb080, 0x0000, 0x0070,
		0xa080, 0x0000, 0x09b0,
		0x9020, 0x0000, 0x09b8,
		0xb080, 0x0000, 0x09c0,
		0x0200, 0x0002, 0x09c8,
		0xc080, 0x0000, 0x09d8,
		0x0200, 0x0002, 0x09e0,
		0x9080, 0x0000, 0x09e8,
		0xb080, 0x0000, 0x09f0,
		0xa080, 0x0000, 0x09f8,
	]


async def matmul_0(runtime: DeviceRuntime, arg_0: ndarray, arg_1: ndarray, arg_2: ndarray):
    # runtime.log.info("[ADORA] Starting CGRA call (matmul_0)")
    iptrs, idata = [],[]
    optrs, odata, olen = [],[],[]
    configs, data_ptr = [],[]
    #######################################
    ### Emit GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "WeightStationary", tile_size = array<i64: 4, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    #######################################
    ptrs_ping, ptrs_pong = [], []
    ### Pingpong DataBlockLoadOp: %1 = ADORA.BlockLoad %arg0 [%arg5, %arg4] : memref<64x128xbf16> -> memref<64x4xbf16> , stride [1, 4] {ADORAGemm, Id = "0", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x0, 512))
    ptrs_pong.append(DeviceData(0x0+512, 512))
    ### Pingpong DataBlockLoadOp: %3 = ADORA.BlockLoad %arg0 [%arg5, %2] : memref<64x128xbf16> -> memref<64x4xbf16> , stride [1, 4] {ADORAGemm, Id = "1", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x20000, 512))
    ptrs_pong.append(DeviceData(0x20000+512, 512))
    ### Pingpong DataBlockLoadOp: %10 = ADORA.BlockLoad %arg1 [%9, %arg3] : memref<128x64xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "5", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x22000, 32))
    ptrs_pong.append(DeviceData(0x22000+32, 32))
    ### Pingpong DataBlockLoadOp: %7 = ADORA.BlockLoad %arg0 [%arg5, %6] : memref<64x128xbf16> -> memref<64x4xbf16> , stride [1, 4] {ADORAGemm, Id = "3", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x30000, 512))
    ptrs_pong.append(DeviceData(0x30000+512, 512))
    ### Pingpong DataBlockLoadOp: %5 = ADORA.BlockLoad %arg0 [%arg5, %4] : memref<64x128xbf16> -> memref<64x4xbf16> , stride [1, 4] {ADORAGemm, Id = "2", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x10000, 512))
    ptrs_pong.append(DeviceData(0x10000+512, 512))
    ### Pingpong DataBlockLoadOp: %14 = ADORA.BlockLoad %arg1 [%13, %arg3] : memref<128x64xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "7", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x14000, 32))
    ptrs_pong.append(DeviceData(0x14000+32, 32))
    ### Pingpong DataBlockLoadOp: %12 = ADORA.BlockLoad %arg1 [%11, %arg3] : memref<128x64xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "6", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x12000, 32))
    ptrs_pong.append(DeviceData(0x12000+32, 32))
    ### Pingpong DataBlockLoadOp: %24 = ADORA.BlockLoad %arg2 [%arg5, %23] : memref<64x64xbf16> -> memref<64x1xbf16>  {ADORAGemm, Id = "14", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x16000, 128))
    ptrs_pong.append(DeviceData(0x16000+128, 128))
    ### Pingpong DataBlockLoadOp: %15 = ADORA.BlockLoad %arg2 [%arg5, %arg3] : memref<64x64xbf16> -> memref<64x1xbf16>  {ADORAGemm, Id = "8", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x24000, 128))
    ptrs_pong.append(DeviceData(0x24000+128, 128))
    ### Pingpong DataBlockLoadOp: %8 = ADORA.BlockLoad %arg1 [%arg4, %arg3] : memref<128x64xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "4", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x2000, 32))
    ptrs_pong.append(DeviceData(0x2000+32, 32))
    ### Pingpong DataBlockLoadOp: %21 = ADORA.BlockLoad %arg2 [%arg5, %20] : memref<64x64xbf16> -> memref<64x1xbf16>  {ADORAGemm, Id = "12", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x34000, 128))
    ptrs_pong.append(DeviceData(0x34000+128, 128))
    ### Pingpong DataBlockLoadOp: %18 = ADORA.BlockLoad %arg2 [%arg5, %17] : memref<64x64xbf16> -> memref<64x1xbf16>  {ADORAGemm, Id = "10", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x32000, 128))
    ptrs_pong.append(DeviceData(0x32000+128, 128))
    ### Pingpong LocalMemAllocOp: %19 = ADORA.LocalMemAlloc memref<64x1xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x36000, 128))
    ptrs_pong.append(DeviceData(0x36000+128, 128))
    ### Pingpong LocalMemAllocOp: %25 = ADORA.LocalMemAlloc memref<64x1xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x18000, 128))
    ptrs_pong.append(DeviceData(0x18000+128, 128))
    ### Pingpong LocalMemAllocOp: %16 = ADORA.LocalMemAlloc memref<64x1xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x26000, 128))
    ptrs_pong.append(DeviceData(0x26000+128, 128))
    ### Pingpong LocalMemAllocOp: %22 = ADORA.LocalMemAlloc memref<64x1xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMWS", Pingpong}
    ptrs_ping.append(DeviceData(0x38000, 128))
    ptrs_pong.append(DeviceData(0x38000+128, 128))
    pingpong = False
    stream = runtime.create_stream(enable_prior_heap = False)
    config_GEMMWS = DeviceConfig(config_values=cfgbit_GEMMWS, iob_en=[0x88,0x2f,0x78,0x1f], data_ptr=data_ptr)
    config_GEMMWS_ping = DeviceConfig(config_values=cfgbit_GEMMWS_ping, iob_en=[0x88,0x2f,0x78,0x1f], data_ptr=ptrs_ping)
    config_GEMMWS_pong = DeviceConfig(config_values=cfgbit_GEMMWS_pong, iob_en=[0x88,0x2f,0x78,0x1f], data_ptr=ptrs_pong)
    await aux_stream_pingpong_init(stream, [config_GEMMWS, config_GEMMWS_ping, config_GEMMWS_pong])

    for int_3 in range(0, 64, 4):
        for int_4 in range(0, 128, 16):
    # for int_3 in range(0, 64, 64):
    #     for int_4 in range(0, 128, 16):
            for int_5 in range(0, 64, 64):
                
                ## %1 = ADORA.BlockLoad %arg0 [%arg5, %arg4] : memref<64x128xbf16> -> memref<64x4xbf16> , stride [1, 4] {ADORAGemm, Id = "0", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_0[int_5:int_5+64:1,int_4:int_4+16:4])
                iptrs.append(DeviceData(0x0+512 if pingpong else 0x0, 512))

                int_6 = int_4 + 1
                
                ## %3 = ADORA.BlockLoad %arg0 [%arg5, %2] : memref<64x128xbf16> -> memref<64x4xbf16> , stride [1, 4] {ADORAGemm, Id = "1", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_0[int_5:int_5+64:1,int_6:int_6+16:4])
                iptrs.append(DeviceData(0x20000+512 if pingpong else 0x20000, 512))

                int_7 = int_4 + 2
                
                ## %5 = ADORA.BlockLoad %arg0 [%arg5, %4] : memref<64x128xbf16> -> memref<64x4xbf16> , stride [1, 4] {ADORAGemm, Id = "2", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_0[int_5:int_5+64:1,int_7:int_7+16:4])
                iptrs.append(DeviceData(0x10000+512 if pingpong else 0x10000, 512))

                int_8 = int_4 + 3
                
                ## %7 = ADORA.BlockLoad %arg0 [%arg5, %6] : memref<64x128xbf16> -> memref<64x4xbf16> , stride [1, 4] {ADORAGemm, Id = "3", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_0[int_5:int_5+64:1,int_8:int_8+16:4])
                iptrs.append(DeviceData(0x30000+512 if pingpong else 0x30000, 512))

                
                ## %8 = ADORA.BlockLoad %arg1 [%arg4, %arg3] : memref<128x64xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "4", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_1[int_4:int_4+16:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x2000+32 if pingpong else 0x2000, 32))

                int_9 = int_4 + 1
                
                ## %10 = ADORA.BlockLoad %arg1 [%9, %arg3] : memref<128x64xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "5", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_1[int_9:int_9+16:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x22000+32 if pingpong else 0x22000, 32))

                int_10 = int_4 + 2
                
                ## %12 = ADORA.BlockLoad %arg1 [%11, %arg3] : memref<128x64xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "6", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_1[int_10:int_10+16:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x12000+32 if pingpong else 0x12000, 32))

                int_11 = int_4 + 3
                
                ## %14 = ADORA.BlockLoad %arg1 [%13, %arg3] : memref<128x64xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "7", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_1[int_11:int_11+16:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x14000+32 if pingpong else 0x14000, 32))

                
                ## %15 = ADORA.BlockLoad %arg2 [%arg5, %arg3] : memref<64x64xbf16> -> memref<64x1xbf16>  {ADORAGemm, Id = "8", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_2[int_5:int_5+64,int_3:int_3+1])
                iptrs.append(DeviceData(0x24000+128 if pingpong else 0x24000, 128))

                
                ## %16 = ADORA.LocalMemAlloc memref<64x1xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMWS", Pingpong}
                data_ptr.append(DeviceData(0x26000+128 if pingpong else 0x26000, 128))
                int_12 = int_3 + 1
                
                ## %18 = ADORA.BlockLoad %arg2 [%arg5, %17] : memref<64x64xbf16> -> memref<64x1xbf16>  {ADORAGemm, Id = "10", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_2[int_5:int_5+64,int_12:int_12+1])
                iptrs.append(DeviceData(0x32000+128 if pingpong else 0x32000, 128))

                
                ## %19 = ADORA.LocalMemAlloc memref<64x1xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMWS", Pingpong}
                data_ptr.append(DeviceData(0x36000+128 if pingpong else 0x36000, 128))
                int_13 = int_3 + 2
                
                ## %21 = ADORA.BlockLoad %arg2 [%arg5, %20] : memref<64x64xbf16> -> memref<64x1xbf16>  {ADORAGemm, Id = "12", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_2[int_5:int_5+64,int_13:int_13+1])
                iptrs.append(DeviceData(0x34000+128 if pingpong else 0x34000, 128))

                
                ## %22 = ADORA.LocalMemAlloc memref<64x1xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMWS", Pingpong}
                data_ptr.append(DeviceData(0x38000+128 if pingpong else 0x38000, 128))
                int_14 = int_3 + 3
                
                ## %24 = ADORA.BlockLoad %arg2 [%arg5, %23] : memref<64x64xbf16> -> memref<64x1xbf16>  {ADORAGemm, Id = "14", KernelName = "GEMMWS", Pingpong}
                idata.append(arg_2[int_5:int_5+64,int_14:int_14+1])
                iptrs.append(DeviceData(0x16000+128 if pingpong else 0x16000, 128))

                
                ## %25 = ADORA.LocalMemAlloc memref<64x1xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMWS", Pingpong}
                data_ptr.append(DeviceData(0x18000+128 if pingpong else 0x18000, 128))
                
                ### GEMMWS
                data_ptr.append(iptrs)
                config_GEMMWS= DeviceConfig(
                	config_values=cfgbit_GEMMWS,
                	iob_en=[0x88,0x2f,0x78,0x1f],
                	data_ptr=data_ptr
                )
                configs.append(config_GEMMWS)
                

                
                ## ADORA.BlockStore %16, %arg2 [%arg5, %arg3] : memref<64x1xbf16> -> memref<64x64xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMWS", Pingpong}
                odata.append(arg_2[int_5:int_5+64,int_3:int_3+1])
                optrs.append(DeviceData(0x26000+128 if pingpong else 0x26000, 128))
                olen.append(128)

                int_15 = int_3 + 1
                
                ## ADORA.BlockStore %19, %arg2 [%arg5, %26] : memref<64x1xbf16> -> memref<64x64xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMWS", Pingpong}
                odata.append(arg_2[int_5:int_5+64,int_15:int_15+1])
                optrs.append(DeviceData(0x36000+128 if pingpong else 0x36000, 128))
                olen.append(128)

                int_16 = int_3 + 2
                
                ## ADORA.BlockStore %22, %arg2 [%arg5, %27] : memref<64x1xbf16> -> memref<64x64xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMWS", Pingpong}
                odata.append(arg_2[int_5:int_5+64,int_16:int_16+1])
                optrs.append(DeviceData(0x38000+128 if pingpong else 0x38000, 128))
                olen.append(128)

                int_17 = int_3 + 3
                
                ## ADORA.BlockStore %25, %arg2 [%arg5, %28] : memref<64x1xbf16> -> memref<64x64xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMWS", Pingpong}
                odata.append(arg_2[int_5:int_5+64,int_17:int_17+1])
                optrs.append(DeviceData(0x18000+128 if pingpong else 0x18000, 128))
                olen.append(128)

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
    ### End of GemmOp:%0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "WeightStationary", tile_size = array<i64: 4, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    #######################################

    await stream.synchronize()
