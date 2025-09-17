from typing import Union, List, Optional, Dict, Any, Tuple, Callable
from dataclasses import dataclass
from enum import Enum, auto
import cocotb, logging, threading, struct, numpy, heapq, json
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
    cfg_spad_data_bytewidth: int ## @jhlou 20250904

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

    cfg_spad_data_bytewidth = arch_cfg["cfg_spad_data_width"]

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
        cfg_spad_data_bytewidth=cfg_spad_data_bytewidth, #@jhlou 20250904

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
        raise RuntimeError(f"wrong device config, with {device1}")

    # 创建并返回对象
    return device1


@dataclass
class DeviceData:
    address: int = 0
    size: int = 0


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
    config_ptrs: List[DeviceData]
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


### @jhlou 20250905
@dataclass
class _Task:
    uid: int
    type: "StreamFunction"
    data: Any
    depend_uid: int = -1
    def key(self):
        return (self.t, self.uid)

class DeviceStream:
    def __init__(
        self,
        runtime: "DeviceRuntime",
        stream_id: int,
        priority: int = 1,
        task_queue_size: int = 50,
        enable_prior_heap: bool = True
    ):
        self.runtime = runtime
        self.id = stream_id
        self.priority = priority

        self._inorder_queue = cocotb.queue.Queue(maxsize=task_queue_size)
        self._prior_heap = [] 
        self._enable_prior_heap = enable_prior_heap
        self.window_size = 10


        ### record last exe and apply id
        self._last_exe_finish_id = -1
        self._last_2nd_exe_finish_id = -1
        self._last_apply_id = -1
        self._last_config_id = -1
        self._last_d2h_id = -1

        self._running_task_id = set()  


        # self._distance_to_last_exe = -1
        # old queue
        # self._queue = cocotb.queue.Queue(maxsize=task_queue_size)

        self._running = False
        self._prior_running = False
        self._current_task = None
        self._handler: ResourceMappingHandler = ResourceMappingHandler(stream_id)
        self._completion_event = DeviceEvent()

        self._done: Dict[int, Dict[str, bool]] = {}

        self._next_uid = 1

        self._task_window: List[Tuple["StreamFunction", Any]] = []

    # --------- tool: generate new task ----------
    def _new_task(self, type: "StreamFunction", data: Any) -> _Task:
        uid = self._next_uid
        self._next_uid += 1
        self._done[uid] = {"prior": False, "inorder": False}
        return _Task(uid=uid, type=type, data=data)

    #---------- enqueue a task to inorder queue and prior heapq   -----------#
    async def _enqueue(self, 
            type: "StreamFunction", 
            data: Any, 
            may_prior: bool, 
            arg: Optional[int] = None):
        task = self._new_task(type, data)

        if(type == StreamFunction.APPLY):
            """APPLY depends on nothing. Can't be add to prior queue"""
            self._last_apply_id = task.uid
        elif(type == StreamFunction.CONFIG):
            """CONFIG depends on last APPLY and EXECUTION_FINISH"""
            if(self._last_exe_finish_id == -1):
                may_prior = False                

            task.depend_uid = max(self._last_apply_id, self._last_exe_finish_id, self._last_config_id)
            self._last_config_id = task.uid
        elif(type == StreamFunction.EXECUTION_START):
            """EXECUTION_START depends on last H2D"""
            task.depend_uid = task.uid - 1 
        elif(type == StreamFunction.EXECUTION_FINISH) :
            """EXECUTION_FINISH and depends on last EXECUTION_START"""
            """Can't be added to prior queue"""
            may_prior = False
            self._last_2nd_exe_finish_id = self._last_exe_finish_id
            self._last_exe_finish_id = task.uid

        elif(type == StreamFunction.MEMCPY_HOSTTODEVICE):
            """MEMCPY_HOSTTODEVICE(H2D) depends on last exe finish or last second exe finish ID"""
            if(arg == 2):
                task.depend_uid = self._last_2nd_exe_finish_id
            elif(arg == 1):
                task.depend_uid = self._last_exe_finish_id
            else:
                ### arg == 0
                task.depend_uid = task.uid - 1
                may_prior = False

        elif(type == StreamFunction.MEMCPY_DEVICETOHOST):
            """MEMCPY_DEVICETOHOST(D2H) can't be added to prior queue"""
            may_prior = False

        self.runtime.log.debug(f"[ENQUEUE] id {task.uid}, Type: {task.type}, prior {may_prior and self._enable_prior_heap}, depend id:{task.depend_uid}")

        await self._inorder_queue.put(task)
        if self._enable_prior_heap and may_prior:
            # await self._prior_heap.put(task)
            heapq.heappush(self._prior_heap, (task.uid, task.uid, task))
        self._start_processing()

    # -------------- API --------------
    async def apply(self, configs: List["DeviceConfig"]):
        """Apply enough resource for bunch of configs, each time only one config can be running"""
        """In order task"""
        # await self._queue.put((StreamFunction.APPLY, configs))
        # self._start_processing()
        await self._enqueue(StreamFunction.APPLY, configs, may_prior=False)

    async def config(self, config_id: int = 0):
        """Switch a configuration on device, ignore if it is the same as the previous time"""
        # await self._queue.put((StreamFunction.CONFIG, config_id))
        # self._start_processing()
        await self._enqueue(StreamFunction.CONFIG, config_id, may_prior=True, arg=None)

    async def memcpyHostToDevice(
        self,
        d_data: DeviceData,
        h_data: Union[bytearray, bytes, List, numpy.ndarray],
        size: Optional[int] = None,
        dtype: Optional[str] = None,
        depend_type : int = 0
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
        
        payload = (d_data, h_data, size, dtype)
        # H2D could be advanced
        await self._enqueue(StreamFunction.MEMCPY_HOSTTODEVICE, payload, may_prior=True, arg=depend_type)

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
        
        payload = (d_data, h_data, size, dtype)
        # D2H operations must not be performed ahead of schedule to avoid overwriting or read order issues.
        await self._enqueue(StreamFunction.MEMCPY_DEVICETOHOST, payload, may_prior=False)

    async def execution_start(self):
        """Add an execution start task to the stream"""
        """Could be advanced"""
        await self._enqueue(StreamFunction.EXECUTION_START, None, may_prior=True)

    async def execution_finish(self):
        """Wait for execution to finish"""
        """Could not be advanced"""
        await self._enqueue(StreamFunction.EXECUTION_FINISH, None, may_prior=False)

    async def release(self):
        """Release apply the applied resources, invalidate the handler"""
        # await self._queue.put((StreamFunction.EXECUTION_FINISH, None))
        # self._start_processing()
        await self._enqueue(StreamFunction.RELEASE, None, may_prior=False)

    async def wait_event(self, event: "DeviceEvent"):
        """Wait for an event before proceeding"""
        # await self._queue.put((StreamFunction.EVENT_WAIT, event))
        # self._start_processing()
        await self._enqueue(StreamFunction.EVENT_WAIT, event, may_prior=False)

    async def set_event(self, event: "DeviceEvent"):
        """Set an event at this point in the stream"""
        # await self._queue.put((StreamFunction.EVENT_SET, event))
        # self._start_processing()
        await self._enqueue(StreamFunction.EVENT_SET, event, may_prior=False)

    # -------------- schedule/run --------------
    def _start_processing(self):
        """Start processing the queue if not already running"""
        if not self._running and self._current_task is None:
            self._current_task = cocotb.start_soon(self._process_inorder())
            self._completion_event.clear()
        # prior worker will keep existing：just start it for one time
        if not self._prior_running:
            self._prior_running = True
            cocotb.start_soon(self._process_prior())

    async def synchronize(self):
        """Wait for all tasks in the stream to complete"""
        # await self._queue.join()
        # if self._current_task is not None:
        #     await self._completion_event.wait()
        if self._current_task is not None:
            await self._completion_event.wait()

        # make sure prior heap is empty
        while self._prior_heap:  # list
            await cocotb.triggers.Timer(2, units="ns")

    # -------------- prior worker --------------
    async def _process_prior(self):
        """out-of-order pre-execution"""
        while True:
            if not self._prior_heap:
                await cocotb.triggers.Timer(1, "ns")
                continue

            # get up to window_size tasks
            window = []
            for _ in range(min(self.window_size, len(self._prior_heap))):
                window.append(heapq.heappop(self._prior_heap))

            executed = False
            for idx, (_, _, task) in enumerate(window):
                depend_id = getattr(task, "depend_uid", None)
                # self.runtime.log.debug(f"check prior task: {task.uid}, Type: {task.type}, depend id:{task.depend_uid}, depend task:{self._done.get(depend_id, {})}")
                if depend_id is None \
                    or depend_id == -1 \
                    or self._done.get(depend_id, {}).get("inorder", False) \
                    or self._done.get(depend_id, {}).get("prior", False) \
                    or self._done.get(task.uid).get("inorder", False):
                    """
                    Conditions under which the task is considered executable:
                    1. depend_id is None       -> task has no dependency field at all.
                    2. depend_id == -1         -> task explicitly marks "no dependency".
                    3. dependency done inorder -> the prerequisite task has already completed in the in-order queue.
                    4. dependency done prior   -> the prerequisite task has already completed in the prior queue.
                    5. this task done inorder  -> this task itself has already been completed in-order,
                                                    so skip/ignore duplicate execution in prior.
                    """
                    
                    if not (task.uid in self._running_task_id) and not (self._done.get(task.uid).get("inorder", False)):
                        # if this task is not completed or runing by inorder, enable execute
                        self.runtime.log.debug(f"[PRIOR] self._running_task_id: {self._running_task_id}")
                        self._running_task_id.add(task.uid)
                        
                        self.runtime.log.debug(f"[PRIOR] Task: {task.type}  id: {task.uid}  depend_id: {depend_id}")
                        if task.type == StreamFunction.CONFIG:
                            await self.runtime._enable_config(self._handler, task.data)
                        elif task.type == StreamFunction.MEMCPY_HOSTTODEVICE:
                            await self.runtime._write_data(self._handler, *task.data)
                        elif task.type == StreamFunction.EXECUTION_START:
                            await self.runtime._start_execution(self._handler)

                        self._running_task_id.remove(task.uid)                        
                        executed = True

                    # self.runtime.log.debug(f"[PRIOR] Task: {task.type}  id: {task.uid}  done ")
                    self._mark_prior_done(task.uid)
                    
                    # remove executed task from window
                    window.pop(idx)
                    break

            # put remaining tasks back in heap, preserve original order
            for item in window:
                heapq.heappush(self._prior_heap, item)

            if not executed:
                # nothing could run, wait a bit
                await cocotb.triggers.Timer(1, "ns")

    def _mark_prior_done(self, uid: int):
        st = self._done.setdefault(uid, {"prior": False, "inorder": False})
        st["prior"] = True
        self._try_cleanup(uid)

    def _mark_inorder_done(self, uid: int):
        st = self._done.setdefault(uid, {"prior": False, "inorder": False})
        st["inorder"] = True
        self._try_cleanup(uid)

    def _try_cleanup(self, uid: int):
        st = self._done.get(uid)
        if st and st["prior"] and st["inorder"]:
            self._done.pop(uid, None)

    # -------------- in-order worker --------------
    async def _process_inorder(self):
        """Main queue executed in strict order"""
        self._running = True
        try:
            while not self._inorder_queue.empty():
                task = await self._inorder_queue.get()

                st = self._done.get(task.uid, {"prior": False, "inorder": False})
                self.runtime.log.debug(f"[INORDER] self._running_task_id: {self._running_task_id}")
                if st["prior"] or task.uid in self._running_task_id:
                    # already excuted in prior queue
                    self._mark_inorder_done(task.uid)
                    continue
                    
                self.runtime.log.debug(f"[INORDER] Task: {task.type}  id: {task.uid}")

                # executed in order
                self._running_task_id.add(task.uid)

                if task.type == StreamFunction.APPLY:
                    if self._handler.valid:
                        self.runtime._release_config(self._handler)
                    await self.runtime._apply_resource(self._handler, task.data)

                elif task.type == StreamFunction.CONFIG:
                    await self.runtime._enable_config(self._handler, task.data)

                elif task.type == StreamFunction.MEMCPY_HOSTTODEVICE:
                    await self.runtime._write_data(self._handler, *task.data)

                elif task.type == StreamFunction.MEMCPY_DEVICETOHOST:
                    await self.runtime._read_data(self._handler, *task.data)

                elif task.type == StreamFunction.EXECUTION_START:
                    await self.runtime._start_execution(self._handler)

                elif task.type == StreamFunction.EXECUTION_FINISH:
                    await self.runtime._finish_execution(self._handler)

                elif task.type == StreamFunction.RELEASE:
                    self.runtime._release_config(self._handler)

                elif task.type == StreamFunction.EVENT_WAIT:
                    await task.data.wait()

                elif task.type == StreamFunction.EVENT_SET:
                    task.data.set()

                # in-order done
                self._running_task_id.remove(task.uid)
                # self.runtime.log.debug(f"in-order done id: {task.uid}")
                self._mark_inorder_done(task.uid)

                # self._reschedule_prior_queue()

        finally:
            self._running = False
            self._current_task = None
            self._completion_event.set()

class DeviceManager:
    def __init__(self, device: DeviceInfo, id: int):
        """
        First-Fit
        Best-Fit
        """
        self.device = device
        self.device_id = id
        self.unit_num_idle = device.unit_num
        self.cfg_spm_idle = device.config_end_address - device.config_start_address
        self.lock = threading.Lock()

        # Keep the address increasing
        self.unit_occupy: List[DeviceData] = []
        self.unit_free_loc: List[DeviceData] = []
        self.unit_free_valid: bool = False
        self.cfg_occupy: List[DeviceData] = []
        self.cfg_free_loc: List[DeviceData] = []
        self.cfg_free_valid: bool = False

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

    def get_free_loc(
        self, occupy: List[DeviceData], start: int, end: int
    ) -> List[DeviceData]:
        free_loc = []
        prev_end = start

        for addr, size in occupy:
            if addr > prev_end:
                free_loc.append(DeviceData(prev_end, addr - prev_end))
            prev_end = addr + size

        if prev_end < end:
            free_loc.append(DeviceData(prev_end, end - prev_end))

        return free_loc

    def fit_configs(
        self, handler: ResourceMappingHandler, alg: str = "First-Fit"
    ) -> bool:
        """Allocate resources according to task requirements"""

        def update_loc(target: List[DeviceData], index: int, size: int):
            if size == target[index]:
                del target[index]
            else:
                target[index].size -= size

                # @jhlou 20250904: the access address should align with bus width.
                # Other place need fix?
                # target[index].address += size
                byte_width = self.device.cfg_spad_data_bytewidth
                # target[index].address += (int)((size * (byte_width/32) + byte_width - 1) / byte_width) * byte_width; 
                target[index].address += (int)(size * (byte_width/32))
                # end @jhlou 
            return

        if (
            handler.total_units > self.unit_num_idle
            or handler.config_total_size > self.cfg_spm_idle
        ):
            return False

        if alg == "First-Fit":
            alg_fit = self.fit_first_one
        elif alg == "Best-Fit":
            alg_fit = self.fit_first_one
        else:
            raise ValueError(
                f"DeviceManager wrong alg {alg}, please use (First-Fit,Best-Fit)"
            )

        with self.lock:
            if not self.unit_free_valid:
                self.unit_occupy.sort(key=lambda x: x.address)
                self.unit_free_loc = self.get_free_loc(
                    self.unit_occupy, 0, self.device.unit_num
                )
                self.unit_free_valid = True
            if not self.cfg_free_valid:
                self.cfg_occupy.sort(key=lambda x: x.address)
                self.cfg_free_loc = self.get_free_loc(
                    self.cfg_occupy,
                    self.device.config_start_address,
                    self.device.config_end_address,
                )
                self.cfg_free_valid = True

            handler.total_units = handler.max_iob_usage // self.device.unit_iob_regs
            # pe resource
            i1 = alg_fit(size=handler.total_units, free_location=self.unit_free_loc)
            if i1 == -1:
                return False

            # config spm resource
            cfg_ptrs = handler.config_ptrs[:]  # 浅拷贝，修改同步
            cfg_ptrs.sort(key=lambda x: x.size, reverse=True)  # 降序排序
            for ptr in cfg_ptrs:
                i2 = alg_fit(size=ptr.size, free_location=self.cfg_free_loc)
                if i2 == -1:
                    self.cfg_free_valid = False
                    return False
                ptr.address = self.cfg_free_loc[i2].address
                update_loc(self.cfg_free_loc, i2, ptr.size)
            pe_ptr = DeviceData(self.unit_free_loc[i1].address, handler.total_units)
            update_loc(self.unit_free_loc, i1, handler.total_units)

            self.unit_num_idle -= pe_ptr.size
            self.cfg_spm_idle -= handler.config_total_size
            self.unit_occupy.append(pe_ptr)
            self.cfg_occupy.extend(cfg_ptrs)
            handler.offset_units = pe_ptr.address
            handler.offset_iob_reg = pe_ptr.address * self.device.unit_iob_regs
            handler.offset_pe_address = pe_ptr.address * self.device.unit_pe_address
            handler.offset_spm_address = pe_ptr.address * self.device.unit_spm_address

            return True

        """Allocation failed"""
        return False

    def release_config(self, handler: ResourceMappingHandler):
        """Release allocated resources"""

        def remove_list1_from_list2(list1: List[DeviceData], list2: List[DeviceData]):
            i = j = 0
            n, m = len(list1), len(list2)
            # 使用两个指针遍历 list1 和 list2
            while i < n and j < m:
                if list1[i].address < list2[j].address:
                    i += 1  # list1 当前元素较小，移动 i
                elif list1[i].address > list2[j].address:
                    j += 1  # list2 当前元素较小，移动 j
                else:
                    # 找到相同元素，删除 list2[j]（或跳过）
                    list2.pop(j)  # 直接修改 list2
                    m -= 1  # 更新 list2 的长度
                    i += 1  # 移动 list1 指针
            return

        with self.lock:
            pe_ptr = DeviceData(handler.offset_units, handler.total_units)
            del self.unit_occupy[self.unit_occupy.index(pe_ptr)]
            cfg_ptrs = handler.config_ptrs[:]
            cfg_ptrs.sort(key=lambda x: x.address)
            self.cfg_occupy.sort(key=lambda x: x.address)
            remove_list1_from_list2(handler.config_ptrs, self.cfg_occupy)
            self.unit_free_valid = False
            self.cfg_free_valid = False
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


class DeviceRuntime:

    def __init__(self, dut, axi, axil, axi_size: int):
        self.dut = dut
        self.axi = axi
        self.axil = axil
        self.axi_size = axi_size

        self.log = logging.getLogger("test_runif")
        self.log.setLevel(logging.DEBUG)

        self._stream_ids: int = 0
        self._streams: Dict[int, DeviceStream] = {}
        self._device_managers: List[DeviceManager] = []
        self._apply_queue = myPriorityQueue(max_concurrent=1)
        cocotb.start_soon(self._apply_queue.process())

    def create_stream(
        self, priority: float = 1, task_queue_size: int = 100, enable_prior_heap = True
    ) -> DeviceStream:
        """Create a new stream for concurrent operations"""
        stream = DeviceStream(
            runtime=self,
            stream_id=self._stream_ids,
            priority=priority,
            task_queue_size=task_queue_size,
            enable_prior_heap = enable_prior_heap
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

    async def _apply_resource(
        self, handler: ResourceMappingHandler, configs: List[DeviceConfig]
    ):
        """find an idle device, and write configs to the device"""
        print("configs:", configs)
        handler.configs = configs
        handler.config_num = len(configs)
        handler.max_iob_usage = max([len(x.iob_en) for x in configs])
        handler.config_total_size = 0
        handler.config_ptrs.clear()
        for x in configs:
            handler.config_ptrs.append(DeviceData(address=0, size=len(x.config_values)))
            handler.config_total_size += len(x.config_values)
        handler.apply_time = get_sim_time(units="ns")
        stream1 = self._streams[handler.stream_id]
        # 目前默认分配到设备0
        event1 = self._apply_queue.put(
            priority=-stream1.priority,  # 优先级越大越重要
            task=self._device_managers[0].fit_configs,
            task_param=(handler, "First-Fit"),
        )
        await event1.wait()

        """Allocation successful"""
        handler.run_time = get_sim_time(units="ns")
        handler.valid = True

        self.log.debug(f"handler: {handler}")

        for config, ptr in zip(handler.configs, handler.config_ptrs):
            cfg_bytes = self._ConvertConfigToByteArray(
                config.config_values, handler.offset_pe_address
            )
            await self._axi_write(address=ptr.address, data_bytes=cfg_bytes)
        return

    # TODO
    async def _enable_config(self, handler: ResourceMappingHandler, id: int):
        """Switch a configuration on the device"""
        # TODO preempt
        if handler.config_id_current == id:
            return

        if id > handler.config_num or id < 0:
            self.log.debug(handler)
            raise RuntimeError(
                f"config id ({id}) is out of range, with total config num {handler.config_num}"
            )

        handler.config_id_current = id

        config_ptr = handler.config_ptrs[id]
        device = self._device_managers[handler.device_id].device
        base_addr = config_ptr.address - device.config_start_address
        cfg_num = config_ptr.size // 3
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

    async def _write_data(
        self,
        handler: ResourceMappingHandler,
        d_data: DeviceData,
        h_data: Union[bytearray, List, numpy.ndarray],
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
            raise RuntimeError(
                f"stream{handler.stream_id} write h_data size overflow, with {size1} > {d_data.size}"
            )

        await self._axi_write(
            address=d_data.address + handler.offset_spm_address, data_bytes=h_bytes
        )

        return

    async def _read_data(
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
            raise RuntimeError(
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

    async def _rearrange_memcpy(
        self, handler: ResourceMappingHandler, tasks: List[Tuple[StreamFunction, Any]]
    ):
        """Advance conflict free memcpyHostToDevice"""
        task_done = numpy.zeros(len(tasks), dtype=numpy.int8)
        if handler.running:
            # 仅当正在执行时提前传输才有效
            dataptrs = handler.configs[handler.config_id_current].data_ptr
            for i, task in enumerate(tasks):
                if (
                    task[0] == StreamFunction.MEMCPY_HOSTTODEVICE
                    and task[1][0] not in dataptrs
                ):
                    await self._write_data(handler, *task[1])
                    task_done[i] = 1
            await self._finish_execution(handler)

        self.log.debug(f"stream id: {handler.stream_id}  task state: {task_done}")
        # self.log.debug(f"tasks: {[i[0] for i in tasks]}")
        # self.log.debug(f"tasks: {tasks}")

        for i, task in enumerate(tasks):
            if task_done[i] == 0:
                if task[0] == StreamFunction.CONFIG:
                    await self._enable_config(handler, task[1])
                elif task[0] == StreamFunction.MEMCPY_HOSTTODEVICE:
                    await self._write_data(handler, *task[1])
                elif task[0] == StreamFunction.MEMCPY_DEVICETOHOST:
                    await self._read_data(handler, *task[1])
                else:
                    raise RuntimeError(
                        f"Unsupported task type{task[0]} in stream {handler.stream_id} rearrange_memcpy process"
                    )

    # TODO
    async def _start_execution(self, handler: ResourceMappingHandler):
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
    async def _finish_execution(self, handler: ResourceMappingHandler):
        """Wait until execution finished"""

        reg_exe_done = self._device_managers[handler.device_id].device.reg_exe_done

        # wait until exe is done
        rbyte = await self.axil.read_byte(reg_exe_done)

        while rbyte != 1:
            rbyte = await self.axil.read_byte(reg_exe_done)
            await cocotb.triggers.Timer(2, units="ns")

        handler.running = False
        self.log.debug("finish execution")

        return

    def _release_config(self, handler: ResourceMappingHandler):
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
