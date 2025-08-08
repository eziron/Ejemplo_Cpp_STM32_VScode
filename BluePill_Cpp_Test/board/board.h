#ifndef BOARD_H
#define BOARD_H

// Incluimos main.h, que a su vez incluye todas las librerías HAL de ST.
#include "main.h"
#include "stm32f1xx_hal.h"

// Declaramos nuestras funciones principales, que serán llamadas desde main.c.
void setup(void);
void loop(void);

#endif // BOARD_H