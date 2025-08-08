#include "board.h"

// Incluimos los headers de los periféricos que vamos a utilizar.
// Estos fueron generados por CubeMX en la carpeta Inc/.
#include "usb_device.h"
#include "gpio.h"

// Necesarios para usar printf.
#include <stdio.h>

// Esta función se ejecutará una sola vez al inicio, después de las inicializaciones de CubeMX.
void setup(void)
{
    HAL_Delay(1000);
    
    // Enviamos un mensaje de bienvenida a través del puerto USB virtual.
    // El \r\n es importante para que el terminal mueva el cursor al inicio de la siguiente línea.
    printf("STM32F405RGT6 C++ Template - READY\n");
}

// Esta función se ejecutará repetidamente en un bucle infinito.
void loop(void)
{
    // Hacemos parpadear el LED de la placa (conectado a PC13).
    HAL_GPIO_TogglePin(GPIOB, GPIO_PIN_2);

    // Imprimimos un mensaje por USB cada vez que el LED cambia de estado.
    printf("Blink!\n");

    // Esperamos 1000 milisegundos.
    HAL_Delay(1000);
}