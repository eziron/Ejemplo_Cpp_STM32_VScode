
# Plantilla de Proyecto STM32 en C++ para VS Code y WSL 2

Este repositorio contiene plantillas de proyecto y una guía completa para configurar un entorno de desarrollo profesional para microcontroladores STM32, utilizando C++, Visual Studio Code y el Subsistema de Windows para Linux (WSL 2).

Los proyectos de ejemplo están configurados para varias placas de desarrollo populares.

## Características de esta Plantilla

*   **Compilación en C++:** Aprovecha la potencia de la programación orientada a objetos (clases, herencia, plantillas) en tus proyectos embebidos.
*   **Entorno Basado en `Makefile`:** Utiliza `make`, la herramienta de compilación estándar en el mundo embebido, para una máxima portabilidad y control.
*   **Integración con VS Code:** Configurado para usar la extensión `stm32-for-vscode`, que permite compilar y gestionar el proyecto directamente desde el editor.
*   **Estructura de Código Limpia:** Separa el código generado por CubeMX del código de tu aplicación, facilitando el mantenimiento y la regeneración del proyecto.
*   **Ejemplos Funcionales:** Cada proyecto incluye:
    *   **Blinky:** Parpadeo del LED integrado en la placa.
    *   **USB CDC (Puerto COM Virtual):** Comunicación serie a través del puerto USB, con la función `printf` totalmente funcional para depuración.
*   **Terminal Serie en Python:** Incluye un script de Python simple y multiplataforma para actuar como monitor serie y visualizar los mensajes de `printf` enviados por la placa.

## Requisitos de Hardware y Software

### Software
1.  **Windows 11**.
2.  **STM32CubeMX:** [Descargar desde el sitio de ST](https://www.st.com/en/development-tools/stm32cubemx.html).
3.  **STM32CubeProgrammer:** [Descargar desde el sitio de ST](https://www.st.com/en/development-tools/stm32cubeprog.html). Lo usaremos para flashear el código a la placa.
4.  **Visual Studio Code:** [Descargar desde el sitio oficial](https://code.visualstudio.com/).
5.  **Python 3.x:** Para usar el script de terminal serie. [Descargar desde python.org](https://www.python.org/downloads/).

### Hardware
1.  **Placa de Desarrollo**. Este repositorio incluye ejemplos para:
    *   **"WeAct Blue Pill" (STM32F103C8T6)**
    *   **"WeAct Black Pill" (STM32F401CCU6)**
    *   **"WeActStudio STM32F4 64Pin CoreBoard" STM32F405RGT6**
2.  **Programador ST-LINK V2** (o un clon).
3.  **Cable Micro-USB o USB-C** para la comunicación y alimentación, según la placa.

---

## Guía de Configuración desde Cero

Esta guía te enseñará a crear un proyecto como los de este repositorio desde el principio. Si solo quieres usar una de las plantillas existentes, puedes saltar a la sección **"Cómo Usar este Repositorio"**.

### Fase 1: Preparar la Fundación (WSL 2 y Herramientas de Compilación)

Trabajaremos dentro de un entorno Linux en Windows para una gestión de herramientas más limpia y robusta.

**1. Instalar WSL 2 y Ubuntu**
Microsoft ha hecho este proceso muy sencillo.

1.  Abre **PowerShell** o el **Símbolo del sistema** como **Administrador** (clic derecho sobre el icono -> "Ejecutar como administrador").
2.  Ejecuta el siguiente comando. Este se encargará de habilitar la virtualización, descargar el kernel de Linux e instalar la distribución **Ubuntu** por defecto.
    ```bash
    wsl --install
    ```
3.  **Reinicia tu ordenador** cuando el proceso finalice.
4.  Después de reiniciar, se abrirá una terminal de Ubuntu. Se te pedirá que crees un **nombre de usuario** y una **contraseña**. Estas credenciales son exclusivas para tu entorno Linux y no están relacionadas con tu cuenta de Windows.

**2. Instalar las Herramientas Esenciales en Ubuntu**
Ahora, desde tu nueva terminal de Ubuntu, instalaremos el software que la extensión de VS Code necesita para compilar y depurar nuestro código.

1.  Primero, es una buena práctica actualizar la lista de paquetes de tu sistema:
    ```bash
    sudo apt update && sudo apt upgrade
    ```
2.  A continuación, instala todas las herramientas necesarias con un solo comando:
    *   `build-essential` y `make`: Paquetes básicos para compilar software y ejecutar los `Makefile` que generará CubeMX.
    *   `git`: El sistema de control de versiones estándar.
    *   `gcc-arm-none-eabi`: La cadena de herramientas de compilación cruzada de ARM (compilador, enlazador, etc.).
    *   `gdb-multiarch`: El depurador GNU que entiende múltiples arquitecturas, incluida ARM.
    *   `openocd`: El software Open On-Chip Debugger, que actúa como puente entre el depurador GDB y tu programador físico ST-LINK.

    ```bash
    sudo apt install build-essential make git gcc-arm-none-eabi binutils-arm-none-eabi gdb-multiarch openocd
    ```

¡Felicidades! Tu entorno base de compilación está listo y esperando.

### Fase 2: Generación del Proyecto con STM32CubeMX

Ahora usaremos la herramienta gráfica de ST para generar la plantilla de código inicial.

**1. Crear y Acceder al Directorio del Proyecto en WSL**
Es **fundamental** que los archivos de tu proyecto se guarden dentro del sistema de archivos de Linux (WSL), no en tu disco `C:`.

1.  En tu terminal de Ubuntu, crea una carpeta para tus proyectos y entra en ella:
    ```bash
    mkdir ~/ProyectosSTM32
    cd ~/ProyectosSTM32
    ```
2.  Para obtener fácilmente la ruta de esta carpeta para Windows, ejecuta el siguiente comando mágico:
    ```bash
    explorer.exe .
    ```
3.  Se abrirá una ventana del Explorador de Archivos de Windows, apuntando directamente a tu directorio de WSL. Haz clic en la barra de direcciones y **copia la ruta completa**. Se verá similar a esto: `\\wsl.localhost\Ubuntu\home\<tu-usuario>\ProyectosSTM32`.

**2. Configurar y Generar el Proyecto en CubeMX**
Abre la aplicación STM32CubeMX en Windows y sigue estos pasos con atención:

1.  **Inicia un nuevo proyecto:** Selecciona el microcontrolador que vayas a utilizar (ej. `STM32F103C8T6` para la Blue Pill).
2.  **Configuración de Pines y Periféricos:** *La siguiente configuración es un ejemplo para la Blue Pill, adáptala a tu placa específica.*
    *   **System Core -> SYS:** En `Debug`, selecciona `Serial Wire`. Esto habilita los pines para la depuración con el ST-LINK.
    *   **System Core -> RCC:** En `High Speed Clock (HSE)`, selecciona `Crystal/Ceramic Resonator`.
    *   **Pinout & Configuration -> `PC13`:** Haz clic en el pin y configúralo como `GPIO_Output`. Este es el pin del LED en muchas placas.
    *   **Connectivity -> `USB`:** Marca la casilla para habilitar el periférico USB.
    *   **Middleware -> `USB_DEVICE`:** En `Mode`, selecciona `Communication Device Class (Virtual Port Com)`.
3.  **Configuración del Reloj (`Clock Configuration`)**: Adapta esta sección a la frecuencia del cristal de tu placa. Para la Blue Pill (8 MHz) y Black Pill F401 (25 MHz), el objetivo es alimentar el `PLLCLK` para obtener la máxima frecuencia de sistema (72 MHz para F1, 84 MHz para F401) y asegurar que el reloj del USB sea de 48 MHz.
4.  **Configuración del Gestor de Proyecto (`Project Manager`)**:
    *   En la sub-pestaña **Project**:
        *   **Project Name:** Elige un nombre, por ejemplo, `Mi_Proyecto_F4`.
        *   **Project Location:** Haz clic en "Browse..." y, en la ventana que se abre, **pega la ruta de WSL que copiaste anteriormente**.
        *   **Toolchain / IDE:** Este es el paso más importante. En el menú desplegable, selecciona **`Makefile`**.
    *   En la sub-pestaña **Code Generator**:
        *   Marca la casilla **"Generate peripheral initialization as a pair of '.c/.h' files per peripheral"**. Esta opción es clave para mantener un código limpio y organizado.
5.  Finalmente, haz clic en el botón **"GENERATE CODE"** en la esquina superior derecha.

### Fase 3: Integración con VS Code y Primera Compilación

Ahora vamos a abrir nuestro proyecto en VS Code y a realizar la primera compilación para que la extensión configure todo lo necesario.

**1. Abrir el Proyecto en VS Code desde WSL**
1.  En tu terminal de Ubuntu, navega hasta la carpeta raíz de tu proyecto recién creado:
    ```bash
    cd ~/ProyectosSTM32/Mi_Proyecto_F4
    ```
2.  Ejecuta el siguiente comando:
    ```bash
    code .
    ```
3.  VS Code se abrirá, conectándose automáticamente a tu entorno WSL. Notarás una etiqueta verde en la esquina inferior izquierda que dice **"WSL: Ubuntu"**, confirmando que estás en el entorno correcto.

**2. Instalar las Extensiones Necesarias**
1.  Ve al panel de **Extensiones** (icono de los cuatro cuadrados) en la barra lateral de VS Code.
2.  Busca e instala la extensión principal: **`stm32-for-vscode`**.
3.  Al instalarla, VS Code también instalará sus **dependencias obligatorias**. Las más importantes son:
    *   **C/C++** (de Microsoft): Proporciona IntelliSense, depuración y navegación de código.
    *   **Cortex-Debug**: El motor de depuración para microcontroladores ARM Cortex-M.
    *   **MemoryView**, **Peripheral Sfrs Viewer**, **RTOS Views**: Utilidades para inspeccionar la memoria y los registros de los periféricos durante la depuración.
4.  **Extensiones Recomendadas:** Para una mejor experiencia de desarrollo, considera instalar:
    *   **C/C++ Extension Pack**: Un conjunto de extensiones útiles para C++.
    *   **Makefile Tools**: Ofrece coloreado de sintaxis y ayuda para Makefiles.
    *   **indent-rainbow**: Colorea las indentaciones para hacer el código más legible.
    *   **Python**: Si vas a usar o modificar el script de terminal.

### **3. Compilar el Proyecto por Primera Vez**
Este paso inicial es crucial para que la extensión configure el proyecto.

1.  Haz clic en el icono de la extensión, el cuadrado con las letras **"ST"**, que se encuentra en la barra de actividad lateral izquierda de VS Code.
2.  Al hacerlo, se desplegará un menú en la parte superior de la ventana del editor. Este menú te presentará una lista de comandos disponibles para la extensión.
3.  De esta lista de opciones de texto, selecciona la primera: **`Build`**.
4.  Inmediatamente, se abrirá una ventana de terminal integrada en la parte inferior de VS Code. La extensión ejecutará el comando `make` por ti, y verás cómo se compilan todos los archivos de tu proyecto. Si todas las fases anteriores se completaron correctamente, la compilación finalizará sin errores, mostrando el uso de memoria del programa.

El resultado más importante de esta compilación es que la extensión ha creado un archivo de configuración llamado **`STM32-for-VSCode.config.yaml`** en la raíz de tu proyecto. Este archivo es el cerebro de la integración y lo modificaremos en la siguiente fase.

### Fase 4: Adaptación del Entorno para C++ y Organización del Código

Aquí es donde ocurre la magia. Vamos a modificar la configuración para trabajar en C++ y a estructurar nuestro código de forma limpia y profesional.

**1. Configurar el Proyecto para C++ en el Archivo `.yaml`**
Abre el archivo **`STM32-for-VSCode.config.yaml`** y realiza los siguientes cambios:

1.  **Habilitar C++:**
    ```yaml
    # Cambia esta línea:
    language: C
    # Por esta:
    language: C++
    ```
2.  **Habilitar `printf` con números flotantes (muy recomendado):**
    ```yaml
    # Busca la sección de linkerFlags y añade la nueva bandera.
    linkerFlags: 
      - -Wl,--print-memory-usage
      - -u _printf_float # <-- Añade esta línea
    ```

**2. Crear y Configurar la Estructura de Carpetas Personalizada**
Para evitar mezclar nuestro código con el generado por CubeMX, crearemos nuestras propias carpetas.

1.  En el explorador de archivos de VS Code, crea estas dos carpetas en la raíz del proyecto:
    *   `board`: Aquí vivirá nuestra lógica principal de la aplicación.
    *   `libs`: Para cualquier librería externa que quieras usar en el futuro.
2.  Ahora, debemos indicarle al sistema de compilación que incluya estas carpetas. Vuelve a abrir **`STM32-for-VSCode.config.yaml`**. La extensión es inteligente y a menudo encuentra los archivos, pero ser explícito es más robusto. Adapta las rutas según la estructura de tu proyecto (ej. `Drivers/STM32F1xx_HAL_Driver` o `Drivers/STM32F4xx_HAL_Driver`).

    ```yaml
    # Ejemplo de rutas a añadir en includeDirectories y sourceFiles.
    # El comodín ** busca recursivamente en todas las subcarpetas.
    
    # En includeDirectories:
      - board/**
      - libs/**

    # En sourceFiles:
      - board/**
      - libs/**
    ```
    *Nota: Las plantillas de este repositorio ya tienen estas rutas configuradas correctamente.*

**3. Crear el Punto de Entrada en C++ (`board.cpp`)**
1.  Dentro de la carpeta `board`, crea dos archivos: `board.h` y `board.cpp`.
2.  **Contenido para `board.h` (el archivo de cabecera):**
    ```cpp
    #ifndef BOARD_H
    #define BOARD_H

    // Incluimos main.h, que a su vez incluye todas las librerías HAL de ST.
    #include "main.h"

    // Declaramos nuestras funciones principales, que serán llamadas desde main.c.
    void setup(void);
    void loop(void);

    #endif // BOARD_H
    ```
3.  **Contenido para `board.cpp` (la implementación):**
    ```cpp
    #include "board.h"
    #include "gpio.h"
    #include "usb_device.h"
    #include <stdio.h>

    void setup(void)
    {
        HAL_Delay(1000); // Pequeña pausa para que el puerto serie se estabilice
        printf("C++ Template - READY\r\n");
    }

    void loop(void)
    {
        HAL_GPIO_TogglePin(GPIOC, GPIO_PIN_13);
        printf("Blink!\r\n");
        HAL_Delay(1000);
    }
    ```

**4. Modificar `main.c` para Invocar Nuestro Código C++**
El último paso es modificar mínimamente el `main.c` para que se convierta en un simple "lanzador" de nuestro código. Haremos todos los cambios **dentro de las zonas de código de usuario**.

> **Explicación Detallada: Las Zonas `/* USER CODE BEGIN / END */`**
> STM32CubeMX es una herramienta que genera código. Para permitirte añadir tu propia lógica sin que se borre la próxima vez que modifiques algo en el `.ioc` y generes el código de nuevo, CubeMX delimita áreas seguras con comentarios especiales como `/* USER CODE BEGIN 2 */` y `/* USER CODE END 2 */`. **Cualquier código que escribas FUERA de estos bloques será ELIMINADO al regenerar.** Por eso, es absolutamente vital que todas nuestras modificaciones en los archivos generados por CubeMX se hagan dentro de estos bloques.

Abre el archivo `Core/Src/main.c`:

1.  **Incluir nuestro header:** En la zona `Includes`:
    ```c
    /* USER CODE BEGIN Includes */
    #include "board.h"
    /* USER CODE END Includes */
    ```

2.  **Llamar a `setup()`:** Después de las inicializaciones `MX_..._Init()`:
    ```c
    /* USER CODE BEGIN 2 */
    setup();
    /* USER CODE END 2 */
    ```

3.  **Llamar a `loop()`:** Dentro del bucle `while(1)`:
    ```c
    /* USER CODE BEGIN WHILE */
    while (1)
    {
        loop();
    /* USER CODE END WHILE */
    ```

4.  **Implementar la redirección de `printf` para USB:** Al final del archivo:
    ```c
    /* USER CODE BEGIN 4 */
    #ifdef __cplusplus
    extern "C" {
    #endif

    #include <stdio.h>
    #include "usbd_cdc_if.h"
    
    int _write(int file, char *ptr, int len)
    {
        static uint8_t rc = USBD_OK;
        do
        {
            rc = CDC_Transmit_FS((uint8_t *)ptr, len);
        } while (USBD_BUSY == rc);
        return len;
    }

    #ifdef __cplusplus
    }
    #endif
    /* USER CODE END 4 */
    ```

> **Explicación Detallada: `extern "C"` y la Compilación de `main.c`**
> *   Cuando configuras `language: C++` en el archivo `.yaml`, la extensión `stm32-for-vscode` realiza un truco muy inteligente durante la compilación: **copia el archivo `main.c` a la carpeta `build` y lo renombra a `main.cpp`**. Esto significa que tu función `main()` se compila, de hecho, con un compilador de C++.
> *   Sin embargo, las librerías HAL de ST están escritas en C. Los compiladores de C y C++ manejan los nombres de las funciones de forma diferente (un proceso llamado "name mangling" en C++). Para evitar errores de enlazado, el bloque `extern "C" { ... }` le dice al compilador de C++: **"El código que está aquí dentro, trátalo como si fuera C puro, sin modificar los nombres de las funciones"**. Esto asegura que `main` pueda llamar a funciones de C, y que las librerías de C (como la del USB) puedan definir funciones (`_write`) que `printf` (compilado como C++) puede encontrar.

---

## Cómo Usar este Repositorio

Si has clonado este repositorio, el proceso para empezar a trabajar con una de las plantillas es muy simple.

1.  **Clona el repositorio:**
    ```bash
    git clone https://github.com/eziron/Ejemplo_Cpp_STM32_VScode.git
    ```
2.  **Abre el proyecto en VS Code desde WSL:**
    *   Primero, elige con qué proyecto quieres trabajar y navega a su carpeta.
    ```bash
    # Ejemplo para la Blue Pill:
    cd Ejemplo_Cpp_STM32_VScode/BluePill_Cpp_Test
    
    # Ejemplo para la Black Pill:
    # cd Ejemplo_Cpp_STM32_VScode/BlackPill_Cpp_Test
    ```
    *   Una vez dentro de la carpeta del proyecto, ábrelo en VS Code:
    ```bash
    code .
    ```
3.  **Compila el código:** Abre el panel de la extensión **ST** (icono en la barra lateral) y haz clic en **`build`**.

4.  **Flashear el Código a la Placa (Método Manual):**
    *   **Nota Importante:** Debido a que estamos compilando dentro de WSL, el botón `flash` de la extensión de VS Code no funcionará directamente, ya que no puede encontrar la instalación de STM32CubeProgrammer que está en Windows. Por lo tanto, flashearemos el código manualmente.

    *   **Paso 1: Conectar el Hardware.** Conecta tu programador ST-LINK a los pines de depuración de tu placa (`SWDIO`, `SWCLK`, `GND`, `3.3V`) y luego conecta el ST-LINK a un puerto USB de tu PC.

    *   **Paso 2: Abrir STM32CubeProgrammer.** Inicia la aplicación STM32CubeProgrammer en Windows.

    *   **Paso 3: Conectar a la Placa.**
        *   En la esquina superior derecha, asegúrate de que el tipo de programador esté configurado en `ST-LINK`.
        *   Haz clic en el botón **"Connect"**. El programa debería detectar tu placa y mostrar información sobre la memoria.

    *   **Paso 4: Cargar el Archivo Binario.**
        *   Ve a la pestaña de "Erasing & Programming" (el icono con una flecha hacia abajo sobre un chip).
        *   En la sección "File path", haz clic en **"Browse"**.
        *   Ahora necesitas navegar a la carpeta `build` de tu proyecto dentro de WSL. En el explorador de archivos de Windows, pega una ruta como esta en la barra de direcciones y ajústala a tu nombre de usuario y proyecto: `\\wsl.localhost\Ubuntu\home\<TU_USUARIO>\GITHUB\Ejemplo_Cpp_STM32_VScode\<CARPETA_DEL_PROYECTO>\build`
        *   Selecciona el archivo `.elf` que se generó durante la compilación (ej. `BluePill_Cpp_Test.elf`).

    *   **Paso 5: Programar.**
        *   Con el archivo cargado, haz clic en el botón **"Start Programming"**.
        *   El programa borrará la memoria del microcontrolador y escribirá tu nuevo código. Verás una barra de progreso y un mensaje de éxito al finalizar.

    *   **Paso 6: Desconectar y Reiniciar.**
        *   Haz clic en el botón **"Disconnect"** en STM32CubeProgrammer.
        *   Presiona el botón de reinicio en tu placa para que el nuevo programa comience a ejecutarse.
5.  **Conecta el USB de la placa** a tu ordenador para la comunicación serie.

## Usando el Terminal Serie de Python

Para ver los mensajes de `printf` que envía tu placa a través del puerto USB, el repositorio incluye un monitor serie mejorado en la carpeta `terminal/`.

Este script es más que un simple lector:
*   **Detecta automáticamente** los puertos COM disponibles.
*   Si solo hay un puerto, **se conecta directamente**.
*   Si hay varios, te presenta un **menú para que elijas** fácilmente.
*   Si no hay ningún puerto al inicio, **espera activamente** a que conectes uno.
*   **Se reconecta automáticamente** si la conexión con la placa se pierde y se recupera.

Tienes dos formas de utilizarlo: ejecutando el script de Python directamente (multiplataforma) o usando el archivo `.exe` precompilado (solo para Windows).

**Antes de empezar:** Asegúrate de que el puerto USB de tu placa está conectado a tu ordenador.

---

### Método A: Usando el Script de Python (`SerialMonitor.py`)
Esta es la opción recomendada, ya que funciona en cualquier sistema operativo (Windows, Linux, macOS).

1.  **Instalar la dependencia (una sola vez):**
    Abre una terminal (PowerShell, CMD o la de Linux) y ejecuta el siguiente comando para instalar la librería `pyserial`:
    ```bash
    pip install pyserial
    ```

2.  **Ejecutar el monitor:**
    Navega a la carpeta `terminal` y ejecuta el script. No es necesario especificar el puerto COM; el programa lo gestionará por ti.
    ```bash
    cd terminal
    python SerialMonitor.py
    ```

---

### Método B: Usando el Ejecutable para Windows (`SerialMonitor.exe`)
Si estás en Windows y no quieres instalar Python o sus dependencias, puedes usar la versión precompilada.

1.  Abre el Explorador de Archivos y navega hasta la carpeta `terminal` del proyecto.
2.  Simplemente haz doble clic en el archivo `SerialMonitor.exe`. Se abrirá una ventana de terminal y el programa comenzará a funcionar.

---

Verás los mensajes "Blink!" aparecer en la terminal cada segundo. Para detener el monitor serie y cerrar el programa, simplemente presiona `Ctrl+C` en la terminal.

¡Feliz programación embebida con C++