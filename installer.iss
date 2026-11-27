#define AppName "Newman Inventory"
#define AppExeName "NewmanInventory.exe"

[Setup]
AppId={{1DC19ADF-F614-4DBB-A295-B160A5DD5DFE}
AppName={#AppName}
AppVersion=1.0
DefaultDirName={localappdata}\Programs\NewmanInventory
PrivilegesRequired=lowest
DisableProgramGroupPage=yes
OutputDir=dist
OutputBaseFilename=NewmanInventory-Setup
Compression=lzma2
SolidCompression=yes
UninstallDisplayIcon={app}\{#AppExeName}

[Files]
Source: "dist\NewmanInventory\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\Newman Inventory"; Filename: "{app}\{#AppExeName}"
Name: "{autodesktop}\Newman Inventory"; Filename: "{app}\{#AppExeName}"

[Run]
Filename: "{app}\{#AppExeName}"; Description: "Launch Newman Inventory"; Flags: nowait postinstall skipifsilent
