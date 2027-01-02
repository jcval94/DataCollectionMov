# Grabaciones por episodio en Windows

Al abrir o crear un proyecto de Resolve, un observador local obtiene su nombre mediante la API de scripting. OBS lee el destino y actualiza su perfil en los modos Simple y Avanzado. El inicio de sesión de Windows inicia el observador. El intervalo normal del cambio es de hasta cuatro segundos. Si hay una grabación o un búfer de repetición activo, OBS espera a que acabe.

## Instalar

Requiere Windows, Python 3.10 o posterior con pythonw y el módulo de scripting que distribuye DaVinci Resolve Studio en su ubicación estándar. En Resolve habilita el scripting externo local. Cierra OBS y ejecuta desde el repositorio:

```powershell
./scripts/episodios_obs/instalar.ps1
```

Abre Resolve y OBS. Al cambiar de proyecto, comprueba el destino en Ajustes → Salida antes de la primera toma. El instalador registra el script en las colecciones existentes. Para colecciones creadas después, repite la instalación. La comprobación local usó Resolve Studio 20.3.2 y Python 3.13. El sistema funciona dentro de la cuenta de Windows, sin servicios remotos.

## Estructura

Bajo la carpeta Videos del usuario, cada episodio tiene esta estructura.

```text
Episodios/<episodio>/
  grabaciones/obs/   Tomas originales de cámara y locución
  audio/             Voces editadas, ambientes y mezcla
  archivo/           Material documental y fichas de procedencia
  graficos/          Animaciones, imágenes y rótulos
  proyectos/         Guía de rodaje, DRP, DRT e intercambios
  exportaciones/     Ensayos y entregas
```

El nombre del proyecto determina el identificador y un sufijo distingue los nombres que se normalizan igual. Para que versiones distintas compartan episodio, guarda una correspondencia local en `%LOCALAPPDATA%/EpisodiosOBS/episodios.json`. Ejemplo:

```json
{"Ejemplo ensayo v002":"ejemplo","Ejemplo edición v003":"ejemplo"}
```

Registra la versión nueva **antes** de crear el proyecto en Resolve. Si no, el observador crea otra carpeta de episodio en cuanto se abre:

```powershell
python scripts/episodios_obs/observar.py --registrar "Ejemplo posproducción v004" ejemplo
```

El comando no crea carpetas, rechaza un episodio que no existe y no cambia una correspondencia ya guardada.

El material privado se guarda en Videos. Git contiene el código y la convención. Para incorporar material anterior, copia las tomas, verifica sus huellas y conserva las rutas que necesiten los montajes existentes. Respalda por separado medios, proyectos y correspondencias locales.

## Verificar y retirar

Con OBS abierto, crea un proyecto de prueba en Resolve. Comprueba que aparecen las seis carpetas, que la ruta de grabación cambia al proyecto de prueba y que vuelve al destino anterior al reabrir el proyecto inicial. El registro de OBS indica la ruta aplicada. Cuando Resolve esté cerrado, el perfil conserva el último destino.

Para retirar la integración, quita episodio.lua en Herramientas → Scripts de cada colección, elimina el acceso directo «Episodios OBS» de Inicio y termina el proceso pythonw que ejecuta observar.py. Los respaldos iniciales de las colecciones están en la carpeta local EpisodiosOBS. Ajusta el destino de grabación en OBS si deseas volver al anterior.
