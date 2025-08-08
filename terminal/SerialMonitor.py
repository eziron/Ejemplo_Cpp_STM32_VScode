import serial
import serial.tools.list_ports
import time

BAUD_RATE = 115200

def listar_puertos():
    """Devuelve una lista de puertos COM disponibles."""
    return list(serial.tools.list_ports.comports())

def seleccionar_puerto():
    """Si hay un único puerto se retorna, de lo contrario solicita al usuario que seleccione uno."""
    animation = ["   ", ".  ", ".. ", "..."]
    i = 0
    puertos = listar_puertos()
    while not puertos:
        print(f"\rNo se detectaron puertos COM. Esperando{animation[i % len(animation)]}", end="", flush=True)
        time.sleep(1)
        i += 1
        puertos = listar_puertos()
    print("")  # Salto de línea después de que se detecte al menos un puerto
        
    if len(puertos) == 1:
        puerto = puertos[0].device
        print(f"Se detectó un único puerto: {puerto}")
        return puerto
    else:
        print("Se detectaron múltiples puertos COM:")
        for i, p in enumerate(puertos, start=1):
            print(f"{i}: {p.device} - {p.description}")
        while True:
            try:
                seleccion = int(input("Seleccione el puerto a utilizar (número): "))
                if 1 <= seleccion <= len(puertos):
                    puerto = puertos[seleccion - 1].device
                    return puerto
                else:
                    print("Selección inválida. Intente nuevamente.")
            except ValueError:
                print("Entrada no válida. Ingrese el número correspondiente.")

def connect_serial(puerto, baud_rate):
    """Intenta conectarse al puerto serie, mostrando una animación mientras espera que el puerto esté disponible."""
    animation = ["   ", ".  ", ".. ", "..."]
    i = 0
    while True:
        if puerto in [p.device for p in listar_puertos()]:
            try:
                ser = serial.Serial(puerto, baud_rate, timeout=1, inter_byte_timeout=0.05)
                print(f"\nConectado a {puerto}")
                return ser
            except serial.SerialException:
                #print(f"\nError al conectar al puerto {puerto}. Reintentando...")
                pass
        print(f"\rEsperando conexión en {puerto}{animation[i % len(animation)]}", end="", flush=True)
        time.sleep(0.5)
        i += 1

def main():
    """Función principal que lee y muestra en consola los mensajes de texto recibidos por el puerto USB."""
    puerto_seleccionado = seleccionar_puerto()
    text_buffer = bytearray()

    while True:
        try:
            ser = connect_serial(puerto_seleccionado, BAUD_RATE)
            while ser.is_open:
                try:
                    if ser.in_waiting:
                        data = ser.read(ser.in_waiting)
                        text_buffer.extend(data)
                        while b'\n' in text_buffer:
                            line, sep, remainder = text_buffer.partition(b'\n')
                            try:
                                line_str = line.decode("utf-8", errors="replace").strip()
                            except Exception:
                                line_str = "<error al decodificar>"
                            if line_str:
                                print(line_str)
                            text_buffer = remainder
                    else:
                        time.sleep(0.1)
                except (serial.SerialException, OSError):
                    print("\nConexión perdida. Reintentando conexión...")
                    break
            if ser.is_open:
                ser.close()
        except KeyboardInterrupt:
            print("\nPrograma terminado por el usuario.")
            break
        except Exception as e:
            print(f"\nError inesperado: {e}. Reintentando en 1 segundo...")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPrograma terminado por el usuario.")
