# Arma 3 SQF MCP Server

**English** | [Español](#español)

---

## English

### What is this?

This is a Model Context Protocol (MCP) server for Arma 3 SQF scripting. It provides Claude with access to a comprehensive database of 4,766+ verified Arma 3 commands and functions, helping developers write better SQF scripts with real-time suggestions and syntax validation.

### Features

- 🔍 **Search Commands**: Find Arma 3 commands by name or keyword
- 📚 **Command Details**: Get complete syntax, parameters, and documentation
- 💡 **Code Examples**: Access real-world examples for any command
- 📂 **Category Search**: Browse commands by category (Arrays, Math, Strings, etc.)
- ✅ **Syntax Validation**: Validate SQF syntax for brackets, quotes, and parentheses
- 📊 **Database Statistics**: View comprehensive database information

### Installation

#### Prerequisites

- Python 3.9 or higher
- Claude Desktop App installed
- pip package manager

#### Step 1: Download

Clone or download this repository to your local machine:

```bash
git clone https://github.com/yourusername/arma3-scripting-mcp.git
cd arma3-scripting-mcp
```

#### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 3: Find Your Claude Configuration File

The location depends on your operating system:

**macOS:**
```bash
~/Library/Application Support/Claude/claude_desktop_config.json
```

**Windows:**
```
%APPDATA%\Claude\claude_desktop_config.json
```

**Linux:**
```bash
~/.config/Claude/claude_desktop_config.json
```

#### Step 4: Add the MCP Server to Claude Desktop

Edit your `claude_desktop_config.json` file and add this configuration:

```json
{
  "mcpServers": {
    "arma3-sqf": {
      "command": "python",
      "args": ["/full/path/to/arma3-scripting-mcp/server.py"]
    }
  }
}
```

**Important:** Replace `/full/path/to/arma3-scripting-mcp` with the actual full path to your repository.

Example for macOS:
```json
{
  "mcpServers": {
    "arma3-sqf": {
      "command": "python",
      "args": ["/Users/yourname/arma3-scripting-mcp/server.py"]
    }
  }
}
```

#### Step 5: Restart Claude Desktop

Close and reopen Claude Desktop. The server should now be available.

### Usage

Once installed, you can use the following commands in Claude:

- `search_command` - Search for Arma 3 commands
- `get_command_details` - Get full command documentation
- `get_examples` - View code examples for a command
- `search_by_category` - Browse commands by category
- `validate_sqf_syntax` - Validate your SQF code
- `get_statistics` - View database statistics

Example conversation:
```
User: Can you help me find the command for adding items to an array?
Claude: I'll search for that command for you.
[Uses search_command tool]
```

### Troubleshooting

**Server doesn't appear in Claude Desktop:**
- Verify the path in `claude_desktop_config.json` is correct (use absolute path, not relative)
- Check that Python 3.9+ is installed: `python --version`
- Ensure dependencies are installed: `pip install -r requirements.txt`
- Try restarting Claude Desktop
- Check the logs in `logs/mcp.log` for errors

**Commands not found:**
- Make sure the database file exists at `data/arma3_commands.db`
- Check the log file in `logs/mcp.log`

### Project Structure

```
arma3-scripting-mcp/
├── README.md                 # This file
├── server.py                 # Main MCP server
├── requirements.txt          # Python dependencies
├── pyproject.toml            # Project configuration
├── config.py                 # Configuration settings
├── LICENSE                   # MIT License
├── data/
│   └── arma3_commands.db     # Arma 3 commands database (42MB)
├── logs/
│   └── mcp.log              # Server logs
└── services/
    ├── __init__.py
    └── query_service.py      # Query service for database
```

### License

MIT License - See LICENSE file for details

---

## Español

### ¿Qué es esto?

Es un servidor Model Context Protocol (MCP) para la escritura de scripts SQF de Arma 3. Proporciona a Claude acceso a una base de datos completa con más de 4,766 comandos y funciones verificados de Arma 3, ayudando a los desarrolladores a escribir mejores scripts SQF con sugerencias en tiempo real y validación de sintaxis.

### Características

- 🔍 **Buscar Comandos**: Encuentra comandos de Arma 3 por nombre o palabra clave
- 📚 **Detalles del Comando**: Obtén sintaxis completa, parámetros y documentación
- 💡 **Ejemplos de Código**: Accede a ejemplos del mundo real para cualquier comando
- 📂 **Búsqueda por Categoría**: Explora comandos por categoría (Arrays, Math, Strings, etc.)
- ✅ **Validación de Sintaxis**: Valida la sintaxis SQF para corchetes, comillas y paréntesis
- 📊 **Estadísticas de Base de Datos**: Ve información completa de la base de datos

### Instalación

#### Requisitos Previos

- Python 3.9 o superior
- Claude Desktop App instalado
- Gestor de paquetes pip

#### Paso 1: Descargar

Clona o descarga este repositorio en tu máquina local:

```bash
git clone https://github.com/tuusuario/arma3-scripting-mcp.git
cd arma3-scripting-mcp
```

#### Paso 2: Instalar Dependencias

```bash
pip install -r requirements.txt
```

#### Paso 3: Encuentra Tu Archivo de Configuración de Claude

La ubicación depende de tu sistema operativo:

**macOS:**
```bash
~/Library/Application Support/Claude/claude_desktop_config.json
```

**Windows:**
```
%APPDATA%\Claude\claude_desktop_config.json
```

**Linux:**
```bash
~/.config/Claude/claude_desktop_config.json
```

#### Paso 4: Agregar el Servidor MCP a Claude Desktop

Edita tu archivo `claude_desktop_config.json` y agrega esta configuración:

```json
{
  "mcpServers": {
    "arma3-sqf": {
      "command": "python",
      "args": ["/ruta/completa/a/arma3-scripting-mcp/server.py"]
    }
  }
}
```

**Importante:** Reemplaza `/ruta/completa/a/arma3-scripting-mcp` con la ruta completa real de tu repositorio. Usa rutas absolutas, no relativas.

Ejemplo para macOS:
```json
{
  "mcpServers": {
    "arma3-sqf": {
      "command": "python",
      "args": ["/Users/tunombre/arma3-scripting-mcp/server.py"]
    }
  }
}
```

#### Paso 5: Reinicia Claude Desktop

Cierra y vuelve a abrir Claude Desktop. El servidor debería estar disponible ahora.

### Uso

Una vez instalado, puedes usar los siguientes comandos en Claude:

- `search_command` - Busca comandos de Arma 3
- `get_command_details` - Obtén documentación completa del comando
- `get_examples` - Ve ejemplos de código para un comando
- `search_by_category` - Explora comandos por categoría
- `validate_sqf_syntax` - Valida tu código SQF
- `get_statistics` - Ve estadísticas de la base de datos

Ejemplo de conversación:
```
Usuario: ¿Puedes ayudarme a encontrar el comando para agregar elementos a un array?
Claude: Voy a buscar ese comando para ti.
[Usa la herramienta search_command]
```

### Solución de Problemas

**El servidor no aparece en Claude Desktop:**
- Verifica que la ruta en `claude_desktop_config.json` sea correcta (usa ruta absoluta, no relativa)
- Comprueba que Python 3.9+ esté instalado: `python --version`
- Asegúrate de que las dependencias están instaladas: `pip install -r requirements.txt`
- Intenta reiniciar Claude Desktop
- Revisa los logs en `logs/mcp.log` para ver errores

**Comandos no encontrados:**
- Asegúrate de que el archivo de base de datos existe en `data/arma3_commands.db`
- Revisa el archivo de registro en `logs/mcp.log`

### Estructura del Proyecto

```
arma3-scripting-mcp/
├── README.md                 # Este archivo
├── server.py                 # Servidor MCP principal
├── requirements.txt          # Dependencias de Python
├── pyproject.toml            # Configuración del proyecto
├── config.py                 # Configuración
├── LICENSE                   # Licencia MIT
├── data/
│   └── arma3_commands.db     # Base de datos de comandos Arma 3 (42MB)
├── logs/
│   └── mcp.log              # Registros del servidor
└── services/
    ├── __init__.py
    └── query_service.py      # Servicio de consulta de base de datos
```

### Licencia

Licencia MIT - Ver archivo LICENSE para más detalles
