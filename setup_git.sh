#!/bin/bash
echo "Inicializando repositório Git..."
git init
git add .
git commit -m "First commit - IA Soul Backup"
git branch -M main
echo "Agora conecte ao GitHub com:"
echo "git remote add origin https://github.com/SEU_USUARIO/ia-soul-backup.git"
echo "git push -u origin main"
