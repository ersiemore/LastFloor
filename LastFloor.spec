from PyInstaller.utils.win32.versioninfo import (
    FixedFileInfo, StringFileInfo, StringStruct, StringTable,
    VarFileInfo, VarStruct, VSVersionInfo,
)

version = (1, 0, 0, 0)
version_string = ".".join(map(str, version))
metadata = VSVersionInfo(
    ffi=FixedFileInfo(filevers=version, prodvers=version, fileType=1),
    kids=[
        StringFileInfo([StringTable("040904B0", [
            StringStruct("ProductName", "Last Floor"),
            StringStruct("FileDescription", "Last Floor"),
            StringStruct("OriginalFilename", "LastFloor.exe"),
            StringStruct("FileVersion", version_string),
            StringStruct("ProductVersion", version_string),
        ])]),
        VarFileInfo([VarStruct("Translation", [1033, 1200])]),
    ],
)

folders = ("audio", "backgrounds", "buttons", "fonts", "icons", "logo", "sprites", "ui")

a = Analysis(
    ["main.py"],
    datas=[(folder, folder) for folder in folders] + [("subtitles.json", ".")],
    excludes=["tkinter", "unittest", "PIL"],
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, a.binaries, a.datas, [],
    name="LastFloor",
    icon="icons/lastfloor.png",
    version=metadata,
    console=False,
    upx=False,
)
