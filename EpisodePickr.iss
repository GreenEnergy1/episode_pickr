#define MyAppName "Episode Pickr"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Episode Pickr"
#define MyAppExeName "EpisodePickr.exe"

[Setup]
AppId={{B8D768A7-1BB4-4E5E-93E6-5A7E9D2F4C11}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={localappdata}\Programs\EpisodePickr
DefaultGroupName={#MyAppName}
OutputDir=installer
OutputBaseFilename=EpisodePickr-Setup
Compression=lzma
SolidCompression=yes
PrivilegesRequired=lowest
WizardStyle=modern

[Files]
Source: "dist\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{userdesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch {#MyAppName}"; Flags: nowait postinstall skipifsilent
