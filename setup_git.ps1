# setup_git.ps1
# Script para inicializar repositório Git e enviar para o GitHub no Windows

param (
    [string]$RepoURL = "https://github.com/Quimera2025/ia-soul-backup.git"
)

Write-Host "Iniciando configuração do repositório Git..."

# Inicializa repositório
git init
Write-Host "Repositório Git inicializado."

# Adiciona todos os arquivos
git add .
Write-Host "Arquivos adicionados."

# Cria commit inicial
git commit -m "Primeiro commit"
Write-Host "Commit inicial criado."

# Define branch principal como main
git branch -M main
Write-Host "Branch principal configurada como main."

# Adiciona remote
git remote add origin $RepoURL
Write-Host "Remote origin adicionado: $RepoURL"

# Faz push para o repositório
git push -u origin main
Write-Host "Arquivos enviados para o GitHub com sucesso!"
