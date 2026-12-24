---
title: "Argus · Administrador de tareas de Windows rápido, moderno y completo"
description: "Argus es un administrador de tareas de código abierto para Windows: interfaz nativa dibujada por GPU, gráficas a la frecuencia de la pantalla, puertos, archivos en uso, I/O de disco por proceso, salud del disco y 30 días de historial."
url: "https://argustask.com/es/"
---

# Un administrador de tareas para Windows rápido, moderno y con información detallada

Sustituye al Administrador de tareas `Ctrl` `Shift` `Esc` abre Argus

Argus consulta Windows directamente con Rust y dibuja su ventana mediante la GPU. Procesos, rendimiento, servicios, inicio, conexiones y archivos en uso se reúnen en una interfaz fluida.

[Descargar para Windows](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Versión portátil y verificaciones](https://argustask.com/argus/es/download/)

[**v0.9.2** Publicado el 21 dic 2026 · Novedades](https://argustask.com/es/changelog/#v0.9.2)

Windows 10 / 11 · x64 · ARM64 · instalador de 15.3 MiB · Código abierto · AGPL-3.0

Patrocinadores [Ser patrocinador →](mailto:contact@argustask.com)

[Real official LLM APIs, clear pricing.](https://zhenapi.ai/p/argus)

## Demostración de la interfaz

- ![La página Procesos pasa de la vista de aplicaciones al árbol de procesos; después, una búsqueda de code deja Visual Studio Code y sus procesos secundarios](https://argustask.com/assets/feature-stills/processes-es-light.svg)![La página Procesos pasa de la vista de aplicaciones al árbol de procesos; después, una búsqueda de code deja Visual Studio Code y sus procesos secundarios](https://argustask.com/assets/feature-stills/processes-es-dark.svg)
  **Procesos**: vistas por aplicación, árbol de procesos, lista o distribución; buscar, ordenar y finalizar árboles completos. Permite finalizar varios procesos o cambiar su prioridad a la vez, elegir núcleos de CPU e inspeccionar identificadores, módulos e hilos. Junto al nombre se marcan los programas de 32 bits, sin firma o que no responden, y las posibles fugas de recursos.
- ![La página Rendimiento muestra el uso, la velocidad, la temperatura y la potencia de la CPU, con un gráfico por cada núcleo P y E](https://argustask.com/assets/feature-stills/performance-es-light.svg)![La página Rendimiento muestra el uso, la velocidad, la temperatura y la potencia de la CPU, con un gráfico por cada núcleo P y E](https://argustask.com/assets/feature-stills/performance-es-dark.svg)
  **Rendimiento**: carga por núcleo, velocidad, temperatura y potencia de la CPU, tráfico de red y detalles de memoria, discos (SMART) y GPU
- ![En la página Historial se elige 3 días en la lista de intervalos y luego se hace clic en dos periodos del gráfico; debajo aparecen los procesos más ocupados de cada uno](https://argustask.com/assets/feature-stills/history-es-light.svg)![En la página Historial se elige 3 días en la lista de intervalos y luego se hace clic en dos periodos del gráfico; debajo aparecen los procesos más ocupados de cada uno](https://argustask.com/assets/feature-stills/history-es-dark.svg)
  **Historial**: tras elegir un intervalo, al hacer clic en un momento del gráfico se muestran los procesos más ocupados
- ![Al arrastrar una hoja de cálculo a la ventana, un cuadro de diálogo indica que la utilizan Excel y el Explorador de Windows, y se finaliza uno de ellos](https://argustask.com/assets/feature-stills/files-es-light.svg)![Al arrastrar una hoja de cálculo a la ventana, un cuadro de diálogo indica que la utilizan Excel y el Explorador de Windows, y se finaliza uno de ellos](https://argustask.com/assets/feature-stills/files-es-dark.svg)
  **Archivos en uso**: al arrastrar un archivo o carpeta a la ventana se muestran los procesos que lo utilizan
- ![Se hace clic con el botón derecho en HandBrake, se establece la prioridad Baja y se activa el modo de eficiencia](https://argustask.com/assets/feature-stills/rules-es-light.svg)![Se hace clic con el botón derecho en HandBrake, se establece la prioridad Baja y se activa el modo de eficiencia](https://argustask.com/assets/feature-stills/rules-es-dark.svg)
  **Menú contextual**: establecer la prioridad, activar el modo de eficiencia o añadir una regla para cada inicio
- ![Una búsqueda de 8080 en la página Conexiones encuentra el proceso que escucha en el puerto y el que está conectado a él, y se cierra la conexión](https://argustask.com/assets/feature-stills/ports-es-light.svg)![Una búsqueda de 8080 en la página Conexiones encuentra el proceso que escucha en el puerto y el que está conectado a él, y se cierra la conexión](https://argustask.com/assets/feature-stills/ports-es-dark.svg)
  **Conexiones y puertos**: buscar conexiones y sus procesos por puerto, y cerrarlas

Gire el teléfono para ver el escritorio completo

- Estrellas en GitHub **35k** A fecha de 24 dic
- Descargas **445.247** Desde GitHub Releases
- Versiones **14** Desde 16 oct
- Commits **20** Desde 22 dic

Diseñado para localizar problemas. Las páginas aparecen en decenas de milisegundos y las gráficas siguen el ritmo de la pantalla. Puertos, archivos en uso, I/O por proceso, salud del disco y 30 días de historial, en un solo lugar.

## Rápido

Desde el clic hasta mostrar la página, Argus tarda una fracción del tiempo del Administrador de tareas. Ordenar por PID: 52 ms frente a 871 ms.

AMD Ryzen 9 9950X, con un uso de CPU de alrededor del 12 % durante las mediciones

Tiempo mediano desde el clic (en un arranque en frío, desde que se inicia el programa) hasta que la ventana muestra completo el contenido solicitado. [Datos originales](https://argustask.com/benchmarks/windows-interaction.json)

## Moderno

Una ventana nativa dibujada por la GPU, al ritmo de cada fotograma de la pantalla. El aspecto, el color y el tema siguen Windows.

### Gráficas fluidas

La misma carga registrada, dibujada de dos formas: Argus mueve la gráfica a la frecuencia de la pantalla; el Administrador de tareas avanza una vez por actualización.

### Seguir el color del sistema

Mica en Windows 11. Elija un color para cambiar la ventana de arriba.

### Mostrar u ocultar en cualquier momento

El atajo global se puede cambiar o desactivar. Al ocultarse en la bandeja, la ventana deja de dibujarse mientras el muestreo, el historial y las reglas continúan.

### Nativo de principio a fin

La interfaz usa Rust y GPUI Kit. Los datos proceden de las interfaces NT y Win32; Direct3D 11 dibuja la ventana y DirectComposition la compone.

## Información detallada

Lo que el Administrador de tareas delega en otras herramientas o no muestra. La tabla recoge las diferencias entre ambos.

| Cuando hace falta | Argus | Administrador de tareas |
| --- | --- | --- |
| Qué proceso ocupa un puerto | La página Conexiones muestra extremos TCP y UDP; permite buscar un puerto exacto y cerrar conexiones | Requiere el Monitor de recursos o la línea de comandos |
| Qué proceso usa un archivo | Suelte el archivo o la carpeta en la ventana y finalice el proceso que lo usa | Requiere el Monitor de recursos |
| Procesos padre e hijo | Vista en árbol de procesos | Solo agrupados por aplicación |
| Lecturas y escrituras de disco | Tasas separadas de lectura, escritura y I/O por proceso | Una única columna Disco combinada |
| Salud y desgaste del disco | La página de detalles del disco muestra el estado, la vida restante, la temperatura y los atributos SMART | Solo modelo, capacidad y tasas de transferencia |
| Un momento de alta carga de ayer | Gráficas conservadas 30 días por defecto, con los procesos más activos en cada momento o periodo | El historial de aplicaciones muestra totales acumulados |
| Prioridad y modo de eficiencia | Guarde una regla que se aplique cada vez que se inicia el programa | Solo se aplica al proceso en ejecución |
| Cambiar el tipo de inicio de un servicio | Se cambia a automático, manual o deshabilitado en la página Servicios | Requiere la consola Servicios |
| Temperatura y consumo de CPU | Temperatura del encapsulado, consumo y lecturas por núcleo con sensores opcionales del kernel | No se muestra |
| Núcleos de rendimiento y eficiencia | Filtre la vista por núcleos P y E con frecuencias separadas | Procesadores lógicos sin distinguir el tipo de núcleo |
| Consumo y frecuencias de la GPU | La página Rendimiento muestra el consumo de la GPU, las frecuencias del núcleo y de la memoria y la carga de cada motor | Solo uso, memoria y temperatura |
| Salud de la batería | La página Rendimiento muestra el estado, los ciclos de carga, la capacidad de diseño y la potencia de carga o descarga | No se muestra |

## Acceso de IA

Los clientes de IA de este equipo pueden consultar, solo en lectura, procesos, rendimiento, historial, servicios y elementos de inicio mediante MCP. Desactivado de forma predeterminada y sin puerto de red; los clientes no pueden finalizar procesos ni cambiar la configuración.

### Solo lectura y solo en este equipo

- **Solo lectura**
  Se pueden consultar procesos, rendimiento, historial, servicios y elementos de inicio; los clientes no pueden finalizar procesos ni cambiar servicios, elementos de inicio o la configuración.
- **Solo en este equipo**
  Los clientes se comunican con Argus mediante una canalización con nombre que solo responde a programas del mismo usuario de Windows que no se ejecutan en un espacio aislado; no se abre ningún puerto de red.
- **Desactivado de forma predeterminada**
  Se activa en Configuración → Acceso de IA; la tarjeta Estado del acceso muestra el cliente y la hora de la última consulta.
- **Lo que no se facilita**
  Líneas de comandos, nombres de cuenta, conexiones de red y direcciones, números de serie, detalles de disco y datos SMART. Las carpetas de usuario de las rutas aparecen como variables de entorno.

Un cliente de IA puede enviar los resultados de las consultas al servicio de modelos que utiliza; revise su política de privacidad antes de activar esta opción. [Guide](https://argustask.com/en/docs/guide/settings/ai-access/)

### Añadir Argus a un cliente de IA

Active el acceso de IA en Configuración y envíe la instrucción a un cliente de IA que pueda ejecutar comandos o editar archivos, o añada la configuración manualmente.

Añada Argus como servidor MCP local (nombre argus, transporte stdio, comando \`C:\\Program Files\\Argus\\argus.exe\`, argumentos \`--mcp\`) a la configuración de MCP de este cliente de IA y explique cómo recargarla para que el cambio surta efecto.

La ruta del programa es la que muestra la tarjeta de Configuración; en la versión portátil, es la ubicación del programa.

## En mejora continua

14 versiones desde la primera, publicada el 16 oct 2026. Cada cambio queda registrado.

1. [v0.9.2](https://argustask.com/argus/es/changelog/#v0.9.2) 21 dic 2026
   Más reciente
   La versión v0.9.2 añade marcas junto a los nombres de los procesos, la comprobación de firmas digitales, la vista «Distribución» en Procesos y el estilo «Curvas en dos filas» del monitor en la barra de tareas, y mejora el desplazamiento con la rueda del ratón y el panel táctil. Esta versión también reduce el riesgo de que el equipo se bloquee por completo al activar los sensores del kernel en algunas placas base, y corrige la posición del monitor en la barra de tareas en varias disposiciones de la barra. Si utiliza el servicio privilegiado o el acceso de IA, lea primero «Notas de actualización».
   - Marcas junto a los nombres
   - Marcas en Historial y en la observación de procesos
   - Comprobación de firmas digitales
   - Vista Distribución
   - Desplazamiento y gestos del panel táctil
   - Teclado en Historial
   Nuevas funciones 16 · Correcciones 19
2. [v0.9.1](https://argustask.com/argus/es/changelog/#v0.9.1) 17 dic 2026
   Monitor en la barra de tareas nueva: Las versiones recientes de Windows 11 colocan los iconos de notificación y el reloj en la misma zona que los botones de la barra de tareas.
   - Monitor en la barra de tareas nueva
   - Monitor que aparece y desaparece
   - Ejecución como administrador y versión portátil
   - Guardado de preferencias de la interfaz
   Correcciones 4
3. [v0.9.0](https://argustask.com/argus/es/changelog/#v0.9.0) 17 dic 2026
   La versión v0.9.0 incorpora vistas detalladas de memoria y GPU en Rendimiento para comparar parámetros de memoria por ranura y consultar las temporizaciones y temperaturas de la memoria en tiempo real, así como los sensores de GPU, las curvas de potencia, el tiempo de reducción de reloj y el enlace PCIe. Los detalles de disco muestran el modo de conexión USB y leen los datos de estado de unidades NVMe en determinadas cajas USB. Procesos añade una ventana para inspeccionar procesos, la selección de núcleos de CPU (conjuntos de CPU) en procesadores híbridos, procesos destacados, descripciones de tareas de subprocesos del navegador y filas para las ventanas de la barra de tareas en la vista «Aplicaciones». Esta versión también incorpora búsqueda en Configuración y Componentes, importación y exportación de ajustes, ocultación del icono de la bandeja, desplazamiento y ajuste arrastrando de la posición del monitor en la barra de tareas, grosor del texto y colores personalizados en los monitores, además de nuevas lecturas y umbrales. La interfaz suma turco, portugués de Brasil, hebreo, ucraniano y árabe, con disposición invertida de derecha a izquierda en hebreo y árabe. El historial y la observación de procesos adoptan un nuevo formato columnar comprimido que reduce de forma notable el uso de disco y memoria y acelera las consultas. Si utiliza el servicio privilegiado o comparte la carpeta del historial con versiones anteriores, lea primero «Notas de actualización». El sitio de documentación (en inglés) explica en detalle el uso de cada función.
   - Detalles de memoria
   - Detalles de GPU
   - Detalles de discos USB y externos
   - Sensores de Intel y de la placa base
   - Nombres de dispositivo en Rendimiento
   - Inspección de procesos
   Nuevas funciones 23 · Rendimiento 6 · Correcciones 22

[Registro completo](https://argustask.com/argus/es/changelog/) [GitHub Releases](https://github.com/Ray-lea/Argus/releases)

## Código abierto

Argus se desarrolla públicamente en GitHub bajo AGPL-3.0. El código, las incidencias y las versiones son públicos; se agradecen comentarios y contribuciones.

[Ray-lea / Argus](https://github.com/Ray-lea/Argus) Un administrador de tareas de Windows rápido, moderno y completo

- 34.831 estrellas
- 1136 bifurcaciones
- AGPL-3.0

- Rust
- GPUI
- Direct3D 11
- NT API
- Windows 11

[Dar una estrella en GitHub](https://github.com/Ray-lea/Argus) [Crear bifurcación](https://github.com/Ray-lea/Argus/fork)

### Desarrollo continuo

20 commits desde el inicio del desarrollo el 22 dic.

22 dic 23 dic

### Compilar desde el código fuente

Requiere Visual Studio C++ Build Tools, Rust estable con MSVC, Node.js y pnpm.

```
git clone https://github.com/Ray-lea/Argus.git
cd Argus
rustup override set stable-x86_64-pc-windows-msvc
pnpm install
start.bat build
# Genera target\release\argus.exe
```

[Development guide](https://argustask.com/en/docs/development/)

### Comentarios y soporte

- [**Servidor oficial de Discord** Hacer preguntas, compartir comentarios y conversar con otros usuarios](https://discord.gg/DUJzvrTNDq)
- [**Canal de Telegram** Recibir novedades de las versiones y del proyecto](https://t.me/argustask)
- [**Incidencias en GitHub** Informar de un fallo o proponer una función](https://github.com/Ray-lea/Argus/issues/new/choose)
- [**Informes de seguridad** Informar de una vulnerabilidad en privado](https://argustask.com/argus/es/security/)

**Argus** Apoyo al proyecto & agradecimiento especial [bronyaicu](https://github.com/bronyaicu)

Argus sigue avanzando gracias a este apoyo.

## Preguntas frecuentes

**¿Puede Argus sustituir al Administrador de tareas de Windows?**

Sí. Active la sustitución en Configuración → Permisos y Ctrl+Shift+Esc, el menú de la barra de tareas y taskmgr abrirán Argus. Requiere el servicio privilegiado opcional y una autorización de administrador; al desactivarla se restaura el Administrador de tareas.

[Más información](https://argustask.com/en/docs/architecture/task-manager/)

**¿Por qué el software de seguridad avisa de la sustitución del Administrador de tareas?**

La sustitución entrega a Argus los inicios de taskmgr.exe mediante el valor Debugger de IFEO, un mecanismo que también usa algún malware, por lo que Kaspersky, Malwarebytes y otros pueden notificar ese valor del registro. Las exclusiones de archivos o carpetas no cubren esta detección. Notifique un falso positivo al fabricante, o restaure el Administrador de tareas en Configuración → Permisos y abra Argus con su atajo global, Ctrl+Alt+Esc de forma predeterminada.

[Más información](https://argustask.com/en/docs/guide/settings/task-manager/#antivirus-interference)

**¿Necesita ejecutarse como administrador?**

Los permisos normales bastan para ver procesos y recursos. El servicio privilegiado opcional realiza las operaciones y la recopilación que requieren permisos adicionales, como controlar servicios y medir el tráfico por proceso. Su instalación requiere autorización de administrador; la interfaz puede mantener permisos normales.

[Más información](https://argustask.com/en/docs/guide/settings/permissions/)

**¿Qué versiones de Windows son compatibles?**

Windows 10 22H2 (compilación 19045) o posterior, incluido Windows 11, en x64 y ARM64, con dispositivo gráfico y controlador compatibles con DirectX 11.

[Más información](https://argustask.com/en/docs/guide/hardware-data/#system-compatibility)

**¿Cuántos recursos consume en segundo plano?**

En la bandeja y minimizado, el intervalo predeterminado es de 5 segundos y las cachés de la interfaz se liberan automáticamente al ocultarse. Cuando el monitor de escritorio o de la barra de tareas está activo, el muestreo sigue la frecuencia en primer plano.

[Más información](https://argustask.com/en/docs/guide/resident-mode/)

**¿Por qué no aparece la temperatura de la CPU?**

Windows no informa directamente de la temperatura del procesador. Al activar los sensores del kernel en Configuración → Permisos, Argus lee temperaturas, consumo y valores por núcleo mediante el servicio privilegiado y el controlador firmado PawnIO.

[Más información](https://argustask.com/en/docs/guide/hardware-data/)

**¿Qué datos pueden leer los clientes de IA?**

Solo datos de solo lectura de procesos, rendimiento, historial, servicios y elementos de inicio cuando Configuración → Acceso de IA está activado. Se omiten campos sensibles como líneas de comandos, nombres de cuenta, conexiones de red y datos SMART; consulte la guía para ver la lista completa.

[Más información](https://argustask.com/en/docs/guide/settings/ai-access/)

**¿Argus sube datos?**

Las listas de procesos, el historial y los ajustes permanecen en el equipo. Argus no incluye telemetría de uso, seguimiento publicitario ni informes automáticos de fallos. Usa la red para actualizaciones, descargas opcionales de PawnIO y enlaces externos abiertos por solicitud. Las comprobaciones pueden hacerse manuales en Configuración. Con el acceso de IA activado, que los datos que lee un cliente de IA se suban o no depende de ese cliente.

[Más información](https://argustask.com/argus/es/privacy/)

**¿Instalador o versión portátil?**

El instalador ofrece actualizaciones integradas, accesos directos en el menú Inicio e instalación para todo el sistema; la edición portátil es un único ejecutable con actualización manual. Ambos comparten configuración e historial.

[Más información](https://argustask.com/argus/es/download/)

**¿Por qué hay carpetas de Argus en Program Files si se instaló en otra ubicación?**

El servicio privilegiado, «Ejecutar como administrador» y los sensores del kernel se ejecutan como SYSTEM o administrador sin pedir confirmación cada vez, así que, se instale donde se instale Argus, sus archivos se guardan en Program Files, que solo los administradores pueden modificar. Solo se crean al activar estas funciones.

[Más información](https://argustask.com/en/docs/guide/settings/permissions/)

## Obtener Argus

Gratis y de código abierto. La versión instalada descarga actualizaciones en segundo plano y verifica su firma antes de instalarlas.

[Descargar instalador](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Versión portátil y verificaciones](https://argustask.com/argus/es/download/)

v0.9.2 · Windows 10 22H2 —compilación 19045— o posterior, incluido Windows 11; arquitecturas x64 y ARM64. · [Documentation](https://argustask.com/en/docs/)
