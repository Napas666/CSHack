# CS 1.6 build 8684 offsets
PROC   = "cs.exe"
ENGINE = "hw.dll"
CLIENT = "client.dll"

VA     = 0x1230274   # viewangles float[3]
ONGRND = 0x122E2D4   # onground int
ELIST  = 0x12043C8   # entity list base
ESIZE  = 0x250       # entity struct size
E_NAME = 0x104       # name offset in entity
E_POS  = 0x188       # position offset in entity
LTEAM  = 0x100DF4    # local team (client.dll)
HEADZ  = 64.0        # head z offset
