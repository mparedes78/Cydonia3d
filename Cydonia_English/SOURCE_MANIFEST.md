# Source manifest
All hashes are SHA-256 of the previously downloaded local bytes. The actual observation products remain independently downloadable.
| Product | Source | SHA-256 |
|---|---|---|
| THEMIS V54642014 EQR browse PNG | [ASU viewer](https://viewer.mars.asu.edu/viewer/themis/V54642014), [PNG](https://static.mars.asu.edu/pds/ODTGEO_v2/browse/odtbws2_0050/v546xxbws2/V54642014EQR.png) | 83c25eeca2547b11c4db10fb76928a8951f3401cbd17d58a5be1b42d392cf17f |
| HRSC H3253_0000_DT4 | [ESA archive via PDS](https://pds-geosciences.wustl.edu/mex/mex-m-hrsc-5-refdr-dtm-v1/mexhrs_2001/data/3253/h3253_0000_dt4.img) | 861fd7bf80d9a185136593b1d1b2636a94d6316193e56da7bd47282ec2cc7fd7 |
| HiRISE DTEED_080970_2210_080535_2210_A01 | [DTM product](https://www.uahirise.org/dtm/ESP_080970_2210), [IMG](https://hirise-pds.lpl.arizona.edu/PDS/DTM/ESP/ORB_080900_080999/ESP_080970_2210_ESP_080535_2210/DTEED_080970_2210_080535_2210_A01.IMG) | 3d325768738dd54ea642cdc6339e67c0daeb9a3d73450f958bc21646f2c30a60 |
| ESP_080970_2210_RED_D_01_ORTHO.JP2 | [Orthophoto](https://hirise-pds.lpl.arizona.edu/PDS/DTM/ESP/ORB_080900_080999/ESP_080970_2210_ESP_080535_2210/ESP_080970_2210_RED_D_01_ORTHO.JP2) | 8154d3a1c6430fb1e650aa37ee1890c173b22ce04b9fbb97d73952df8b2a2a81 |
| JPL Horizons response | [Horizons](https://ssd.jpl.nasa.gov/horizons/); exact query and raw response included in baseline/solar | 4e768ce8a3f1489b19549128bcbe28d49139942b813b98d6cf3077b6a36af31b |

HRSC: 1586 × 7141, signed 16-bit, sinusoidal, sphere-relative heights, nodata -32768. HiRISE: 3014 × 3157, float32, approximately 2 m grid; stereo observations dated 2023-10-01 and 2023-11-04. Crop minimum -4272.81201171875 m and maximum -3893.00732421875 m in the original product datum. Grid spacing is not vertical accuracy. Verify vertical datums, map projection and error metadata before inter-product measurements.
