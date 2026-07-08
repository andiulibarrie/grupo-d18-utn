# Sistema de gestión de estacionamiento

### Integrantes
* Kramer, Santiago Tomás
* Klatt, Tiago
* Maza, Fausto Oscar
* Saucedo, Rubí Alejandra
* Ulibarrie, Andrea Julia


### Descripción:
El sistema actúa como el motor central de control para un playón de estacionamiento con capacidad limitada. Está diseñado bajo un enfoque modular, estructurando la lógica de negocio en funciones específicas para facilitar el mantenimiento y escalabilidad del código.

### Características:
* **Control de entrada y salida:** Registra vehículos mediante su patente, validando que no se dupliquen ingresos y controlando el estado de ocupación en tiempo real.
* **Cálculo de tarifas:** Procesa la salida de los vehículos calculando el importe total a pagar en base a las horas de permanencia y una tarifa fija configurada.
* **Control de errores:** Cuenta con validaciones estrictas y manejo de excepciones (`try-except`) para evitar que ingresos de datos inválidos interrumpan la ejecución del programa.
* **Estadísticas:** Consolida datos de la jornada para calcular la recaudación total, la cantidad de vehículos atendidos y el tiempo promedio de estadía sin riesgo de errores matemáticos.


## Instrucciones de ejecución

### Requisitos
Para ejecutar este sistema solo necesitas tener instalado Python.

### Pasos para ejecutar

1. **Clonar o descargar el proyecto:**
   Debes tener el archivo principal en tu directorio de trabajo.

2. **Abrir la terminal:**
   Navega desde la consola del sistema operativo hasta la carpeta exacta donde guardaste el archivo.

3. **Iniciar la aplicación:**
   Ejecuta el siguiente comando en tu terminal para arrancar el menú interactivo:
   ```bash
   python estacionamiento.py


## Uso de Inteligencia Artificial

En el desarrollo de este proyecto se incorporó el uso de IA como herramienta de coproducción.

### IA Utilizada
* **Google Gemini**.

### ¿Para qué se utilizó?
* **Diseño de Arquitectura:** Selección de los mecanismos de control de errores (`try-except`) para una aplicación de consola.
* **Documentación:** Corrección de la redacción de este archivo de documentación.