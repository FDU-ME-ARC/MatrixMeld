from typing import Union, List, Optional, Dict, Any, Tuple, Callable
from dataclasses import dataclass
from enum import Enum, auto
import cocotb, logging, threading, struct, numpy, heapq, json, copy
from cocotb.utils import get_sim_time


class StreamFunction(Enum):
    CONFIG = auto()
    MEMCPY_HOSTTODEVICE = auto()
    MEMCPY_DEVICETOHOST = auto()
    EXECUTION_START = auto()
    EXECUTION_FINISH = auto()
    EVENT_WAIT = auto()
    EVENT_SET = auto()
    RELEASE = auto()
    APPLY = auto()


@dataclass
class DeviceInfo:
    # 目前假设
    # reg_cfg_base_addr = 0
    # reg_cfg_num = reg_cfg_num_regs
    # reg_cfg_en = 2*reg_cfg_num_regs
    # reg_exe_start-reg_cfg_en = unit_num*unit_iob_regs
    unit_num: int
    unit_iob_regs: int
    unit_pe_address: int
    unit_spm_address: int
    config_start_address: int
    config_end_address: int
    cfg_spad_data_bytewidth: int  ## @jhlou 20250904

    reg_cfg_base_addr: int
    reg_cfg_num: int
    reg_cfg_num_regs: int
    reg_cfg_en: int
    reg_exe_start: int
    reg_exe_done: int


# @jhlou
def create_device_info_factory(reg_json_path: str, adg_json_path: str) -> DeviceInfo:
    """
    工厂函数：创建 DeviceInfo 对象

    Args:
        reg_json_path: 寄存器配置文件路径, axilite_spec.json
        adg_json_path: 架构配置文件路径, vitra_cgra_adg.json

    Returns:
        DeviceInfo: 设备信息对象
    """
    # base_dir = os.path.dirname(os.path.abspath(__file__))

    # # 设置默认路径
    # if reg_json_path is None:
    #     reg_json_path = os.path.join(base_dir, "../../rtl/spec/axilite_spec.json")

    # if adg_json_path is None:
    #     adg_json_path = os.path.join(base_dir, "../../rtl/spec/vitra_cgra_adg.json")

    # 读取配置文件
    with open(reg_json_path, "r") as f:
        reg_cfg = json.load(f)
    with open(adg_json_path, "r") as f:
        arch_cfg = json.load(f)

    # 计算配置值
    unit_num = 1
    unit_iob_regs = int(reg_cfg["iob_bank_num"]) // 8  # example：32 bank / 8 = 4
    unit_pe_address = 0x20000
    unit_spm_address = 0x10000

    config_start_address = arch_cfg["num_colum"] * 2 * arch_cfg["iob_spad_bank_size"]
    config_end_address = config_start_address + arch_cfg["cfg_spad_size"]

    cfg_spad_data_bytewidth = arch_cfg["cfg_spad_data_width"] // 8

    # 目前假设
    # reg_cfg_base_addr = 0
    # reg_cfg_num - reg_cfg_base_addr >= reg_cfg_num_regs
    # reg_cfg_en - reg_cfg_num >= reg_cfg_num_regs
    # reg_exe_start - reg_cfg_en > unit_num * unit_iob_regs
    reg_cfg_base_addr = int(reg_cfg["reg_cfg_base_addr_0"], 16)
    reg_cfg_num = int(reg_cfg["reg_cfg_num_0"], 16)
    reg_cfg_num_regs = int(numpy.ceil(numpy.log2(arch_cfg["cfg_spad_size"]) / 8))

    reg_cfg_en = int(reg_cfg["reg_cfg_en"], 16)
    reg_exe_start = int(reg_cfg["reg_exe_start"], 16)
    reg_exe_done = int(reg_cfg["reg_exe_done"], 16)

    device1 = DeviceInfo(
        unit_num=unit_num,
        unit_iob_regs=unit_iob_regs,
        unit_pe_address=unit_pe_address,
        unit_spm_address=unit_spm_address,
        config_start_address=config_start_address,
        config_end_address=config_end_address,
        cfg_spad_data_bytewidth=cfg_spad_data_bytewidth,  # @jhlou 20250904
        reg_cfg_base_addr=reg_cfg_base_addr,
        reg_cfg_num=reg_cfg_num,
        reg_cfg_num_regs=reg_cfg_num_regs,
        reg_cfg_en=reg_cfg_en,
        reg_exe_start=reg_exe_start,
        reg_exe_done=reg_exe_done,
    )

    if (
        reg_cfg_base_addr != 0
        or reg_cfg_num - reg_cfg_base_addr < reg_cfg_num_regs
        or reg_cfg_en - reg_cfg_num < reg_cfg_num_regs
        or reg_exe_start - reg_cfg_en <= unit_num * unit_iob_regs
    ):
        raise ValueError(f"wrong device config, with {device1}")

    # 创建并返回对象
    return device1


@dataclass
class DeviceData:
    address: int = 0
    size: int = 0

    def end(self) -> int:
        return self.address + self.size


@dataclass
class DeviceConfig:
    """len(iob_en)/unit_iob_regs = unit_num, iob_en每一位对应一个寄存器"""

    config_values: List[int]
    iob_en: List[int]
    data_ptr: List[DeviceData]


@dataclass
class ResourceMappingHandler:
    stream_id: int

    device_id: int
    max_iob_usage: int
    total_units: int
    offset_units: int
    offset_iob_reg: int
    offset_pe_address: int
    offset_spm_address: int

    config_num: int
    configs: List[DeviceConfig]
    config_total_size: int
    config_ptrs: List[DeviceData]  # 真正位置在address+config_start_address
    config_id_current: int
    running: bool
    apply_time: float
    run_time: float
    valid: bool

    def __init__(self, stream_id: int):
        self.stream_id = stream_id
        self.configs = []
        self.config_ptrs = []
        self.clear()

    def clear(self):

        self.device_id = -1
        self.max_iob_usage = 0
        self.total_units = 0
        self.offset_units = 0
        self.offset_iob_reg = 0
        self.offset_pe_address = 0
        self.offset_spm_address = 0

        self.config_num = 0
        self.configs.clear()
        self.config_total_size = 0
        self.config_ptrs.clear()
        self.config_id_current = -1
        self.running = False

        self.apply_time = 0
        self.run_time = 0
        self.valid = False
        return


# TODO
class DeviceEvent:
    def __init__(self):
        # self._event = asyncio.Event()
        self._event = cocotb.triggers.Event()

    def set(self):
        """Record the event on a stream"""
        self._event.set()

    async def wait(self):
        """Wait for the event to complete"""
        await self._event.wait()

    def is_set(self) -> bool:
        """Check if event has occurred"""
        return self._event.is_set()

    def clear(self):
        """Clear the event state"""
        self._event.clear()


@dataclass
class DeviceStreamReorderQueue:

    def __init__(
        self,
        runtime: "DeviceRuntime",
        handler: "ResourceMappingHandler",
        maxsize: int = 30,
    ):
        self.runtime = runtime
        self.handler = handler
        self.maxsize = maxsize
        self._task_queue: List[Tuple[StreamFunction, Any]] = []
        self._rest_D2H: List[Tuple[DeviceEvent, DeviceData]] = []

    async def clear(self):
        await self.process(exe2_flag=False)
        for event, _ in self._rest_D2H:
            await event.wait()
        self._rest_D2H.clear()

    async def add_task(self, sf: StreamFunction, param: Any):
        self._task_queue.append((sf, param))
        if sf == StreamFunction.EXECUTION_START:
            await self.process(exe2_flag=True)
        elif len(self._task_queue) > self.maxsize:
            await self.process(exe2_flag=False)

    async def process(self, exe2_flag: bool = False):
        """
        仅在两次EXE间,D2H可能延后至EXE2后,存到rest里面
        (rest全部连到EXE1.F, EXE1.F连到全部D2H, CFG紧跟在EXE1.F后执行完, 把EXE1.F提出来单独处理)
        总复杂度nlogn
        添加约束
        rest->EXE1.F,H2D
        EXE1.F->H2D,D2H,CFG
        D2H->H2D,EXE2.S
        CFG->EXE2.S
        H2D->EXE2.S
        反过来
        EXE1<-rest
        H2D<-rest,EXE1,D2H
        D2H<-EXE1
        CFG<-EXE1
        EXE2<-H2D,D2H,CFG

        主轴执行顺序 rest,EXE1.F,D2H,EXE2.S
        H2D无依赖则自动加入执行队列,EXE2.S会等待所有H2D,以及部分D2H
        """
        l_task = len(self._task_queue)
        if l_task == 0:
            return
        exe1_flag = self.handler.running
        l_rest = len(self._rest_D2H)
        id_exe1_f = l_task + l_rest
        id_exe2_s = l_task + l_rest + 1
        dependency: Dict[int, List[int]] = {i: [] for i in range(l_task + l_rest + 1)}
        depend_count = numpy.zeros(shape=l_task + l_rest + 2, dtype=numpy.uint8)
        # 抽取有效信息,并按地址升序排列
        CFG_task: List[int] = []
        H2D_task: List[Tuple[int, DeviceData]] = []
        D2H_task: List[Tuple[int, DeviceData]] = []
        rest_task: List[Tuple[int, DeviceData]] = []
        D2H_events: List[Tuple[int, DeviceEvent]] = []
        rest_events: List[Tuple[int, DeviceEvent]] = []
        H2D_events: List[DeviceEvent] = []

        if self.handler.config_id_current != -1:
            exe1_use = self.handler.configs[
                self.handler.config_id_current
            ].data_ptr  # 已经按地址升序排列
        else:
            exe1_use = []

        exe2_config_id = self.handler.config_id_current
        for id in range(l_task):
            sf, param = self._task_queue[id]
            if sf == StreamFunction.MEMCPY_HOSTTODEVICE:
                H2D_task.append((id, param[0]))
            elif sf == StreamFunction.MEMCPY_DEVICETOHOST:
                D2H_task.append((id, param[0]))
            elif sf == StreamFunction.CONFIG:
                CFG_task.append(id)
                exe2_config_id = param

        if exe2_flag and exe2_config_id != -1:
            exe2_use = self.handler.configs[
                exe2_config_id
            ].data_ptr  # 已经按地址升序排列
        else:
            exe2_use = []

        for id1 in range(l_rest):
            id = id1 + l_task
            rest_events.append((id, self._rest_D2H[id1][0]))
            rest_task.append((id, self._rest_D2H[id1][1]))

        H2D_task.sort(key=lambda x: x[1].address)
        D2H_task.sort(key=lambda x: x[1].address)
        rest_task.sort(key=lambda x: x[1].address)

        # 计算H2D依赖，O(n)
        exe1_idx = 0
        rest_idx = 0
        l_exe1 = len(exe1_use)
        D2H_idx = 0
        l_D2H = len(D2H_task)
        for idx in range(len(H2D_task)):
            H2D_id = H2D_task[idx][0]
            H2D_d = H2D_task[idx][1]

            while exe1_idx < l_exe1 and exe1_use[exe1_idx].end() <= H2D_d.address:
                exe1_idx += 1
            if exe1_idx < l_exe1 and exe1_use[exe1_idx].address < H2D_d.end():
                dependency[id_exe1_f].append(H2D_id)
                depend_count[H2D_id] += 1

                # 依赖于EXE1.F的H2D可能也依赖于D2H
                while D2H_idx < l_D2H and D2H_task[D2H_idx][1].end() <= H2D_d.address:
                    D2H_idx += 1
                while D2H_idx < l_D2H and D2H_task[D2H_idx][1].address <= H2D_d.end():
                    dependency[D2H_task[D2H_idx][0]].append(H2D_id)
                    depend_count[H2D_id] += 1
                    D2H_idx += 1

                continue

            while rest_idx < l_rest and rest_task[rest_idx][1].end() <= H2D_d.address:
                rest_idx += 1
            while rest_idx < l_rest and rest_task[rest_idx][1].address < H2D_d.end():
                dependency[rest_task[rest_idx][0]].append(H2D_id)
                depend_count[H2D_id] += 1
                rest_idx += 1

            if depend_count[H2D_id] == 0:
                event = await self.runtime.add_write_task(
                    self.handler, *self._task_queue[H2D_id][1]
                )
                H2D_events.append(event)

        async def relax_H2D(x: int):
            nonlocal depend_count, H2D_events
            for i in dependency[x]:
                depend_count[i] -= 1
                if depend_count[i] == 0:
                    event = await self.runtime.add_write_task(
                        self.handler, *self._task_queue[H2D_id][1]
                    )
                    H2D_events.append(event)

        for id, event in rest_events:
            await event.wait()
            await relax_H2D(id)
        self._rest_D2H.clear()

        if exe1_flag:
            await self.runtime.finish_execution(self.handler)
        await relax_H2D(id_exe1_f)
        for i in CFG_task:
            await self.runtime.enable_config(self.handler, self._task_queue[i][1])

        # 计算D2H依赖，O(n)
        # 确定一种D2H顺序,可以优化，这里直接按顺序添加
        tmp_D2H_list_0 = []  # 与H2D无依赖，但与EXE2有依赖
        tmp_D2H_list_rest = []  # 与EXE2无依赖
        exe2_idx = 0
        l_exe2 = len(exe2_use)
        for D2H_id, D2H_d in D2H_task:
            if len(dependency[D2H_id]) > 0:
                event = await self.runtime.add_read_task(
                    self.handler, *self._task_queue[D2H_id][1]
                )
                D2H_events.append((D2H_id, event))
            else:
                while exe2_idx < l_exe2 and exe2_use[exe2_idx].end() <= D2H_d.address:
                    exe2_idx += 1
                if exe2_idx < l_exe2 and exe2_use[exe2_idx].address < D2H_d.end():
                    tmp_D2H_list_0.append(D2H_id)
                else:
                    tmp_D2H_list_rest.append((D2H_id, D2H_d))

        for D2H_id in tmp_D2H_list_0:
            event = await self.runtime.add_read_task(
                self.handler, *self._task_queue[D2H_id][1]
            )
            D2H_events.append((D2H_id, event))

        for D2H_id, D2H_d in tmp_D2H_list_rest:
            event = await self.runtime.add_read_task(
                self.handler, *self._task_queue[D2H_id][1]
            )
            self._rest_D2H.append((event, D2H_d))

        for id, event in D2H_events:
            await event.wait()
            await relax_H2D(id)

        for event in H2D_events:
            await event.wait()

        if exe2_flag:
            await self.runtime.start_execution(self.handler)

        self._task_queue.clear()


class DeviceStream:
    def __init__(
        self,
        runtime: "DeviceRuntime",
        stream_id: int,
        priority: int = 1,
        task_queue_size: int = 100,
        enable_reorder: bool = False,
        task_reorder_queue_size: int = 30,
    ):
        self.runtime = runtime
        self.id = stream_id
        self.priority = priority
        # self._queue = asyncio.Queue(maxsize=task_queue_size)
        self._queue = cocotb.queue.Queue(maxsize=task_queue_size)
        self._running = False
        self._current_task = None
        self._handler: ResourceMappingHandler = ResourceMappingHandler(stream_id)
        # 用于同步完成状态
        self._completion_event = DeviceEvent()
        # 用于自动分析依赖，交换memcpy顺序，重叠执行以提高性能
        self._enable_reorder = enable_reorder
        self._reorder_queue = DeviceStreamReorderQueue(
            runtime=self.runtime,
            handler=self._handler,
            maxsize=task_reorder_queue_size,
        )

    async def apply(self, configs: List[DeviceConfig]):
        """Apply enough resource for bunch of configs, each time only one config can be running"""
        configs_new = copy.deepcopy(configs)
        await self._queue.put((StreamFunction.APPLY, configs_new))
        self._start_processing()

    async def config(self, config_id: int = 0):
        """Switch a configuration on device, ignore if it is the same as the previous time"""
        await self._queue.put((StreamFunction.CONFIG, config_id))
        self._start_processing()

    async def memcpyHostToDevice(
        self,
        d_data: DeviceData,
        h_data: Union[bytearray, bytes, List, numpy.ndarray],
        size: Optional[int] = None,
        dtype: Optional[str] = None,
    ):
        """
        Add a memcpyHostToDevice task to the stream, dtype same as struct

        Args:
            d_data: Device spm ptr.
            h_data: Host-side data.
            size: None -> all the h_data
            Bytes or the length of assigned dtype

        Note:
            Only when dtype!=None, h_data can be a list
        """
        if (
            type(h_data) != bytearray
            and type(h_data) != bytes
            and (type(h_data) != list or dtype is None)
            and type(h_data) != numpy.ndarray
        ):
            raise TypeError(
                f"stream{self.id} memcpyHostToDevice h_data type wrong, with type {type(h_data)}"
            )

        await self._queue.put(
            (StreamFunction.MEMCPY_HOSTTODEVICE, (d_data, h_data, size, dtype))
        )
        self._start_processing()

    async def memcpyDeviceToHost(
        self,
        d_data: DeviceData,
        h_data: Union[bytearray, List, numpy.ndarray],
        size: int,
        dtype: Optional[str] = None,
    ):
        """
        Add a memcpyHostToDevice task to the stream

        Args:
            d_data: Device spm ptr.
            h_data: Host-side buffer.
            size: Bytes or the length of assigned dtype

        Note:
            Only when dtype!=None, h_data can be a list
            replace numpy.ndarry or use extend to change h_data
        """
        # @jhlou
        if (
            type(h_data) != bytearray
            and (type(h_data) != list or dtype is None)
            and type(h_data) != numpy.ndarray
        ):
            raise TypeError(
                f"stream{self.id} memcpyDeviceToHost h_data type wrong, with type {type(h_data)}"
            )

        await self._queue.put(
            (StreamFunction.MEMCPY_DEVICETOHOST, (d_data, h_data, size, dtype))
        )

        self._start_processing()

    async def execution_start(self):
        """Add an execution start task to the stream"""
        await self._queue.put((StreamFunction.EXECUTION_START, None))
        self._start_processing()

    async def execution_finish(self):
        """Wait for execution to finish"""
        await self._queue.put((StreamFunction.EXECUTION_FINISH, None))
        self._start_processing()

    async def release(self):
        """Release apply the applied resources, invalidate the handler"""
        await self._queue.put((StreamFunction.RELEASE, None))
        self._start_processing()

    async def wait_event(self, event: DeviceEvent):
        """Wait for an event before proceeding"""
        await self._queue.put((StreamFunction.EVENT_WAIT, event))
        self._start_processing()

    async def set_event(self, event: DeviceEvent):
        """Set an event at this point in the stream"""
        await self._queue.put((StreamFunction.EVENT_SET, event))
        self._start_processing()

    def _start_processing(self):
        """Start processing the queue if not already running"""
        if not self._running and self._current_task is None:
            # self._current_task = self.runtime.loop.create_task(self._process_queue())
            self._current_task = cocotb.start_soon(self._process_queue())
            self._completion_event.clear()  # 重置完成事件

    async def synchronize(self):
        """Wait for all tasks in the stream to complete"""
        # await self._queue.join()
        if self._current_task is not None:
            await self._completion_event.wait()

    async def _process_queue(self):
        """Process tasks in the queue"""
        self._running = True
        try:
            while not self._queue.empty():
                try:
                    # 添加超时防止永久阻塞
                    task_type, task_data = await cocotb.triggers.with_timeout(
                        self._queue.get(), timeout_time=10, timeout_unit="ns"
                    )
                except TimeoutError:
                    # 队列空且超时则退出
                    break

                if self._enable_reorder:
                    if task_type in [
                        StreamFunction.CONFIG,
                        StreamFunction.EXECUTION_START,
                        StreamFunction.EXECUTION_FINISH,
                        StreamFunction.MEMCPY_HOSTTODEVICE,
                        StreamFunction.MEMCPY_DEVICETOHOST,
                    ]:
                        await self._reorder_queue.add_task(task_type, task_data)
                    else:
                        await self._reorder_queue.clear()

                if task_type == StreamFunction.APPLY:
                    """avoid resources leaks"""
                    if self._handler.valid:
                        self.runtime.release_config(self._handler)

                    await self.runtime.apply_resource(self._handler, task_data)

                elif task_type == StreamFunction.RELEASE:
                    self.runtime.release_config(self._handler)  # release immediately
                elif task_type == StreamFunction.EVENT_WAIT:
                    await task_data.wait()
                elif task_type == StreamFunction.EVENT_SET:
                    task_data.set()
                elif not self._enable_reorder:
                    if task_type == StreamFunction.CONFIG:
                        await self.runtime.enable_config(self._handler, task_data)
                    elif task_type == StreamFunction.MEMCPY_HOSTTODEVICE:
                        await self.runtime.write_data(self._handler, *task_data)
                    elif task_type == StreamFunction.MEMCPY_DEVICETOHOST:
                        await self.runtime.read_data(self._handler, *task_data)
                    elif task_type == StreamFunction.EXECUTION_START:
                        await self.runtime.start_execution(self._handler)
                    elif task_type == StreamFunction.EXECUTION_FINISH:
                        await self.runtime.finish_execution(self._handler)

                # self._queue.task_done()
        finally:
            await self._reorder_queue.clear()
            self._running = False
            self._current_task = None
            self._completion_event.set()  # 标记处理完成


@dataclass
class DeviceManager:
    def __init__(self, device: DeviceInfo, id: int, option: str = "First-Fit"):
        """
        重构
        只保留free_list,删除occupy_list
        """
        self.device = device
        self.device_id = id
        self.unit_num_idle = device.unit_num
        # 实际空间可能会小于这个数，因为要对齐
        self.cfg_spm_idle = device.config_end_address - device.config_start_address
        self.lock = threading.Lock()
        self.algorithm = option
        if self.algorithm != "First-Fit":
            raise ValueError(
                f"DeviceManager wrong alg {self.algorithm}, please use (First-Fit,Best-Fit)"
            )

        # 空闲空间链表，首地址递增
        self.unit_free_list: List[DeviceData] = [DeviceData(0, self.unit_num_idle)]
        self.cfg_free_list: List[DeviceData] = [DeviceData(0, self.cfg_spm_idle)]

    def fit_first_one(self, size: int, free_location: List[DeviceData]) -> int:

        for i, ptr in enumerate(free_location):
            if ptr.size >= size:
                return i

        return -1

    def fit_best_one(self, size: int, free_location: List[DeviceData]) -> int:

        i = self.fit_first_one(size, free_location)
        if i == -1:
            return -1

        best_pos = i
        best_size = free_location[i].size
        l = len(free_location)

        for i in range(i, l):
            ptr = free_location[i]
            if size <= ptr.size < best_size:
                best_pos = i
                best_size = ptr.size

        return best_pos

    def upper_alignment(self, x: int) -> int:
        byte_width = self.device.cfg_spad_data_bytewidth
        l1 = x % byte_width
        if l1 > 0:
            x += byte_width - l1
        return x

    def fit_configs(self, handler: ResourceMappingHandler) -> bool:
        """Allocate resources according to task requirements"""

        def reduce_free_list(target: List[DeviceData], index: int, size: int):
            if size == target[index].size:
                del target[index]
            else:
                # @jhlou 20250904: the access address should align with bus width.
                target[index].size -= size
                target[index].address += size
                # end @jhlou
            return

        if (
            handler.total_units > self.unit_num_idle
            or handler.config_total_size > self.cfg_spm_idle
        ):
            return False

        if self.algorithm == "First-Fit":
            alg_fit = self.fit_first_one
        elif self.algorithm == "Best-Fit":
            alg_fit = self.fit_first_one
        else:
            alg_fit = self.fit_first_one

        with self.lock:
            handler.total_units = handler.max_iob_usage // self.device.unit_iob_regs
            # pe resource
            i1 = alg_fit(size=handler.total_units, free_location=self.unit_free_list)
            if i1 == -1:
                return False

            # config spm resource
            cfg_ptrs = (
                handler.config_ptrs.copy()
            )  # 浅拷贝，修改同步，此时只有size保持不变
            cfg_ptrs.sort(key=lambda x: x.size, reverse=True)  # 降序排序
            # 因为需要一次性全部映射,先暂存
            tmp_cfg_free_list = copy.deepcopy(self.cfg_free_list)
            size_total = 0
            for ptr in cfg_ptrs:
                size1 = self.upper_alignment(ptr.size)  # 对齐
                size_total += size1
                i2 = alg_fit(size=size1, free_location=tmp_cfg_free_list)
                if i2 == -1:
                    return False
                ptr.address = tmp_cfg_free_list[i2].address
                reduce_free_list(tmp_cfg_free_list, i2, size1)

            pe_ptr = DeviceData(self.unit_free_list[i1].address, handler.total_units)
            reduce_free_list(self.unit_free_list, i1, handler.total_units)
            self.cfg_free_list = tmp_cfg_free_list

            self.unit_num_idle -= pe_ptr.size
            self.cfg_spm_idle -= size_total
            handler.offset_units = pe_ptr.address
            handler.offset_iob_reg = pe_ptr.address * self.device.unit_iob_regs
            handler.offset_pe_address = pe_ptr.address * self.device.unit_pe_address
            handler.offset_spm_address = pe_ptr.address * self.device.unit_spm_address

            return True

        """Allocation failed"""
        return False

    def release_config(self, handler: ResourceMappingHandler):
        """Release allocated resources"""

        def merge_free_list(target: List[DeviceData]):
            target.sort(key=lambda x: x.address)
            l = 1
            while l < len(target):
                if target[l - 1].end() == target[l].address:
                    target[l - 1].size += target[l].size
                    del target[l]
                else:
                    l += 1
            return

        with self.lock:
            pe_ptr = DeviceData(handler.offset_units, handler.total_units)
            self.unit_free_list.append(pe_ptr)
            for ptr in handler.config_ptrs:
                size1 = self.upper_alignment(ptr.size)  # 对齐
                self.cfg_free_list.append(DeviceData(ptr.address, size1))

            merge_free_list(self.unit_free_list)
            merge_free_list(self.cfg_free_list)

            self.unit_num_idle += pe_ptr.size
            self.cfg_spm_idle += handler.config_total_size
            handler.clear()
        return


class myPriorityQueue:
    def __init__(self, max_concurrent: int = 1):
        self._queue = []
        self._running_tasks = 0
        self._counter = 0  # 用于处理相同优先级的任务
        self._max_concurrent = max_concurrent
        self._new_task_event = DeviceEvent()
        self._serial_failed_task = 0
        self._device_busy = False
        self._device_busy_event = DeviceEvent()

    def put(self, priority: int, task: Callable, task_param: Any) -> DeviceEvent:
        event = DeviceEvent()
        heapq.heappush(self._queue, (priority, self._counter, task, task_param, event))
        self._counter += 1
        self._new_task_event.set()  # 通知有新任务
        self._new_task_event.clear()  # 立即清除以便下次使用
        return event

    async def process(self):
        while True:
            # 等待有新任务或正在运行的任务少于最大值
            if not self._queue or self._running_tasks >= self._max_concurrent:
                await self._new_task_event.wait()
                self._new_task_event.clear()
                continue

            if self._device_busy:
                await self._device_busy_event.wait()
                self._device_busy = False
                self._device_busy_event.clear()

            self._running_tasks += 1
            cocotb.start_soon(self._run_task(*heapq.heappop(self._queue)))

    async def _run_task(
        self,
        priority: int,
        counter: int,
        task: Callable,
        task_param: Any,
        event: DeviceEvent,
    ):

        result = task(*task_param)
        if result == True:
            event.set()
            self._serial_failed_task = 0
        else:
            self._serial_failed_task += 1
            # priority += 0.5
            self._counter += 1
            counter = self._counter
            heapq.heappush(self._queue, (priority, counter, task, task_param, event))
            if self._serial_failed_task >= self._max_concurrent:
                self._device_busy = True
                self._serial_failed_task = 0

        self._running_tasks -= 1
        self._new_task_event.set()


class myAsyncWorkQueue:
    def __init__(
        self,
        func: Callable,
        task_queue_size: int = 20,
    ):
        self._func = func
        self._queue = cocotb.queue.Queue(maxsize=task_queue_size)
        self._running = False
        self._current_task = None
        self._completion_event = DeviceEvent()

    def size(self) -> int:
        return self._queue.qsize()

    async def add_task(self, param: Tuple[Any]) -> DeviceEvent:
        """Add task to queue and return a event"""
        event = DeviceEvent()
        await self._queue.put((param, event))
        self._start_processing()
        return event

    async def wait_all(self):
        """Wait for all tasks in the queue to complete"""
        if self._current_task is not None:
            await self._completion_event.wait()

    def _start_processing(self):
        """Start processing the queue if not already running"""
        if not self._running and self._current_task is None:
            self._current_task = cocotb.start_soon(self._process_queue())
            self._completion_event.clear()

    async def _process_queue(self):
        """Process tasks in the queue"""
        self._running = True
        try:
            while not self._queue.empty():
                param, event = await self._queue.get()
                await self._func(*param)
                event.set()
        finally:
            self._running = False
            self._current_task = None
            self._completion_event.set()


class DeviceRuntime:

    def __init__(
        self,
        dut,
        axi,
        axil,
        axi_size: int,
        memcpy_queue_size: int = 20,
        interval_wait_for_finish: int = 10,
    ):
        self.dut = dut
        self.axi = axi
        self.axil = axil
        self.axi_size = axi_size

        self.log = logging.getLogger("test_runif")
        self.log.setLevel(logging.DEBUG)

        self.interval_wait_for_finish = interval_wait_for_finish
        self._stream_ids: int = 0
        self._streams: Dict[int, DeviceStream] = {}
        self._device_managers: List[DeviceManager] = []
        self._apply_queue = myPriorityQueue(max_concurrent=1)
        cocotb.start_soon(self._apply_queue.process())

        self._memcpy_H2D_queue = myAsyncWorkQueue(
            func=self.write_data, task_queue_size=memcpy_queue_size
        )
        self._memcpy_D2H_queue = myAsyncWorkQueue(
            func=self.read_data, task_queue_size=memcpy_queue_size
        )

    def create_stream(
        self,
        priority: int = 1,
        task_queue_size: int = 100,
        enable_reorder: bool = False,
        task_reorder_queue_size: int = 30,
    ) -> DeviceStream:
        """Create a new stream for concurrent operations"""
        stream = DeviceStream(
            runtime=self,
            stream_id=self._stream_ids,
            priority=priority,
            task_queue_size=task_queue_size,
            enable_reorder=enable_reorder,
            task_reorder_queue_size=task_reorder_queue_size,
        )
        self._streams[self._stream_ids] = stream
        self._stream_ids += 1
        return stream

    def create_event(self) -> DeviceEvent:
        """Create a new synchronization event"""
        return DeviceEvent()

    def add_device(self, device: DeviceInfo) -> int:
        """Register a new device"""
        id = len(self._device_managers)
        self._device_managers.append(DeviceManager(device=device, id=id))
        self.log.debug(f"register device id{id}, {device}")
        return id

    async def _axi_write(self, address: int, data_bytes: Union[bytearray, bytes]):
        """Write data to device memory"""

        # await self.axi.write(address, data_bytes, size=self.axi_size, awid=0)
        await self.axi.write(address, data_bytes, size=self.axi_size)

        return

    async def _axi_read(self, address: int, total_bytes: int) -> bytes:
        """Read data from device memory"""

        # dbytes = await self.axi.read(address, total_bytes, size=self.axi_size, arid=0)
        dbytes = await self.axi.read(address, total_bytes, size=self.axi_size)

        return dbytes.data

    def _ConvertConfigToByteArray(
        self, config_values: List[int], offset: int
    ) -> bytearray:
        split_16bit = lambda x: [x & 0xFF, x >> 8]
        config = bytearray()
        for index, value in enumerate(config_values):
            config.extend(split_16bit(value if index % 3 != 2 else value + offset))

        return config

    async def apply_resource(
        self, handler: ResourceMappingHandler, configs: List[DeviceConfig]
    ):
        """find an idle device, and write configs to the device"""
        for config in configs:
            if len(config.data_ptr) > 0:
                config.data_ptr.sort(key=lambda x: x.address)

        handler.configs = configs
        handler.config_num = len(configs)
        handler.max_iob_usage = max([len(x.iob_en) for x in configs])
        handler.config_total_size = 0
        handler.config_ptrs.clear()
        for x in configs:
            size = len(x.config_values) * 2  # 每个16bit
            handler.config_ptrs.append(DeviceData(address=0, size=size))
            handler.config_total_size += size
        handler.apply_time = get_sim_time(units="ns")
        stream1 = self._streams[handler.stream_id]

        # 目前默认分配到设备0
        device = self._device_managers[0].device
        event1 = self._apply_queue.put(
            priority=-stream1.priority,  # 优先级越大越重要
            task=self._device_managers[0].fit_configs,
            task_param=(handler,),
        )
        await event1.wait()

        """Allocation successful"""
        handler.run_time = get_sim_time(units="ns")
        handler.valid = True

        self.log.debug(f"handler: {handler}")

        # 把所有cfg地址增加偏移量
        for config, ptr in zip(handler.configs, handler.config_ptrs):
            cfg_bytes = self._ConvertConfigToByteArray(
                config.config_values, handler.offset_pe_address
            )
            await self._axi_write(
                address=ptr.address + device.config_start_address, data_bytes=cfg_bytes
            )
        return

    # TODO
    async def enable_config(self, handler: ResourceMappingHandler, id: int):
        """Switch a configuration on the device"""
        # TODO preempt
        if handler.config_id_current == id:
            return

        if id > handler.config_num or id < 0:
            self.log.debug(handler)
            raise ValueError(
                f"config id ({id}) is out of range, with total config num {handler.config_num}"
            )

        handler.config_id_current = id

        config_ptr = handler.config_ptrs[id]
        device = self._device_managers[handler.device_id].device
        base_addr = config_ptr.address
        cfg_num = config_ptr.size // 6  # 每个16bit,3个16bit组成1行
        cfg_num_regs = device.reg_cfg_num_regs
        # Set configuration registers
        # reg_cfg_base_addr
        for i in range(cfg_num_regs):
            await self.axil.write_byte(device.reg_cfg_base_addr + i, base_addr & 0xFF)
            base_addr = base_addr // 256

        # reg_cfg_num
        for i in range(cfg_num_regs):
            await self.axil.write_byte(device.reg_cfg_num + i, cfg_num & 0xFF)
            cfg_num = cfg_num // 256

        # reg_cfg_en
        await self.axil.write_byte(device.reg_cfg_en, 0x01)

        return

    async def write_data(
        self,
        handler: ResourceMappingHandler,
        d_data: DeviceData,
        h_data: Union[bytearray, bytes, List, numpy.ndarray],
        size: Optional[int] = None,
        dtype: Optional[str] = None,
    ):
        """Load data(bytes) from host to device"""

        if type(h_data) == numpy.ndarray:
            h_bytes = h_data.tobytes()
        elif type(h_data) == list and dtype != None:
            if size is None:
                size = len(h_data)
                h_bytes = struct.pack(str(size) + dtype, *h_data)
            else:
                h_bytes = struct.pack(str(size) + dtype, *h_data[:size])
        elif type(h_data) == bytes or type(h_data) == bytearray:
            if size is None:
                h_bytes = h_data
            else:
                h_bytes = h_data[:size]
        else:
            raise TypeError(
                f"stream{handler.stream_id} write h_data type wrong, with type {type(h_data)}"
            )

        size1 = h_bytes.__len__()
        if size1 > d_data.size:
            raise ValueError(
                f"stream{handler.stream_id} write h_data size overflow, with {size1} > {d_data.size}"
            )

        await self._axi_write(
            address=d_data.address + handler.offset_spm_address, data_bytes=h_bytes
        )

        return

    async def read_data(
        self,
        handler: ResourceMappingHandler,
        d_data: DeviceData,
        h_data: Union[bytearray, List, numpy.ndarray],
        size: int,
        dtype: Optional[str] = None,
    ):
        """Load data(bytes) from device to host"""

        if dtype is not None:
            fmt_size = struct.calcsize(dtype)
        else:
            fmt_size = 1

        total_bytes = size * fmt_size

        if type(h_data) == numpy.ndarray and total_bytes != h_data.nbytes:
            raise ValueError(
                f"Byte length mismatch: {len(h_bytes)} vs ndarray {h_data.nbytes}"
            )

        if total_bytes > d_data.size:
            raise ValueError(
                f"stream{handler.stream_id} read data size overflow, with{total_bytes} > {d_data.size}"
            )

        h_bytes = await self._axi_read(
            address=d_data.address + handler.offset_spm_address, total_bytes=total_bytes
        )

        # @jhlou
        if type(h_data) == numpy.ndarray:
            # convert bytes into array of correct dtype + shape
            src = numpy.frombuffer(h_bytes, dtype=h_data.dtype).reshape(h_data.shape)

            if h_data.flags["C_CONTIGUOUS"] or h_data.flags["F_CONTIGUOUS"]:
                # Fast path: memory is contiguous
                numpy.copyto(h_data, src)
            else:
                # Slow path: non-contiguous view → assign element-wise
                h_data[...] = src

        elif type(h_data) == list:
            h_data.extend(struct.unpack(str(size) + dtype, h_bytes))
        elif type(h_data) == bytearray:
            h_data.extend(h_bytes)
        else:
            raise TypeError(f"Unsupported h_data type: {type(h_data)}")
        # end @jhlou

    async def add_write_task(
        self,
        handler: ResourceMappingHandler,
        d_data: DeviceData,
        h_data: Union[bytearray, bytes, List, numpy.ndarray],
        size: Optional[int] = None,
        dtype: Optional[str] = None,
    ) -> DeviceEvent:
        event = await self._memcpy_H2D_queue.add_task(
            (handler, d_data, h_data, size, dtype)
        )
        return event

    async def add_read_task(
        self,
        handler: ResourceMappingHandler,
        d_data: DeviceData,
        h_data: Union[bytearray, List, numpy.ndarray],
        size: int,
        dtype: Optional[str] = None,
    ) -> DeviceEvent:
        event = await self._memcpy_D2H_queue.add_task(
            (handler, d_data, h_data, size, dtype)
        )
        return event

    # TODO
    async def start_execution(self, handler: ResourceMappingHandler):
        """Start execution (enable the iobs)"""

        handler.running = True
        # self.log.debug(f"handler: {handler}")
        self.log.debug("start execution")
        # Set iob registers
        reg1 = (
            self._device_managers[handler.device_id].device.reg_cfg_en
            + handler.offset_iob_reg
            + 1
        )
        reg_exe_start = self._device_managers[handler.device_id].device.reg_exe_start
        for i, iob_en in enumerate(handler.configs[handler.config_id_current].iob_en):
            # print("exe",reg1+i, iob_en)
            await self.axil.write_byte(reg1 + i, iob_en)

        await self.axil.write_byte(reg_exe_start, 0x01)  # reg_exe_start

        return

    # TODO
    async def finish_execution(self, handler: ResourceMappingHandler):
        """Wait until execution finished"""

        reg_exe_done = self._device_managers[handler.device_id].device.reg_exe_done

        # wait until exe is done
        rbyte = await self.axil.read_byte(reg_exe_done)

        while rbyte != 1:
            rbyte = await self.axil.read_byte(reg_exe_done)
            await cocotb.triggers.Timer(self.interval_wait_for_finish, units="ns")

        handler.running = False
        self.log.debug("finish execution")

        return

    async def try_get_finish(self, handler: ResourceMappingHandler):
        """Wait until execution finished"""

        reg_exe_done = self._device_managers[handler.device_id].device.reg_exe_done

        rbyte = await self.axil.read_byte(reg_exe_done)

        if rbyte == 1:
            handler.running = False
            self.log.debug("finish execution")

        return

    def release_config(self, handler: ResourceMappingHandler):
        """Release allocated resources"""
        self._device_managers[handler.device_id].release_config(handler)
        self._apply_queue._device_busy_event.set()
        return

    async def synchronize_all(self):
        """Wait for all streams to complete"""
        for stream in self._streams.values():
            await stream.synchronize()


## @jhlou
class Axi4LiteTb:
    CLOCKPERIOD = 2  ##ns

    def __init__(self, dut):
        """
        Testbench wrapper for a DUT with both AXI4 and AXI-Lite interfaces.

        This class handles:
        - Clock generation
        - AXI4 master interface setup
        - AXI-Lite master interface setup
        - Synchronous reset sequence

        Attributes:
            dut: The DUT handle provided by cocotb.
            log: Logger instance for the testbench.
            axi: AxiMaster instance for AXI4 transactions.
            axil: AxiLiteMaster instance for AXI-Lite transactions.
        """
        from cocotb.clock import Clock
        from cocotbext.axi import AxiBus, AxiMaster, AxiLiteBus, AxiLiteMaster

        self.dut = dut
        self.log = logging.getLogger("cocotb.tb")
        self.log.setLevel(logging.DEBUG)

        cocotb.start_soon(Clock(dut.clk, self.CLOCKPERIOD, units="ns").start())

        self.axi = AxiMaster(AxiBus.from_prefix(dut, "axi"), dut.clk, dut.rst)
        self.axil = AxiLiteMaster(AxiLiteBus.from_prefix(dut, "axil"), dut.clk, dut.rst)

    async def cycle_reset(self):
        from cocotb.triggers import RisingEdge

        self.dut.rst.setimmediatevalue(0)
        await RisingEdge(self.dut.clk)
        await RisingEdge(self.dut.clk)
        self.dut.rst.value = 1
        await RisingEdge(self.dut.clk)
        await RisingEdge(self.dut.clk)
        self.dut.rst.value = 0
        await RisingEdge(self.dut.clk)
        await RisingEdge(self.dut.clk)
