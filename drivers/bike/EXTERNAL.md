# External dependency: BikeBench (not redistributed)

The BIKE problem uses the BikeBench benchmark:

- Code: https://github.com/Lyleregenwetter/BikeBench at commit
  `0198754f1c157778519461eed92f6dbd25f1fb1b`.
  The repository has **no licence**, so its code is **not redistributed** here.
- Data: CC BY-NC-SA 4.0, Harvard Dataverse, doi:10.7910/DVN/BSJSM6
  (not redistributed here).

The experiments load an exported module `bike_f.pt` built from that commit.
It is not included in this repository. Expected checksum:

    sha256  f7b09c999e66aa1fb346a9bfaec5fa9e89b9d13e946d0780ef92260a6bb396ce  bike_f.pt

To regenerate it, clone BikeBench at the commit above, obtain the data from
the Dataverse record, and run `drivers/bike/export_bike.py`.
