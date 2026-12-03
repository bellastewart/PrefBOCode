#!/bin/bash
set -x
cd /pscratch/sd/i/istewart/prefbo_runs/drivers/bike
hostname
/pscratch/sd/i/istewart/envs/bikebench/bin/python -I export_bike.py
/pscratch/sd/i/istewart/envs/prefbo/bin/python -I check_prefbo_load.py
