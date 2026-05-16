# Cross Colour Azure Reasource Dashboard

A Python CLI tool that connects to Azure and displays a live 
dashboard of all resource groups and resources in a subscription.

## Features
- Lists all resource groups and resources
- Color-coded terminal output
- Saves a timestamped report to a .txt file
- Summary statistics by location and resource type

## Requirements
- Python 3
- Azure CLI (logged in via `az login`)
- azure-identity and azure-mgmt-resource packages

## Setup
pip3 install azure-identity azure-mgmt-resource
az login
python3 dashboard.py
