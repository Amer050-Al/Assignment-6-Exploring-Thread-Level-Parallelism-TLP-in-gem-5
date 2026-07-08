# config.py
import m5
from m5.objects import *
import argparse
import os

def build_system(num_cores, op_lat, issue_lat):
    system = System()
    system.clk_domain = SrcClockDomain()
    system.clk_domain.clock = "1GHz"
    system.clk_domain.voltage_domain = VoltageDomain()

    system.mem_mode = "timing"
    system.mem_ranges = [AddrRange("512MB")]

    system.cpu = [MinorCPU() for _ in range(num_cores)]

    # L1 caches (per core)
    for cpu in system.cpu:
        cpu.icache = Cache(size="32kB", assoc=2, tag_latency=2, data_latency=2, response_latency=2)
        cpu.dcache = Cache(size="32kB", assoc=2, tag_latency=2, data_latency=2, response_latency=2)
        cpu.icache.connectCPU(cpu)
        cpu.dcache.connectCPU(cpu)

    # Shared L2 cache and bus
    system.membus = SystemXBar()
    system.l2cache = Cache(size="256kB", assoc=8, tag_latency=4, data_latency=4, response_latency=4)
    system.l2cache.connectBus(system.membus)

    for cpu in system.cpu:
        cpu.icache.connectBus(system.membus)
        cpu.dcache.connectBus(system.membus)

    # Memory controller
    system.mem_ctrl = DDR3_1600_8x8()
    system.mem_ctrl.range = system.mem_ranges[0]
    system.mem_ctrl.port = system.membus.mem_side_ports

    # Workload process
    process = Process()
    process.cmd = ["./daxpy-mt", str(num_cores)]
    system.cpu[0].workload = process
    system.cpu[0].createThreads()

    system.workload = SEWorkload.init_compatible(process.cmd[0])

    # Note: FloatSimdFU parameters (opLat, issueLat) are set in gem5 source file
    # MinorDefaultFUPool.py – see separate description below.
    return system

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--threads", type=int, default=2, help="Number of cores/threads")
    parser.add_argument("--op_lat", type=int, default=2, help="FloatSimd opLat")
    parser.add_argument("--issue_lat", type=int, default=5, help="FloatSimd issueLat")
    args = parser.parse_args()

    print(f"Simulating: threads={args.threads}, opLat={args.op_lat}, issueLat={args.issue_lat}")

    system = build_system(args.threads, args.op_lat, args.issue_lat)
    root = Root(full_system=False, system=system)
    m5.instantiate()

    print("Beginning simulation...")
    exit_event = m5.simulate()
    print(f"Exited @ tick {m5.curTick()} because {exit_event.getCause()}")

if __name__ == "__main__":
    main()
