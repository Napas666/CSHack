import struct, pymem, pymem.process
from cfg import *

class Mem:
    def __init__(self):
        self.pm = None
        self.hw = self.cl = 0
        self.ok = False

    def attach(self):
        try:
            self.pm = pymem.Pymem(PROC)
            self.hw = pymem.process.module_from_name(self.pm.process_handle, ENGINE).lpBaseOfDll
            self.cl = pymem.process.module_from_name(self.pm.process_handle, CLIENT).lpBaseOfDll
            self.ok = True
            return True, "OK"
        except Exception as e:
            return False, str(e)

    def ri(self, a):
        try: return self.pm.read_int(a)
        except: return 0

    def rv3(self, a):
        try: return struct.unpack('fff', self.pm.read_bytes(a, 12))
        except: return (0.,0.,0.)

    def wv3(self, a, x, y, z):
        try: self.pm.write_bytes(a, struct.pack('fff', x, y, z), 12)
        except: pass

    def rstr(self, a, n=44):
        try: return self.pm.read_bytes(a, n).split(b'\x00')[0].decode('utf-8','ignore').strip()
        except: return ""

    def angles(self):       return self.rv3(self.hw + VA)
    def set_angles(self,p,y): self.wv3(self.hw + VA, p, y, 0.)
    def on_ground(self):    return self.ri(self.hw + ONGRND) == 1
    def my_team(self):      return self.ri(self.cl + LTEAM)

    def _e(self, i):        return self.hw + ELIST + i * ESIZE
    def e_name(self, i):    return self.rstr(self._e(i) + E_NAME)
    def e_pos(self, i):     return self.rv3(self._e(i) + E_POS)
    def my_pos(self):       return self.e_pos(1)
    def my_name(self):      return self.e_name(1)

    def bots(self):
        me = self.my_name()
        out = []
        for i in range(1, 33):
            n = self.e_name(i)
            if not n or n == me: continue
            p = self.e_pos(i)
            if p == (0.,0.,0.): continue
            out.append((i, p, n))
        return out
