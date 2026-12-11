# Lab 2 - Aplicación en la nube

Aplicación sencilla en Flask desplegada en una VM Ubuntu 24.04.

## Endpoints
- `/` : mensaje de bienvenida
- `/info` : hostname, IP privada y fecha
- `/health` : estado de la app

## Ejecución
```bash
sudo apt install -y python3-venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

La app escucha en `0.0.0.0:5000`. Hay que abrir el puerto 5000 (TCP) en el security group.
