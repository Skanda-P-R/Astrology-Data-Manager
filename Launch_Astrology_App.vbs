Set WshShell = CreateObject("WScript.Shell")
WshShell.Run "pythonw.exe """ & WshShell.CurrentDirectory & "\app.py""", 0, False
