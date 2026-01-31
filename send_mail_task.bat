@echo off
echo %date% %time% TASK_STARTED >> D:\app.herofashion\mail_task.log

cd /d D:\app.herofashion

call env\Scripts\activate

python manage.py send_pending_advances >> D:\app.herofashion\mail_task.log 2>&1

echo %date% %time% TASK_ENDED >> D:\app.herofashion\mail_task.log

exit /b 0
