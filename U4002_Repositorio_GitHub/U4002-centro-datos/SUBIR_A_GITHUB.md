# Publicación en GitHub (sin instalar programas)

1. Descarga y descomprime el ZIP. Entra en la carpeta `U4002-centro-datos`.
2. Inicia sesión en GitHub y abre https://github.com/new. Crea un repositorio llamado `u4002-centro-datos`, privado si el profesor admite acceso por invitación. No actives la creación de README, .gitignore ni licencia: ya hay archivos preparados.
3. En el repositorio vacío pulsa «uploading an existing file»; si ya hay archivos, usa «Add file → Upload files».
4. En la carpeta descomprimida, selecciona **su contenido** (LO1, LO2, LO3, paper, scripts y archivos de la raíz) y arrástralo al área de carga. Conserva todas las subcarpetas. No subas el ZIP ni la carpeta contenedora como un único elemento. Si tu sistema oculta `.gitignore`, activa la visualización de archivos ocultos.
5. Escribe el mensaje de commit: `Entrega U4002 LO1 LO2 LO3 y defensa final`. Confirma la carga con «Commit changes» (puede aparecer una confirmación).
6. Comprueba en la raíz que se ve el README. Abre `LO3/presentacion/LO3_Presentacion_Defensa_Simplificada.pdf`, el notebook y el paper integrado.
7. Si el repositorio es privado, invita al profesor mediante Settings → Collaborators (necesitas su usuario o correo de GitHub). Si la institución exige visibilidad pública, sigue esa indicación y revisa antes qué información personal se publica.
8. Copia la URL del repositorio y el enlace del último commit (haz clic en el identificador de commit o en el historial) para la entrega. No hay enlace real hasta que publiques.

Guía oficial: https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository

## Alternativa mediante Git

Crea primero un repositorio vacío. Desde la raíz de la carpeta descomprimida:

```bash
git init
git add .
git commit -m "Entrega U4002 LO1 LO2 LO3 y defensa final"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/u4002-centro-datos.git
git push -u origin main
```

Sustituye TU_USUARIO por tu cuenta. Este ZIP no está publicado ni tiene un commit remoto.
