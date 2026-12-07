"""Install (per user) or check the two deck fonts: Inter and IBM Plex Sans Arabic, bundled in assets/fonts.
Usage: python install_fonts.py            # install for the current user (idempotent)
       python install_fonts.py --check    # only report whether both families are available"""
import os, sys, shutil, platform, subprocess, glob
HERE = os.path.dirname(os.path.abspath(__file__)); FONTS = os.path.join(HERE, "..", "assets", "fonts")
FILES = sorted(glob.glob(os.path.join(FONTS, "*.ttf")) + glob.glob(os.path.join(FONTS, "*.otf")))
FAMILIES = ("Inter", "IBM Plex Sans Arabic")
osname = platform.system()

def user_font_dir():
    if osname == "Darwin": return os.path.expanduser("~/Library/Fonts")
    if osname == "Windows": return os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "Microsoft", "Windows", "Fonts")
    return os.path.expanduser("~/.fonts")

def installed():
    found = {f: False for f in FAMILIES}
    if osname == "Windows":
        try:
            import winreg
            for root in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
                try:
                    k = winreg.OpenKey(root, r"Software\Microsoft\Windows NT\CurrentVersion\Fonts")
                    i = 0
                    while True:
                        try: name, _, _ = winreg.EnumValue(k, i); i += 1
                        except OSError: break
                        for f in FAMILIES:
                            if name.startswith(f): found[f] = True
                except OSError: pass
        except ImportError: pass
        return found
    try:
        out = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True).stdout
        for f in FAMILIES: found[f] = any(line.split(",")[0].strip() == f for line in out.splitlines())
    except FileNotFoundError:   # no fontconfig (plain macOS): look at the font folders
        for d in (user_font_dir(), "/Library/Fonts", "/System/Library/Fonts"):
            names = " ".join(os.listdir(d)) if os.path.isdir(d) else ""
            if "Inter-" in names: found["Inter"] = True
            if "IBMPlexSansArabic" in names: found["IBM Plex Sans Arabic"] = True
    return found

def install():
    d = user_font_dir(); os.makedirs(d, exist_ok=True); n = 0
    for f in FILES:
        dst = os.path.join(d, os.path.basename(f))
        if not os.path.exists(dst): shutil.copy2(f, dst); n += 1
        if osname == "Windows":
            try:
                import winreg
                k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows NT\CurrentVersion\Fonts", 0, winreg.KEY_SET_VALUE)
                base = os.path.splitext(os.path.basename(f))[0].replace("IBMPlexSansArabic", "IBM Plex Sans Arabic ").replace("-", " ")
                winreg.SetValueEx(k, f"{base} ({'TrueType' if f.endswith('.ttf') else 'OpenType'})", 0, winreg.REG_SZ, dst)
            except Exception as e: print("registry:", e)
    if osname == "Linux": subprocess.run(["fc-cache", "-f"], capture_output=True)
    print(f"{n} font file(s) copied to {d}" + ("; restart PowerPoint/LibreOffice to see them" if n else " (already installed)"))

if __name__ == "__main__":
    if "--check" in sys.argv:
        st = installed(); print({k: ("ok" if v else "MISSING") for k, v in st.items()})
        sys.exit(0 if all(st.values()) else 1)
    install(); print(installed())
