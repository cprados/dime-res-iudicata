@echo off
rem Doble clic despues de mover la carpeta Dime, con Reaper cerrado.
chcp 65001 >nul
set PYTHONUTF8=1
set PYEXE=python
where py >nul 2>nul && set PYEXE=py
%PYEXE% "%~dp0Herramientas\arreglar_rutas.py"
pause
