@echo off
echo %date% %time% TASK_STARTED >> D:\app.herofashion\emp_resign.log

cd /d D:\app.herofashion

call env\Scripts\activate

python manage.py send_employee_resign_mail >> D:\app.herofashion\emp_resign.log 2>&1

echo %date% %time% TASK_ENDED >> D:\app.herofashion\emp_resign.log

exit /b 0

