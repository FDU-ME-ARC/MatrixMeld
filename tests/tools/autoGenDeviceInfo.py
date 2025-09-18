import os
import json
import argparse

class AutoGenDeviceInfo:
    def __init__(self, unit_num, unit_iob_regs,
                 unit_pe_address, unit_spm_address,
                 config_start_address, config_end_address,
                 reg_cfg_en, reg_exe_start, reg_exe_done):
        self.unit_num = unit_num
        self.unit_iob_regs = unit_iob_regs
        self.unit_pe_address = unit_pe_address
        self.unit_spm_address = unit_spm_address
        self.config_start_address = config_start_address
        self.config_end_address = config_end_address
        self.reg_cfg_en = reg_cfg_en
        self.reg_exe_start = reg_exe_start
        self.reg_exe_done = reg_exe_done

    def __repr__(self):
        return (
            f"DeviceInfo(\n"
            f"    unit_num={self.unit_num},\n"
            f"    unit_iob_regs={self.unit_iob_regs},\n"
            f"    unit_pe_address=0x{self.unit_pe_address:X},\n"
            f"    unit_spm_address=0x{self.unit_spm_address:X},\n"
            f"    config_start_address=0x{self.config_start_address:X},\n"
            f"    config_end_address=0x{self.config_end_address:X},\n"
            f"    reg_cfg_en={self.reg_cfg_en},\n"
            f"    reg_exe_start={self.reg_exe_start},\n"
            f"    reg_exe_done={self.reg_exe_done}\n"
            f")"
        )

def load_configs(reg_json_path = "", adg_json_path = ""):
    base_dir = os.path.dirname(os.path.abspath(__file__))

    if reg_json_path == "":
        reg_json_path = os.path.join(base_dir, "../../rtl/spec/axilite_spec.json")

    if adg_json_path == "":
        adg_json_path = os.path.join(base_dir, "../../rtl/spec/vitra_cgra_adg.json")

    with open(reg_json_path, "r") as f:
        reg_cfg = json.load(f)
    with open(adg_json_path, "r") as f:
        arch_cfg = json.load(f)

    unit_num = 1 
    unit_iob_regs = int(reg_cfg["iob_bank_num"]) // 8  #example：32 bank / 8 = 4
    unit_pe_address = 0x20000
    unit_spm_address = 0x10000

    ## compute config 
    config_start_address = arch_cfg["num_colum"] * 2 * arch_cfg["iob_spad_bank_size"]
    config_end_address = config_start_address + arch_cfg["cfg_spad_size"]

    reg_cfg_en = int(reg_cfg["reg_cfg_en"], 16)  # "0x2" -> 2
    reg_exe_start = int(reg_cfg["reg_exe_start"], 16)  # "0x7" -> 7
    reg_exe_done = int(reg_cfg["reg_exe_done"], 16)  # "0x8" -> 8

    return AutoGenDeviceInfo(
        unit_num=unit_num,
        unit_iob_regs=unit_iob_regs,
        unit_pe_address=unit_pe_address,
        unit_spm_address=unit_spm_address,
        config_start_address=config_start_address,
        config_end_address=config_end_address,
        reg_cfg_en=reg_cfg_en,
        reg_exe_start=reg_exe_start,
        reg_exe_done=reg_exe_done
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Load CGRA register/arch configs.")
    parser.add_argument("axil_reg_json", nargs="?", default="",
                        help="Path to register config JSON")
    parser.add_argument("adg_json", nargs="?", default="",
                        help="Path to arch config JSON")

    args = parser.parse_args()

    device1 = load_configs(args.axil_reg_json, args.adg_json)
    print("# Register device")
    print("device1 =", device1)
