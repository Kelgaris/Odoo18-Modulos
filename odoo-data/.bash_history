odoo -u lista_tareas -d odoo-db --stop-after-init
xit
docker restart odoo
exit
odoo -u lista_tareas -d odoo-db --stop-after-init
exit
odoo scaffold EJ07-Hospital /mnt/extra-addons
chmod 777 -R /mnt/extra-addons/ej07-hospital/
exit
tree /f
quit
exit
odoo scaffold ej08-CicloFormativo /mnt/extra-addons
chmod 777 -R /extra-addons/ej08-CicloFormativo
chmod 777 -R /extra-addons/ej08-ciclo_formativo
chmod 777 -R /mnt/7extra-addons/ej08-ciclo_formativo
chmod 777 -R /mnt/extra-addons/ej08-ciclo_formativo
exit
