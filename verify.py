"""Verify every coefficient of a bilinear matrix product using exact arithmetic.

    python3 verify.py                       # all published coefficients
    python3 verify.py --kernel ./kernel --jobs 3  # optional C++ acceleration
    python3 verify.py --mmc                 # current MMC JSON, including .gz
    python3 verify.py --blocks              # the 434 block release schemes
    python3 verify.py --projected           # all 43 projected grid schemes
    python3 verify.py --two-factor          # 184 products, its source and four consequences
    python3 verify.py --nodes              # 4x5x25, its five sums and 4x6x36
    python3 verify.py --block-sums         # four sums with first dimension 3
    python3 verify.py --grouped           # 33 grouped products and three sums
    python3 verify.py --shortened         # shortened blocks and three sums
    python3 verify.py --grid               # 3x4x9 and its 62 consequences
    python3 verify.py --interpolation       # only the 12 interpolation and restriction schemes
    python3 verify.py --cyclic              # all cyclic schemes, restrictions and sums
    python3 verify.py --restrictions        # 16 structured restrictions and one sum
    python3 verify.py --large               # seven cyclic schemes with n > 32
    python3 verify.py --seeds               # also check the 70 auxiliary schemes
    python3 verify.py schemes/4x4x6_72.txt  # one or more named files

This program imports no code from the construction and reads no metadata
from the generator. The expected dimensions and term counts are fixed here.
"""
import argparse
import gzip
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
import json
from math import lcm, prod
from pathlib import Path
import re
import struct
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TRIANGLES = ((4, 4, 6, 72), (4, 4, 16, 187), (4, 4, 26, 302))
# Fixed specifications (m, k, n, products) and expected least common
# denominators, independent of all file headers and of the MMC index.
NODES = {
    (4, 5, 25, 360): 230400,
    (4, 5, 27, 392): 230400,
    (4, 5, 28, 407): 230400,
    (4, 5, 29, 421): 230400,
    (4, 5, 30, 436): 230400,
    (4, 5, 31, 450): 230400,
    (4, 6, 36, 614): 11059200,
}
BLOCK_SUMS = {
    (3, 10, 16, 349): 8,
    (3, 10, 25, 549): 64,
    (3, 11, 25, 585): 1,
    (3, 21, 25, 1134): 64,
}
GROUPED = {
    (8, 9, 22, 989): 8,
    (8, 9, 23, 1020): 8,
    (8, 9, 25, 1110): 8,
    (8, 10, 23, 1163): 8,
    (8, 13, 17, 1122): 8,
    (8, 13, 18, 1158): 8,
    (8, 13, 19, 1251): 8,
    (8, 13, 20, 1307): 2,
    (8, 14, 18, 1254): 8,
    (8, 14, 23, 1603): 2,
    (8, 14, 24, 1645): 1,
    (8, 14, 28, 1916): 2,
    (8, 15, 17, 1275): 2,
    (8, 15, 19, 1422): 2,
    (8, 15, 22, 1622): 1,
    (8, 15, 23, 1683): 1,
    (8, 15, 25, 1815): 1,
    (8, 16, 17, 1346): 2,
    (8, 16, 23, 1802): 2,
    (8, 16, 27, 2070): 468720,
    (8, 17, 20, 1664): 1,
    (8, 17, 21, 1740): 2,
    (8, 17, 23, 1915): 8,
    (8, 17, 27, 2226): 468720,
    (8, 17, 28, 2295): 8,
    (8, 18, 22, 1911): 8,
    (8, 19, 20, 1847): 1,
    (8, 19, 32, 2915): 2,
    (8, 21, 21, 2130): 8,
    (8, 21, 28, 2790): 1,
    (8, 21, 32, 3165): 2,
    (8, 24, 27, 3045): 40,
    (8, 25, 27, 3201): 120,
    (16, 17, 24, 3731): 50400,
    (19, 20, 28, 5761): 311040,
    (21, 21, 28, 6592): 5820416,
}
SHORTENED = {
    (5, 28, 30, 2660): 16,
    (7, 9, 27, 1098): 468720,
    (7, 12, 27, 1416): 2812320,
    (7, 16, 27, 1888): 2812320,
    (7, 27, 27, 3117): 468720,
    (8, 11, 27, 1464): 2812320,
    (9, 23, 27, 3172): 1874880,
    (9, 24, 25, 3068): 3749760,
    (9, 24, 26, 3140): 3749760,
    (9, 25, 26, 3374): 3749760,
    (9, 26, 26, 3487): 3749760,
    (9, 26, 32, 4298): 3749760,
    (11, 18, 27, 3130): 1874880,
    (12, 17, 27, 3144): 1874880,
    (12, 18, 25, 3068): 1874880,
    (12, 18, 26, 3140): 1874880,
    (13, 14, 32, 3403): 1,
    (14, 14, 31, 3463): 1,
    (16, 18, 20, 3294): 2,
    (16, 18, 26, 4230): 468720,
    (16, 24, 29, 6078): 12960,
}
GRID = {
    (3, 4, 9, 80): 468720,
    (3, 4, 11, 100): 468720,
    (3, 4, 15, 134): 468720,
    (3, 4, 16, 143): 468720,
    (3, 4, 19, 170): 468720,
    (3, 4, 21, 188): 468720,
    (3, 4, 22, 197): 468720,
    (3, 4, 23, 206): 468720,
    (3, 8, 9, 160): 468720,
    (3, 8, 26, 458): 468720,
    (3, 9, 9, 182): 468720,
    (3, 9, 11, 221): 468720,
    (3, 9, 15, 299): 468720,
    (3, 9, 19, 379): 468720,
    (3, 9, 28, 553): 9374400,
    (3, 9, 32, 633): 9374400,
    (3, 10, 21, 461): 9374400,
    (3, 11, 16, 383): 468720,
    (3, 11, 19, 459): 468720,
    (3, 11, 22, 531): 468720,
    (3, 11, 28, 652): 468720,
    (3, 14, 15, 464): 468720,
    (3, 15, 23, 755): 468720,
    (3, 15, 28, 900): 468720,
    (3, 16, 18, 623): 468720,
    (3, 16, 25, 863): 468720,
    (3, 16, 28, 959): 468720,
    (3, 18, 19, 743): 468720,
    (3, 18, 20, 783): 468720,
    (3, 18, 22, 863): 468720,
    (3, 18, 23, 898): 468720,
    (3, 18, 28, 1072): 46872000,
    (3, 18, 31, 1192): 46872000,
    (3, 19, 26, 1065): 468720,
    (3, 19, 28, 1146): 468720,
    (3, 20, 21, 908): 468720,
    (3, 22, 28, 1301): 468720,
    (3, 23, 28, 1379): 46872000,
    (3, 24, 32, 1625): 9374400,
    (4, 7, 9, 184): 2812320,
    (4, 7, 17, 345): 2812320,
    (4, 9, 23, 560): 468720,
    (4, 9, 27, 664): 2812320,
    (4, 15, 23, 902): 468720,
    (4, 19, 27, 1318): 468720,
    (4, 21, 27, 1437): 668863440,
    (8, 9, 27, 1200): 468720,
    (9, 11, 27, 1621): 468720,
    (9, 24, 27, 3200): 3749760,
    (9, 24, 29, 3520): 79483662720,
    (9, 25, 27, 3443): 3749760,
    (9, 26, 27, 3560): 3749760,
    (9, 27, 27, 3736): 18748800,
    (9, 27, 29, 4018): 3749760,
    (9, 27, 32, 4400): 3749760,
    (12, 18, 27, 3200): 1874880,
    (12, 18, 29, 3515): 6413964480,
    (12, 20, 27, 3668): 1874880,
    (14, 18, 27, 3884): 94806319256113359948480,
    (16, 18, 27, 4320): 468720,
    (16, 21, 27, 5040): 937440,
    (16, 27, 27, 6400): 3543523200,
    (21, 27, 27, 8248): 8358117546240,
}
INTERPOLATION = {
    (3, 4, 10, 90): 144,
    (3, 5, 15, 165): 2160,
    (3, 6, 20, 265): 43200,
    (3, 6, 21, 273): 43200,
    (3, 7, 27, 411): 1512000,
    (3, 7, 28, 420): 1512000,
    (3, 8, 32, 566): 21168000,
    (4, 5, 32, 463): 259200,
    (6, 6, 6, 151): 216,
    (6, 10, 10, 395): 8640,
    (6, 15, 15, 855): 1036800,
    (10, 10, 20, 1220): 1036800,
}
LARGE = (
    (3, 6, 56, 728), (4, 5, 60, 840), (4, 6, 70, 1155),
    (4, 7, 80, 1520), (5, 6, 84, 1680), (5, 7, 48, 1104),
    (6, 7, 112, 3024),
)
CYCLIC_BASE = (
    (3, 5, 24, 264), (3, 7, 16, 240), (3, 11, 24, 552), (3, 15, 32, 992),
    (4, 9, 20, 480), (4, 14, 30, 1095), (5, 11, 24, 840), (6, 6, 14, 329),
    (6, 13, 28, 1344), (7, 7, 16, 496), (7, 15, 32, 2016), (8, 8, 18, 711),
    (9, 9, 20, 980), (10, 10, 22, 1309), (11, 11, 24, 1704),
    (13, 13, 28, 2716), (14, 14, 30, 3345),
) + LARGE
COLUMN_CUTS = (
    (3, 11, 23, 549), (3, 15, 31, 989), (5, 11, 23, 837),
    (7, 7, 15, 493), (13, 13, 27, 2713),
)
STRUCTURED_CUTS = (
    (3, 8, 17, 298), (3, 10, 23, 501), (3, 14, 31, 925),
    (4, 8, 19, 426), (4, 10, 21, 573), (5, 6, 13, 274),
    (5, 10, 23, 763), (5, 12, 25, 976), (5, 13, 26, 1122),
    (6, 7, 15, 425), (7, 8, 17, 622), (7, 14, 31, 1881),
    (9, 10, 21, 1178), (10, 11, 23, 1549), (11, 11, 23, 1700),
    (13, 14, 29, 3106),
)
COLUMN_SUM = (3, 8, 31, 548)
RESTRICTIONS = STRUCTURED_CUTS + (COLUMN_SUM,)
SUMS = {(3, 7, 25, 381): 1, (3, 7, 26, 397): 8, COLUMN_SUM: 64}
CYCLIC = CYCLIC_BASE + COLUMN_CUTS + STRUCTURED_CUTS + tuple(SUMS)
TERNARY = frozenset(CYCLIC_BASE + COLUMN_CUTS + STRUCTURED_CUTS + ((3, 7, 25, 381),))
TERNARY = TERNARY.union({(3, 11, 25, 585), (13, 14, 32, 3403), (14, 14, 31, 3463)})
ORIGINAL = (TRIANGLES + tuple(INTERPOLATION) + CYCLIC + tuple(GRID) + tuple(NODES)
          + tuple(SHORTENED) + tuple(GROUPED) + tuple(BLOCK_SUMS))
SEEDS = {
    (2, 4, 4, 26): 6, (4, 4, 11, 129): 1,
    (3, 3, 4, 29): 1,
    (3, 9, 10, 200): 64,
    (16, 16, 17, 2385): 50400,
    (19, 20, 20, 3914): 311040,
    (20, 21, 21, 4462): 5820416,
    (2, 3, 5, 25): 1,
    (2, 4, 7, 45): 1,
    (2, 4, 8, 51): 1,
    (2, 4, 9, 58): 1,
    (2, 5, 5, 40): 1,
    (2, 5, 6, 47): 1,
    (2, 5, 7, 55): 1,
    (2, 5, 9, 71): 1,
    (2, 6, 6, 56): 1,
    (2, 6, 8, 74): 1,
    (2, 6, 9, 83): 10,
    (2, 7, 7, 75): 1,
    (2, 7, 8, 85): 1,
    (2, 7, 9, 96): 3,
    (3, 3, 7, 49): 1,
    (3, 4, 8, 73): 1,
    (3, 5, 5, 58): 1,
    (3, 5, 7, 79): 1,
    (3, 7, 7, 111): 1,
    (2, 4, 6, 39): 1,
    (2, 6, 7, 65): 1,
    (2, 8, 9, 108): 2,
    (2, 9, 10, 134): 2,
    (3, 3, 5, 36): 1,
    (3, 4, 8, 75): 9,
    (2, 3, 3, 15): 1,
    (2, 3, 4, 20): 1,
    (2, 3, 11, 55): 1,
    (2, 9, 24, 320): 6783040,
    (2, 11, 12, 193): 2,
    (2, 12, 16, 275): 1,
    (2, 12, 18, 315): 212102,
    (2, 18, 27, 684): 6270259210060407404,
    (3, 3, 9, 63): 1,
    (3, 3, 11, 76): 1,
    (3, 4, 11, 104): 1,
    (3, 5, 6, 68): 1,
    (3, 5, 9, 102): 1,
    (4, 4, 9, 104): 12960,
    (4, 7, 8, 161): 1,
    (4, 15, 20, 768): 8,
    (4, 19, 24, 1148): 1,
    (4, 21, 23, 1211): 497,
    (4, 21, 24, 1249): 1427,
    (5, 9, 24, 716): 64,
    (21, 23, 23, 5600): 25344,
    (2, 4, 5, 32): 2, (3, 4, 5, 47): 1, (4, 4, 5, 61): 1,
    (4, 5, 5, 76): 1, (4, 5, 6, 90): 1,
    (4, 4, 10, 115): 1, (3, 3, 6, 40): 8, (3, 4, 6, 54): 1,
    (3, 4, 7, 63): 2, (3, 7, 9, 141): 1, (3, 8, 14, 250): 64,
    (2, 9, 11, 147): 1, (2, 9, 16, 213): 3,
}
# The file name distinguishes variants with identical dimensions and counts.
TWO_FACTOR = {
    (4, 4, 16, 184): 132,
    (4, 4, 25, 288): 1320,
    (4, 4, 26, 299): 132,
    (4, 4, 32, 368): 132,
    (8, 8, 32, 1288): 132,
}
TWO_FACTOR_INPUT = "scheme_4x4x16_rank184.txt"
SEED_VARIANTS = {
    "2x3x3_15_interp.txt": ((2, 3, 3, 15), 2),
    TWO_FACTOR_INPUT: ((4, 4, 16, 184), 266112),
    "3x4x8_75_ZT.txt": ((3, 4, 8, 75), 1),
    "3x4x8_73_Lille.txt": ((3, 4, 8, 73), 784485),
}
DENOMINATORS = {**dict.fromkeys(TRIANGLES, 4), **INTERPOLATION, **GRID, **NODES, **SHORTENED, **GROUPED,
                **BLOCK_SUMS, **SEEDS, **dict.fromkeys(TERNARY, 1), **SUMS}


# Latest cost for each new or revised format and the LCM of the
# denominators. These constants do not come from the files being tested.
BLOCKS = {
    (3, 8, 17, 296): 1,
    (3, 8, 19, 336): 1,
    (3, 8, 20, 351): 8,
    (3, 8, 21, 369): 1,
    (3, 8, 22, 386): 1,
    (3, 8, 23, 404): 8,
    (3, 8, 24, 422): 2,
    (3, 8, 25, 441): 8,
    (3, 8, 26, 456): 468720,
    (3, 8, 27, 476): 1,
    (3, 8, 28, 493): 64,
    (3, 8, 29, 510): 64,
    (3, 8, 30, 529): 468720,
    (3, 8, 31, 546): 64,
    (3, 8, 32, 564): 468720,
    (3, 10, 23, 492): 1,
    (3, 10, 24, 522): 1,
    (3, 10, 25, 542): 1,
    (3, 10, 26, 561): 8,
    (3, 10, 27, 582): 144,
    (3, 10, 28, 606): 1,
    (3, 10, 29, 626): 8,
    (3, 10, 30, 649): 8,
    (3, 10, 31, 672): 144,
    (3, 10, 32, 692): 64,
    (3, 11, 17, 412): 8,
    (3, 12, 17, 449): 144,
    (3, 13, 17, 486): 2160,
    (3, 13, 23, 648): 8,
    (3, 13, 26, 736): 8,
    (3, 14, 23, 698): 468720,
    (3, 14, 31, 912): 1,
    (3, 14, 32, 954): 1,
    (3, 15, 17, 557): 1,
    (3, 15, 19, 625): 1,
    (3, 15, 20, 654): 8,
    (3, 15, 21, 688): 1,
    (3, 15, 22, 720): 8,
    (3, 15, 23, 747): 2160,
    (3, 16, 23, 795): 43200,
    (3, 17, 17, 637): 64,
    (3, 17, 23, 843): 1,
    (3, 17, 31, 1121): 8,
    (3, 18, 23, 896): 8,
    (3, 18, 31, 1189): 468720,
    (3, 19, 22, 911): 8,
    (3, 19, 24, 974): 2,
    (3, 19, 25, 1026): 8,
    (3, 19, 26, 1063): 468720,
    (3, 19, 27, 1103): 8,
    (3, 19, 28, 1144): 468720,
    (3, 19, 29, 1186): 2160,
    (3, 19, 30, 1228): 8,
    (3, 19, 31, 1255): 1,
    (3, 20, 22, 957): 8,
    (3, 20, 23, 984): 1,
    (3, 20, 26, 1119): 8,
    (3, 20, 30, 1287): 2,
    (3, 20, 31, 1319): 43200,
    (3, 21, 24, 1074): 1,
    (3, 21, 25, 1127): 1,
    (3, 21, 26, 1168): 8,
    (3, 21, 27, 1210): 144,
    (3, 21, 29, 1304): 8,
    (3, 21, 30, 1347): 43200,
    (3, 21, 31, 1381): 1512000,
    (3, 23, 30, 1476): 1,
    (3, 23, 32, 1556): 468720,
    (3, 24, 30, 1526): 2,
    (3, 25, 31, 1637): 8,
    (3, 25, 32, 1684): 64,
    (3, 28, 31, 1824): 1,
    (3, 29, 32, 1946): 1,
    (4, 8, 19, 419): 1,
    (4, 8, 21, 470): 1,
    (4, 8, 23, 514): 60,
    (4, 8, 25, 559): 1,
    (4, 8, 27, 599): 1,
    (4, 8, 29, 643): 2,
    (4, 8, 31, 691): 1,
    (4, 10, 21, 570): 1,
    (4, 10, 25, 685): 1,
    (4, 10, 29, 794): 2,
    (4, 10, 30, 820): 1,
    (4, 10, 31, 848): 2,
    (5, 6, 13, 270): 1,
    (5, 8, 17, 472): 468720,
    (5, 8, 18, 494): 468720,
    (5, 8, 19, 526): 468720,
    (5, 8, 20, 552): 144,
    (5, 8, 22, 610): 468720,
    (5, 8, 31, 854): 468720,
    (5, 10, 23, 754): 1,
    (5, 10, 25, 833): 1,
    (5, 10, 26, 868): 1,
    (5, 10, 27, 900): 1,
    (5, 10, 28, 932): 1,
    (5, 10, 29, 970): 1,
    (5, 10, 30, 1008): 1,
    (5, 10, 31, 1038): 2,
    (5, 10, 32, 1076): 1,
    (5, 12, 17, 688): 8,
    (5, 12, 25, 972): 1,
    (5, 13, 26, 1114): 1,
    (5, 13, 27, 1173): 468720,
    (5, 14, 25, 1168): 1,
    (5, 14, 32, 1464): 1,
    (5, 16, 18, 952): 1,
    (5, 16, 21, 1106): 2,
    (5, 17, 25, 1403): 1,
    (5, 18, 20, 1184): 8,
    (5, 18, 22, 1290): 8,
    (5, 19, 22, 1378): 8,
    (5, 20, 21, 1380): 24,
    (5, 20, 22, 1437): 211344,
    (5, 21, 22, 1509): 8,
    (5, 21, 30, 1988): 24,
    (5, 21, 31, 2093): 24,
    (5, 21, 32, 2153): 24,
    (5, 22, 27, 1920): 468720,
    (5, 22, 28, 1978): 8,
    (5, 27, 30, 2580): 8,
    (5, 28, 29, 2594): 96,
    (5, 28, 30, 2658): 3,
    (6, 7, 15, 420): 1,
    (6, 7, 19, 541): 468720,
    (6, 7, 20, 567): 144,
    (6, 7, 21, 599): 468720,
    (6, 7, 22, 625): 144,
    (6, 7, 32, 899): 468720,
    (6, 8, 16, 509): 468720,
    (6, 8, 17, 539): 468720,
    (6, 8, 19, 600): 468720,
    (6, 16, 19, 1149): 6,
    (6, 19, 22, 1566): 211344,
    (6, 21, 31, 2290): 8,
    (6, 21, 32, 2380): 8,
    (6, 22, 23, 1852): 211344,
    (6, 24, 31, 2619): 8,
    (6, 24, 32, 2718): 8,
    (6, 25, 27, 2437): 8,
    (6, 25, 30, 2660): 8,
    (6, 26, 27, 2545): 40,
    (6, 27, 31, 2948): 40,
    (6, 27, 32, 3065): 24,
    (6, 28, 31, 3090): 1,
    (6, 28, 32, 3180): 1,
    (6, 30, 31, 3277): 8,
    (6, 31, 32, 3534): 1,
    (6, 32, 32, 3633): 1,
    (7, 7, 10, 344): 8,
    (7, 7, 11, 375): 8,
    (7, 7, 12, 400): 8,
    (7, 8, 11, 421): 4,
    (7, 8, 12, 450): 4,
    (7, 8, 13, 494): 4,
    (7, 8, 17, 616): 1,
    (7, 8, 18, 656): 2812320,
    (7, 8, 19, 698): 2812320,
    (7, 8, 20, 730): 144,
    (7, 8, 25, 922): 8,
    (7, 8, 29, 1066): 4,
    (7, 8, 30, 1106): 468720,
    (7, 9, 22, 894): 144,
    (7, 9, 27, 1089): 232,
    (7, 10, 22, 1007): 144,
    (7, 10, 27, 1221): 2812320,
    (7, 10, 29, 1321): 2812320,
    (7, 11, 16, 816): 1,
    (7, 11, 18, 893): 8,
    (7, 11, 19, 954): 24,
    (7, 11, 21, 1048): 6,
    (7, 11, 27, 1327): 2812320,
    (7, 12, 28, 1479): 2812320,
    (7, 13, 17, 1022): 4,
    (7, 13, 20, 1185): 8,
    (7, 13, 21, 1241): 8,
    (7, 13, 22, 1293): 8,
    (7, 13, 23, 1349): 8,
    (7, 13, 27, 1566): 2812320,
    (7, 14, 31, 1868): 1,
    (7, 15, 17, 1161): 1,
    (7, 16, 22, 1546): 8,
    (7, 16, 27, 1884): 2812320,
    (7, 16, 28, 1950): 24,
    (7, 20, 22, 1938): 1,
    (7, 20, 28, 2430): 120,
    (7, 26, 27, 3029): 468720,
    (7, 27, 29, 3357): 1874880,
    (7, 27, 32, 3672): 178105088,
    (7, 28, 28, 3339): 4,
    (7, 28, 31, 3686): 8,
    (7, 28, 32, 3764): 20924,
    (7, 29, 31, 3821): 2160,
    (7, 30, 31, 3945): 468720,
    (7, 32, 32, 4288): 16,
    (8, 8, 11, 471): 4,
    (8, 8, 13, 554): 8,
    (8, 8, 31, 1265): 8,
    (8, 9, 27, 1185): 8,
    (8, 9, 29, 1293): 8,
    (8, 10, 22, 1114): 144,
    (8, 10, 26, 1312): 2812320,
    (8, 10, 27, 1344): 2812320,
    (8, 10, 29, 1458): 2812320,
    (8, 11, 19, 1057): 2,
    (8, 11, 22, 1222): 2,
    (8, 16, 17, 1344): 8,
    (8, 16, 29, 2221): 12960,
    (8, 20, 25, 2384): 8,
    (8, 20, 29, 2768): 8,
    (8, 22, 22, 2345): 1,
    (8, 23, 28, 3050): 8,
    (8, 24, 25, 2832): 8,
    (8, 25, 26, 3094): 191240,
    (8, 25, 28, 3280): 8,
    (8, 25, 31, 3635): 34048,
    (8, 25, 32, 3728): 8,
    (8, 26, 31, 3752): 34048,
    (8, 27, 31, 3880): 178105088,
    (8, 27, 32, 3968): 178105088,
    (8, 28, 29, 3760): 8,
    (8, 29, 29, 3889): 34276,
    (8, 29, 30, 3981): 4,
    (8, 30, 31, 4214): 1,
    (8, 31, 31, 4374): 4,
    (9, 10, 16, 914): 24,
    (9, 10, 21, 1170): 1,
    (9, 10, 27, 1467): 8,
    (9, 10, 29, 1601): 8,
    (9, 11, 16, 981): 24,
    (9, 11, 22, 1335): 8,
    (9, 11, 27, 1616): 8,
    (9, 13, 27, 1908): 1,
    (9, 15, 23, 1840): 8,
    (9, 19, 27, 2673): 3749760,
    (9, 21, 28, 3006): 2812320,
    (9, 21, 29, 3093): 2160,
    (9, 22, 24, 2688): 16,
    (9, 23, 26, 3107): 14999040,
    (9, 23, 27, 3168): 14999040,
    (9, 24, 28, 3368): 3749760,
    (9, 25, 26, 3355): 3749760,
    (9, 25, 27, 3398): 3749760,
    (9, 25, 29, 3732): 3749760,
    (9, 27, 29, 4004): 8,
    (9, 27, 31, 4242): 64,
    (9, 27, 32, 4385): 3749760,
    (10, 11, 12, 842): 8,
    (10, 11, 19, 1313): 6,
    (10, 11, 23, 1540): 1,
    (10, 11, 24, 1601): 8,
    (10, 11, 25, 1694): 8,
    (10, 11, 28, 1892): 2,
    (10, 12, 22, 1615): 8,
    (10, 13, 20, 1628): 1,
    (10, 16, 16, 1558): 24,
    (10, 16, 24, 2280): 8436960,
    (10, 18, 27, 2862): 8,
    (10, 19, 24, 2680): 8,
    (10, 31, 31, 5547): 1036800,
    (11, 11, 16, 1211): 8,
    (11, 11, 17, 1299): 8,
    (11, 11, 18, 1341): 8,
    (11, 11, 23, 1683): 1,
    (11, 12, 17, 1360): 8,
    (11, 12, 19, 1513): 8,
    (11, 13, 14, 1264): 6,
    (11, 13, 16, 1416): 8,
    (11, 13, 20, 1769): 1,
    (11, 13, 28, 2422): 6,
    (11, 13, 32, 2750): 60,
    (11, 14, 17, 1627): 8,
    (11, 14, 18, 1682): 8,
    (11, 14, 21, 1992): 4,
    (11, 14, 27, 2493): 2812320,
    (11, 14, 28, 2597): 6,
    (11, 14, 32, 2950): 1,
    (11, 15, 27, 2640): 2812320,
    (11, 16, 16, 1698): 24,
    (11, 16, 17, 1810): 4,
    (11, 16, 19, 2013): 4,
    (11, 16, 20, 2123): 4,
    (11, 16, 25, 2601): 2812320,
    (11, 16, 26, 2681): 2812320,
    (11, 16, 29, 2975): 2812320,
    (11, 17, 27, 3021): 8,
    (11, 17, 28, 3105): 24,
    (11, 18, 27, 3120): 8,
    (11, 20, 22, 2879): 6,
    (11, 20, 23, 3004): 6,
    (11, 20, 26, 3387): 1,
    (11, 20, 28, 3592): 144,
    (11, 29, 32, 5868): 468720,
    (11, 32, 32, 6443): 192,
    (12, 12, 22, 1843): 64,
    (12, 12, 29, 2400): 8,
    (12, 12, 31, 2539): 8,
    (12, 13, 22, 2047): 8,
    (12, 13, 23, 2104): 8,
    (12, 13, 24, 2144): 8,
    (12, 13, 26, 2372): 8,
    (12, 13, 28, 2566): 8,
    (12, 13, 32, 2925): 8,
    (12, 14, 28, 2751): 2,
    (12, 16, 17, 1941): 24,
    (12, 16, 25, 2736): 8,
    (12, 16, 26, 2862): 16,
    (12, 16, 27, 2961): 16,
    (12, 17, 26, 3080): 1874880,
    (12, 17, 28, 3280): 16,
    (12, 18, 22, 2688): 16,
    (12, 18, 25, 3042): 8,
    (12, 18, 28, 3368): 1874880,
    (12, 19, 24, 3104): 8,
    (12, 19, 26, 3382): 11249280,
    (12, 19, 27, 3416): 11249280,
    (12, 19, 28, 3644): 11249280,
    (12, 19, 29, 3746): 470236154517779528167873920,
    (12, 19, 30, 3825): 1152,
    (12, 20, 25, 3440): 8,
    (13, 13, 31, 3069): 8,
    (13, 13, 32, 3169): 6275880,
    (13, 14, 27, 2935): 8,
    (13, 14, 29, 3094): 1,
    (13, 14, 30, 3192): 1,
    (13, 14, 31, 3267): 8,
    (13, 14, 32, 3355): 8,
    (13, 16, 16, 1984): 32,
    (13, 16, 20, 2480): 8,
    (13, 16, 22, 2722): 8,
    (13, 16, 23, 2815): 8,
    (13, 16, 24, 2880): 8,
    (13, 16, 25, 3056): 16,
    (13, 16, 26, 3177): 8,
    (13, 16, 28, 3376): 16,
    (13, 16, 29, 3552): 8,
    (13, 16, 32, 3856): 240,
    (13, 18, 27, 3653): 320,
    (13, 20, 20, 3072): 8,
    (13, 20, 22, 3382): 1,
    (13, 20, 28, 4192): 8,
    (13, 20, 32, 4742): 3,
    (13, 21, 21, 3324): 8,
    (13, 27, 28, 5544): 5624640,
    (14, 14, 26, 3016): 8,
    (14, 14, 27, 3109): 8,
    (14, 14, 31, 3433): 1,
    (14, 16, 24, 3132): 32,
    (14, 17, 21, 2940): 24,
    (14, 19, 27, 4139): 222087959047421332064217655906398427654875202574687961508889869457280,
    (14, 20, 32, 5022): 3,
    (14, 22, 22, 4001): 2,
    (15, 15, 22, 2885): 8,
    (15, 15, 23, 2976): 8,
    (15, 17, 21, 3069): 2160,
    (15, 27, 28, 6241): 8,
    (15, 28, 28, 6513): 1,
    (16, 16, 27, 3926): 7056,
    (16, 17, 24, 3711): 216,
    (16, 17, 27, 4195): 50400,
    (16, 17, 28, 4326): 50400,
    (16, 17, 29, 4487): 50400,
    (16, 18, 22, 3618): 4,
    (16, 18, 23, 3750): 216,
    (16, 19, 21, 3654): 4,
    (16, 19, 27, 4608): 2812320,
    (16, 20, 22, 4028): 3,
    (16, 20, 27, 4824): 2812320,
    (16, 20, 29, 5216): 8,
    (16, 21, 28, 5296): 8,
    (16, 22, 22, 4448): 60,
    (16, 22, 23, 4621): 64,
    (16, 22, 25, 4976): 8,
    (16, 22, 26, 5154): 2812320,
    (16, 22, 27, 5256): 2812320,
    (16, 22, 29, 5705): 2812320,
    (16, 23, 32, 6521): 3,
    (16, 25, 28, 6228): 12960,
    (16, 30, 31, 8070): 8,
    (17, 20, 28, 5360): 8,
    (17, 20, 32, 6038): 24,
    (17, 22, 32, 6598): 24,
    (17, 23, 32, 6842): 24,
    (17, 27, 27, 6897): 1,
    (17, 29, 31, 8368): 4096,
    (17, 29, 32, 8576): 4096,
    (17, 30, 32, 8800): 64,
    (18, 22, 32, 6828): 24,
    (18, 23, 32, 7047): 24,
    (18, 29, 32, 8965): 4096,
    (18, 30, 31, 8919): 64,
    (18, 30, 32, 9109): 4096,
    (19, 22, 28, 6460): 10043066880,
    (19, 23, 32, 7626): 24,
    (19, 24, 30, 7360): 8,
    (19, 25, 30, 7842): 1,
    (19, 27, 27, 7616): 3674764800,
    (19, 27, 28, 7904): 2812320,
    (19, 27, 30, 8350): 8,
    (19, 28, 28, 8224): 8,
    (19, 28, 32, 9246): 96,
    (19, 30, 32, 9835): 4096,
    (20, 24, 31, 8020): 8,
    (20, 25, 28, 7616): 8,
    (20, 25, 32, 8680): 8,
    (20, 27, 31, 9078): 1,
    (20, 28, 32, 9615): 64,
    (20, 30, 31, 10020): 1,
    (20, 31, 31, 10410): 8,
    (20, 32, 32, 10898): 7056,
    (21, 28, 31, 9732): 8553600,
    (21, 29, 31, 10078): 25344,
    (21, 29, 32, 10441): 380160,
    (22, 22, 30, 7475): 356400,
    (22, 23, 28, 7265): 18077520384,
    (22, 23, 29, 7552): 18077520384,
    (22, 24, 31, 8499): 3668041317791758667213342056102765487337306849893089200,
    (22, 28, 29, 9489): 18077520384,
    (22, 28, 30, 9815): 1425600,
    (22, 28, 32, 10457): 18077520384,
    (22, 29, 29, 9844): 18077520384,
    (22, 29, 32, 10859): 18077520384,
    (22, 30, 31, 10833): 2851200,
    (22, 32, 32, 11828): 7056,
    (23, 32, 32, 12294): 24,
    (24, 25, 32, 9641): 119880,
    (24, 30, 31, 11468): 119880,
    (24, 31, 31, 11913): 119880,
    (25, 27, 32, 10744): 1984400,
    (25, 30, 32, 12222): 2504958507827017341271768915403483641323728292950304,
    (25, 31, 32, 12674): 16495502892382601465517232979600,
    (26, 27, 32, 10971): 1984400,
    (26, 31, 32, 12972): 62728983188850312400,
}
TERNARY = TERNARY.union({
    (3, 8, 17, 296),
    (3, 8, 19, 336),
    (3, 8, 21, 369),
    (3, 8, 22, 386),
    (3, 8, 27, 476),
    (3, 10, 23, 492),
    (3, 10, 24, 522),
    (3, 10, 25, 542),
    (3, 10, 28, 606),
    (3, 14, 31, 912),
    (3, 14, 32, 954),
    (3, 15, 17, 557),
    (3, 15, 19, 625),
    (3, 15, 21, 688),
    (3, 17, 23, 843),
    (3, 19, 31, 1255),
    (3, 20, 23, 984),
    (3, 21, 24, 1074),
    (3, 21, 25, 1127),
    (3, 23, 30, 1476),
    (3, 28, 31, 1824),
    (3, 29, 32, 1946),
    (4, 8, 19, 419),
    (4, 8, 21, 470),
    (4, 8, 25, 559),
    (4, 8, 27, 599),
    (4, 8, 31, 691),
    (4, 10, 21, 570),
    (4, 10, 25, 685),
    (4, 10, 30, 820),
    (5, 6, 13, 270),
    (5, 10, 23, 754),
    (5, 10, 25, 833),
    (5, 10, 26, 868),
    (5, 10, 27, 900),
    (5, 10, 28, 932),
    (5, 10, 29, 970),
    (5, 10, 30, 1008),
    (5, 10, 32, 1076),
    (5, 12, 25, 972),
    (5, 13, 26, 1114),
    (5, 14, 25, 1168),
    (5, 17, 25, 1403),
    (6, 7, 15, 420),
    (6, 28, 31, 3090),
    (6, 28, 32, 3180),
    (7, 8, 17, 616),
    (7, 14, 31, 1868),
    (7, 15, 17, 1161),
    (9, 10, 21, 1170),
    (10, 11, 23, 1540),
    (11, 11, 23, 1683),
    (11, 14, 32, 2950),
    (13, 14, 29, 3094),
    (13, 14, 30, 3192),
    (14, 14, 31, 3433),
    (15, 28, 28, 6513),
    (20, 27, 31, 9078),
    (20, 30, 31, 10020),
})
# Latest projected schemes. Older compressed and plain files remain verifiable.
PROJECTED = {
    (3, 8, 26, 452): 4,
    (3, 8, 27, 462): 4,
    (3, 8, 28, 486): 4,
    (3, 8, 29, 502): 4,
    (3, 8, 30, 517): 8,
    (3, 8, 31, 535): 4,
    (3, 8, 32, 552): 4,
    (3, 12, 27, 702): 468720,
    (3, 12, 30, 782): 468720,
    (3, 12, 31, 810): 468720,
    (3, 16, 27, 924): 4,
    (3, 19, 26, 1059): 4,
    (3, 19, 27, 1090): 4,
    (3, 19, 28, 1138): 468720,
    (3, 19, 29, 1180): 4,
    (3, 19, 30, 1217): 8,
    (3, 23, 27, 1330): 468720,
    (3, 23, 32, 1544): 4,
    (4, 4, 15, 175): 24,
    (4, 4, 16, 182): 24,
    (4, 4, 17, 198): 24,
    (4, 4, 21, 243): 24,
    (4, 4, 22, 254): 24,
    (4, 4, 24, 277): 120,
    (4, 4, 25, 286): 120,
    (4, 4, 26, 297): 24,
    (4, 4, 27, 311): 24,
    (4, 4, 31, 357): 24,
    (4, 4, 32, 364): 24,
    (4, 5, 24, 342): 240,
    (4, 5, 25, 350): 240,
    (4, 5, 26, 370): 240,
    (4, 5, 27, 382): 240,
    (4, 5, 28, 397): 240,
    (4, 5, 29, 411): 240,
    (4, 5, 30, 426): 240,
    (4, 5, 31, 440): 240,
    (4, 5, 32, 454): 240,
    (4, 6, 33, 562): 1440,
    (4, 6, 34, 573): 1440,
    (4, 6, 35, 583): 480,
    (4, 6, 36, 592): 480,
    (8, 8, 32, 1274): 24,
}
COMPRESSED = {**BLOCKS, **TWO_FACTOR, **PROJECTED}
DENOMINATORS.update(COMPRESSED)
DENOMINATORS[(2, 8, 8, 97)] = 2  # Worked example, outside the index.
# A dimension can have several predecessors. Keep the lowest count in the index.
_ALL = tuple(ORIGINAL) + tuple(COMPRESSED)
_CURRENT = {}
for _s in _ALL:
    _CURRENT[_s[:3]] = min(_s, _CURRENT.get(_s[:3], _s))
HISTORY = tuple(s for s in _ALL if _CURRENT[s[:3]] != s)
BOUNDS = tuple(sorted(_CURRENT.values()))


def open_ascii(path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="ascii")
    return path.open(encoding="ascii")


def file_type(path):
    return path.with_suffix("").suffix if path.suffix == ".gz" else path.suffix


def read_ascii(path):
    with open_ascii(path) as src:
        return src.read()


@lru_cache(maxsize=16384)
def coefficient(token):
    if not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", token):
        raise ValueError(f"invalid coefficient {token!r}")
    return Fraction(token)


def text_rows(path, a, b, c):
    with open_ascii(path) as f:
        for index, line in enumerate(f, 1):
            if path.name == TWO_FACTOR_INPUT:
                if line.startswith("#"):
                    continue
                groups = [part.split() for part in line.split("|")]
                if [len(g) for g in groups] != [a, b, c]:
                    raise ValueError(f"line {index}: expected three factors of sizes {a}, {b}, {c}")
                yield tuple(groups)
                continue
            fields = line.split()
            if len(fields) != a + b + c:
                raise ValueError(f"line {index}: expected {a+b+c} values, got {len(fields)}")
            yield fields[:a], fields[a:a+b], fields[a+b:]


def no_duplicate_keys(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate key in JSON")
    return data


def mmc_rows(path, m, k, n, rank):
    data = json.loads(read_ascii(path), object_pairs_hook=no_duplicate_keys)
    if (not isinstance(data, dict) or data.get("n") != [m, k, n]
            or any(type(x) is not int for x in data["n"])
            or type(data.get("m")) is not int or data["m"] != rank
            or data.get("z2", False) is not False):
        raise ValueError("unexpected MMC dimensions or rank")
    for key, width in (("u", m*k), ("v", k*n), ("w", m*n)):
        rows = data.get(key)
        if not isinstance(rows, list) or len(rows) != rank:
            raise ValueError(f"{key}: expected {rank} rows")
        for i, row in enumerate(rows):
            if not isinstance(row, list) or len(row) != width:
                raise ValueError(f"{key}[{i}]: expected {width} entries")
            for x in row:
                if type(x) is not int and not (isinstance(x, str) and "/" in x):
                    raise ValueError(f"{key}[{i}]: expected integer or fraction string")
    yield from zip(data["u"], data["v"], data["w"])


def maple_rows(path, m, k, n, rank):
    """Parse only the literal Maple export. Never evaluate Maple expressions."""
    lines = read_ascii(path).splitlines()
    shapes = [(m, k), (k, n), (n, m)]
    if len(lines) != 5:
        raise ValueError("unexpected Maple file structure")
    for line, label, (a, b) in zip(lines[:3], "ABC", shapes):
        rows = [",".join(f"{label}_{i+1}_{j+1}" for j in range(b)) for i in range(a)]
        if line != f"{label}:=Matrix({a}, {b}, [[" + "],[".join(rows) + "]]):":
            raise ValueError(f"invalid declaration of {label}")
    check_line = (
        "map(expand,A.B-add(LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,1],Tensor)).A)"
        "*LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,2],Tensor)).B)"
        f"*LinearAlgebra:-Transpose(op([1,i,1,3],Tensor)),i=1..{rank}));")
    if lines[-1] != check_line:
        raise ValueError("invalid Maple check line")
    prefix, suffix = "Tensor:=TriadSet([Triad([Matrix(", "])]):"
    expr = lines[3]
    if not expr.startswith(prefix) or not expr.endswith(suffix):
        raise ValueError("expected Maple tensor")
    for item in expr[len(prefix):-len(suffix)].split("]), Triad([Matrix("):
        factors = []
        for matrix, (a, b) in zip(item.split(", Matrix("), shapes, strict=True):
            start = f"{a}, {b}, [["
            if not matrix.startswith(start) or not matrix.endswith("]])"):
                raise ValueError("invalid Maple matrix")
            rows = [row.split(",") for row in matrix[len(start):-3].split("],[")]
            if len(rows) != a or any(len(row) != b for row in rows):
                raise ValueError("wrong Maple matrix shape")
            factors.append([token for row in rows for token in row])
        # The third Maple matrix is W transposed. Its row order thus
        # coincides with the MMC column-major encoding of W.
        yield factors


def parse(path, m, k, n, rank):
    if file_type(path) == ".json":
        rows = mmc_rows(path, m, k, n, rank)
    elif file_type(path) == ".mpl":
        rows = maple_rows(path, m, k, n, rank)
    else:
        rows = text_rows(path, m*k, k*n, m*n)
    terms = []
    scales = [1, 1, 1]
    for index, groups in enumerate(rows, 1):
        factors = []
        for h, group in enumerate(groups):
            entries = []
            for i, token in enumerate(group):
                if token == 0 or token == "0":
                    continue
                v = coefficient(str(token))
                if v:
                    entries.append((i, v))
                    scales[h] = lcm(scales[h], v.denominator)
            if not entries:
                raise ValueError(f"term {index}: zero factor")
            factors.append(entries)
        terms.append(factors)
    if len(terms) != rank:
        raise ValueError(f"expected {rank} terms, got {len(terms)}")
    spec = (m, k, n, rank)
    ternary = spec in TERNARY or path.name == "3x4x8_75_ZT.txt"
    if ternary and any(abs(x) != 1 for term in terms for row in term for _, x in row):
        raise ValueError("coefficient outside the ternary class ZT")
    expected = DENOMINATORS[spec]
    if path.name in SEED_VARIANTS:
        variant_spec, expected = SEED_VARIANTS[path.name]
        if spec != variant_spec:
            raise ValueError("unexpected variant dimensions or rank")
    if lcm(*scales) != expected:
        raise ValueError(f"expected common denominator {expected}, got {lcm(*scales)}")
    return terms, scales


def split_or_exact(kernel,terms,m,k,n,column_major):
    """Large denominators. Detect disjoint blocks from actual coefficient support.

    All coordinates of both factors incident to the given axis must lie on
    one side of the partition for each product. Cross-block entries of the
    tensor are then zero on both sides of the claimed identity. Recursively
    check both diagonal blocks. If no such split exists use Python integers.
    """
    axes = ((0,1),(1,2),(2,0) if column_major else (0,2))
    dims = (m,k,n)
    for axis, length in enumerate(dims):
        if length < 2:
            continue
        def coords(term):
            for row, (x,y) in zip(term,axes):
                if axis == x:
                    for index, _ in row:
                        yield index//dims[y]
                elif axis == y:
                    for index, _ in row:
                        yield index%dims[y]
        possible = set(range(1, length))
        intervals = []
        for term in terms:
            support = set(coords(term))
            lo,hi = min(support),max(support)
            intervals.append(lo)
            possible.difference_update(range(lo+1,hi+1))
            if not possible:
                break
        if not possible:
            continue
        cut = min(possible,key=lambda i:abs(length-2*i))
        for start,end in ((0,cut),(cut,length)):
            sizes = list(dims)
            sizes[axis] = end-start
            part = []
            for t,lo in zip(terms,intervals,strict=True):
                if start<=lo<end:
                    piece=[]
                    for row,(x,y) in zip(t,axes):
                        if axis in (x,y):
                            off = start*sizes[y] if axis==x else start
                            row = [((j//dims[y])*sizes[y]+(j%dims[y])-off,w) for j,w in row]
                        piece.append(row)
                    part.append(piece)
            if not part:
                raise ValueError("empty diagonal block")
            accelerated_check(kernel,part,*sizes,column_major)
        return (m*k*n)**2
    scales=[lcm(*(v.denominator for t in terms for _,v in t[f])) for f in range(3)]
    return exact(terms,scales,m,k,n,column_major)


def accelerated_check(kernel, terms, m, k, n, column_major):
    """Clear denominators per term, then bound the absolute residual.

    A zero residue modulo a power of two greater than this bound implies
    equality over the integers. No inversion modulo a power of two is used.
    """
    if sys.byteorder != "little":
        raise ValueError("the optional C++ verifier requires a little-endian host")
    denominators = []
    maxima = []
    for term in terms:
        scales = [lcm(*(x.denominator for _, x in row)) for row in term]
        denominators.append(prod(scales))
        maxima.append(prod(max(abs(x.numerator)*(d//x.denominator) for _, x in row)
                           for row, d in zip(term, scales)))
    unit = lcm(*denominators)
    bound = unit + sum(h*(unit//d) for h, d in zip(maxima, denominators))
    bits = 64 if bound < 2**64 else 128
    if bound >= 2**bits:
        return split_or_exact(kernel, terms, m, k, n, column_major)
    mask = 2**bits - 1
    buf = bytearray(struct.pack("<5I", m, k, n, len(terms), bits))
    buf.extend(unit.to_bytes(bits//8, "little"))
    for term, den in zip(terms, denominators):
        for f, row in enumerate(term):
            scale = lcm(*(x.denominator for _, x in row))
            if f == 0:
                scale *= unit//den
            buf.extend(struct.pack("<I", len(row)))
            for i, x in row:
                if f == 2 and not column_major:
                    i = (i % n)*m + i//n
                val = x.numerator*(scale//x.denominator)
                buf.extend(struct.pack("<I", i))
                buf.extend((val & mask).to_bytes(bits//8, "little"))
    result = subprocess.run([kernel], input=buf, stderr=subprocess.PIPE)
    if result.returncode:
        raise ValueError("kernel rejected input: " + result.stderr.decode(errors="replace").strip())
    return (m*k*n)**2


def check(path, m, k, n, rank, *, kernel=None):
    terms, scales = parse(path, m, k, n, rank)
    if kernel:
        return accelerated_check(kernel, terms, m, k, n, file_type(path) in (".json", ".mpl"))

    return exact(terms,scales,m,k,n,file_type(path) in (".json",".mpl"))


def exact(terms,scales,m,k,n,column_major):
    def integers(entries, scale):
        return [(index, x.numerator * (scale // x.denominator))
                for index, x in entries]

    # Slice at A = E_ij. The target map B -> C copies row j to row i,
    # with zeroes in every other row. Work with arbitrary-precision integers.
    a_size, b_size, c_size = m*k, k*n, m*n
    slices = [[] for _ in range(a_size)]
    for term in terms:
        u, v, w = map(integers, term, scales)
        for a, x in u:
            slices[a].append((x, v, w))

    unit = prod(scales)
    for a, blocks in enumerate(slices):
        tensor = [0] * (b_size * c_size)
        i, j = divmod(a, k)
        for x, v, w in blocks:
            for b, y in v:
                start = b*c_size
                xy = x*y
                for c, z in w:
                    tensor[start+c] += xy*z
        for ell in range(n):
            c = ell*m+i if column_major else i*n+ell
            tensor[(j*n+ell)*c_size+c] -= unit
        if any(tensor):
            offset = next(t for t, val in enumerate(tensor) if val)
            b, c = divmod(offset, c_size)
            ij = divmod(c, m)[::-1] if column_major else divmod(c, n)
            raise ValueError(f"Brent residual {Fraction(tensor[offset], unit)} for "
                             f"A{(i, j)} B{divmod(b,n)} in C{ij}")
    return a_size*b_size*c_size


def filename(m, k, n, r):
    return f"{m}x{k}x{n}_{r}.txt" + (".gz" if (m,k,n,r) in COMPRESSED else "")


def mmc_filename(m, k, n, r):
    spec = m, k, n, r
    cls = "ZT" if spec in TERNARY else "Z" if DENOMINATORS[spec] == 1 else "Q"
    return f"{m}x{k}x{n}_m{r}_{cls}.json" + (".gz" if spec in COMPRESSED else "")


def maple_filename(m, k, n, r):
    return f"{m}x{k}x{n}_rank{r}_tensor.mpl" + (".gz" if (m,k,n,r) in COMPRESSED else "")


def check_file(task):
    path, spec, kernel = task
    try:
        return path, check(path, *spec, kernel=kernel)
    except (ValueError, OSError, EOFError) as exc:
        raise ValueError(f"{path}: {exc}") from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--seeds", action="store_true", help="also check input schemes")
    parser.add_argument("--kernel", type=Path, help="path to the optional compiled verify_kernel.cpp")
    parser.add_argument("--jobs", type=int, default=1, help="number of files to verify concurrently")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--mmc", action="store_true", help="check the current JSON index files only")
    group.add_argument("--blocks", dest="group", action="store_const", const=BLOCKS,
                       help="all new and revised block schemes")
    group.add_argument("--projected", dest="group", action="store_const", const=PROJECTED,
                       help="check the 43 projected grid schemes in all three encodings")
    group.add_argument("--two-factor", dest="group", action="store_const", const=TWO_FACTOR,
                       help="check the original 184 terms and all five two-factor outputs")
    group.add_argument("--history", dest="group", action="store_const", const=HISTORY,
                       help="check the predecessor files retained for reproducibility")
    group.add_argument("--nodes", dest="group", action="store_const", const=NODES,
                       help="check the two node grids (360 and 614 products) and five sums")
    group.add_argument("--block-sums", dest="group", action="store_const", const=BLOCK_SUMS,
                       help="check the four block sums of 349, 549, 585 and 1134 products")
    group.add_argument("--grouped", dest="group", action="store_const", const=GROUPED,
                       help="check the 33 grouped products and their three sums")
    group.add_argument("--shortened", dest="group", action="store_const", const=SHORTENED,
                       help="check the 18 shortened block constructions and three sums")
    group.add_argument("--grid", dest="group", action="store_const", const=GRID,
                       help="check the 80-product grid and its 62 consequences")
    group.add_argument("--interpolation", dest="group", action="store_const", const=INTERPOLATION,
                       help="check the 12 interpolation and restriction schemes")
    group.add_argument("--cyclic", dest="group", action="store_const", const=CYCLIC,
                       help="check 24 cyclic schemes, 21 restrictions and 3 sums")
    group.add_argument("--restrictions", dest="group", action="store_const", const=RESTRICTIONS,
                       help="check 16 structured restrictions and the 548-product sum")
    group.add_argument("--large", dest="group", action="store_const", const=LARGE,
                       help="check the seven cyclic schemes with final dimension above 32")
    args = parser.parse_args()
    if (args.group or args.mmc) and (args.files or args.seeds):
        parser.error("group options select their own files")
    specs = args.group or BOUNDS
    known = {}
    files = []
    for spec in (specs + HISTORY if args.files else specs):
        for folder, formatter in (("schemes", filename), ("schemes", mmc_filename),
                                  ("catalogue/maple", maple_filename)):
            if args.mmc and formatter is not mmc_filename:
                continue
            name = formatter(*spec)
            known[name] = spec
            files.append(ROOT / folder / name)
    files = args.files or files
    for spec in COMPRESSED:
        # Files exported without compression can also be checked by name.
        for formatter in (filename, mmc_filename, maple_filename):
            known[formatter(*spec).removesuffix(".gz")] = spec
    for formatter in (filename, mmc_filename, maple_filename):
        known[formatter(2, 8, 8, 97)] = (2, 8, 8, 97)
    known.update({filename(*s): s for s in SEEDS})
    known.update({name: spec for name, (spec, _) in SEED_VARIANTS.items()})
    if args.group is TWO_FACTOR:
        files.append(ROOT / "construction" / "seeds" / TWO_FACTOR_INPUT)
    if args.seeds:
        seed_dir = ROOT / "construction" / "seeds"
        files += [seed_dir / filename(*s) for s in SEEDS]
        files += [seed_dir / name for name in SEED_VARIANTS]
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    kernel = args.kernel.resolve() if args.kernel else None
    tasks = []
    for path in files:
        if path.name not in known:
            parser.error(f"unexpected file name: {path.name}")
        tasks.append((path, known[path.name], kernel))
    total = 0
    pool = ProcessPoolExecutor(max_workers=args.jobs) if args.jobs > 1 else None
    try:
        results = pool.map(check_file, tasks) if pool else map(check_file, tasks)
        for path, count in results:
            print(f"PASS {path.name}: {count:,} exact equations", flush=True)
            total += count
    except ValueError as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1
    finally:
        if pool:
            pool.shutdown(cancel_futures=True)
    print(f"Verified {len(files)} files and {total:,} equations.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
