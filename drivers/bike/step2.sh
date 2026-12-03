#!/bin/bash
cd /pscratch/sd/i/istewart/prefbo_runs/drivers/bike
hostname; date
/pscratch/sd/i/istewart/envs/prefbo/bin/python -B screen_bike.py /pscratch/sd/i/istewart/prefbo_runs/workcopies/v11_bike /pscratch/sd/i/istewart/prefbo_runs/drivers/bike/screen_rows.json
date
