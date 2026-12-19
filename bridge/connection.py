"""Read-only Windows window discovery; no injection or UI automation."""
import ctypes, sys, json, re
from ctypes import wintypes

def classify(rows):
    return [dict(r, status='candidate') for r in rows if re.search(r'\benscape\b', r['title'], re.I) and r['pid'] > 0]

def scan():
    if sys.platform != 'win32':
        return {'status':'unsupported','windows':[]}
    u=ctypes.WinDLL('user32',use_last_error=True)
    cb=ctypes.WINFUNCTYPE(wintypes.BOOL,wintypes.HWND,wintypes.LPARAM)
    u.EnumWindows.argtypes=[cb,wintypes.LPARAM]; u.EnumWindows.restype=wintypes.BOOL
    u.IsWindowVisible.argtypes=[wintypes.HWND]; u.IsWindowVisible.restype=wintypes.BOOL
    u.GetWindowTextW.argtypes=[wintypes.HWND,wintypes.LPWSTR,ctypes.c_int]
    u.GetWindowThreadProcessId.argtypes=[wintypes.HWND,ctypes.POINTER(wintypes.DWORD)]
    rows=[]
    @cb
    def visit(hwnd, _):
        if u.IsWindowVisible(hwnd):
            buf=ctypes.create_unicode_buffer(1024); u.GetWindowTextW(hwnd,buf,len(buf))
            pid=wintypes.DWORD(); u.GetWindowThreadProcessId(hwnd,ctypes.byref(pid))
            rows.append({'title':buf.value,'pid':pid.value,'hwnd':int(hwnd)})
        return True
    if not u.EnumWindows(visit,0): raise ctypes.WinError(ctypes.get_last_error())
    return {'status':'ok','windows':classify(rows)}
if __name__=='__main__':
    print(json.dumps(scan(),ensure_ascii=True))
