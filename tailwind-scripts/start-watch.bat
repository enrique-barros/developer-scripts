@echo off
REM -------------------------------
REM Script: Tailwind Dev Server
REM Purpose: Starts Tailwind CLI in watch mode on Windows
REM -------------------------------

title Tailwind Dev Server

REM Notify the user that Tailwind is starting
echo Iniciando Tailwind en modo watch...
echo.

REM Run the Tailwind CLI to compile input.css to output.css and watch for changes
npx @tailwindcss/cli -i ./src/input.css -o ./src/output.css --watch

REM Pause the terminal so the user can see messages
pause
