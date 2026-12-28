---
title: "Privacidad · Argus"
description: "Cómo almacena datos Argus y se conecta a los servicios de actualización."
url: "https://argustask.com/es/privacy/"
---

# Privacidad

Cómo almacena datos Argus y se conecta a los servicios de actualización.

Argus procesa localmente la información de procesos, hardware, conexiones y uso de recursos. Los ajustes, el historial (se conserva 30 días por defecto), los resultados de la verificación de las firmas digitales de los archivos de programa y los registros de diagnóstico permanecen en el dispositivo. No incluye telemetría de uso, rastreadores publicitarios ni informes automáticos de fallos, y no sube automáticamente listas de procesos, líneas de comandos, nombres de cuenta, archivos ni historial.

### Funciones de red y controles

| Función | Cuándo se conecta, destinatarios y datos enviados | Controles |
| --- | --- | --- |
| Comprobación y descarga de actualizaciones | De forma predeterminada, Argus comprueba si hay actualizaciones un minuto después de iniciarse y luego a diario. Si falla, reintenta a las seis horas. La versión instalada descarga automáticamente. El modo automático prefiere el último origen que funcionó y puede consultar tanto GitHub Releases y sus servidores de archivos como el espejo de Cloudflare (update.argustask.com y dl.argustask.com). Si fallan, prueba el proxy configurado, `gh-proxy.com` y `gh-proxy.org`. Hasta la versión 0.9.2 también usaba el dominio retirado `ghfast.top`. Con «Solo el servidor oficial», la aplicación solo consulta el espejo. Los servicios ven la IP, la hora, la URL (canal, versión o idioma), el agente de usuario `Argus/<version>` y el intervalo de bytes solicitado. Las preferencias de origen y las descargas parciales se guardan localmente. | Desactive Configuración → Actualizaciones → Buscar actualizaciones automáticamente para que las nuevas comprobaciones sean manuales; las descargas en curso pueden terminar. Seleccione Origen de descarga → GitHub solamente para desactivar el uso alternativo de proxies, o elija un proxy. La versión portátil también busca actualizaciones y abre el navegador para descargarlas. |
| Instalación o actualización de PawnIO | Al activar manualmente los sensores del kernel y autorizar la instalación o actualización del controlador, Argus descarga los instaladores de los GitHub Releases oficiales de PawnIO y sus dominios de distribución. Los servicios pueden ver la IP, la hora, la URL del archivo y la versión de Argus. | Los sensores del kernel son opcionales; mantenerlos desactivados evita esta descarga. Restaurar ajustes guardados no descarga ni instala controladores automáticamente. |
| Enlaces externos y comentarios | Los enlaces al proyecto, versiones, PawnIO, grupos QQ, el servidor de Discord o el canal de Telegram abren el navegador o la aplicación asociada. Al enviar incidencias, mensajes, registros o capturas se comparte el contenido enviado y los datos de cuenta asociados con el destinatario. Al abrir el formulario de GitHub desde el informe de compatibilidad de hardware, la dirección incluye el nombre del procesador y el código de hardware, no el informe. | El usuario abre enlaces, elige adjuntos y envía el contenido. Los registros pueden contener datos del sistema y hardware, y rutas relacionadas con fallos, incluidos nombres de carpetas de usuario; se pueden revisar y eliminar datos sensibles antes de enviarlos. El informe de compatibilidad de hardware contiene modelos de hardware, la versión del BIOS y datos sin procesar de los sensores, sin números de serie, nombres de cuenta ni rutas. Para un disco aún no compatible, incluye también los atributos de SMART, como las horas de encendido y el total de datos escritos. Se muestra completo antes de copiarlo y es el usuario quien lo pega. Las incidencias públicas y sus adjuntos son visibles para otros. |

El acceso de IA está desactivado de forma predeterminada. Cuando está activado, los clientes de IA que ejecuta el mismo usuario de Windows en este equipo pueden leer datos de procesos, rendimiento, historial, servicios y elementos de inicio. Argus no facilita líneas de comandos, nombres de cuenta, conexiones de red ni direcciones. Los clientes de IA pueden enviar lo que leen a los servicios de modelos que utilizan, conforme a la política de privacidad de cada cliente. Consulte [Acceso de IA](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/ai-access.md) (en chino simplificado).

Cloudflare sirve el sitio oficial, la documentación y las descargas. Puede tratar la IP, la hora, la ruta y el identificador del navegador o cliente. La búsqueda documental funciona en el navegador. Cloudflare reenvía el correo del proyecto al responsable. Consulte [Política de privacidad de Cloudflare](https://www.cloudflare.com/privacypolicy/).

Los servidores de Argus obtienen las estadísticas públicas del proyecto de GitHub. El navegador las consulta en Argus sin enviar cookies ni la dirección de la página de origen. El servidor espejo cuenta las solicitudes de descarga completa por archivo sin identificar a los visitantes.

Los servicios externos tratan los datos según sus propias políticas:

- Descargas de GitHub, descargas del instalador de PawnIO e informes de problemas: [Declaración de privacidad de GitHub](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- `gh-proxy.com` y `gh-proxy.org`, que actualmente redirige al anterior: [Política de privacidad de GH-Proxy](https://gh-proxy.com/privacy). Cada operador de proxy personalizado publica sus propias reglas. Cada servicio es gestionado por su operador. Elegir Solo GitHub evita enviar solicitudes a los proxys.
- Grupos y servicios QQ: las directrices de privacidad de QQ enlazadas en las [políticas de productos de Tencent](https://www.tencent.com/zh-cn/policies/).
- [Política de privacidad de Discord](https://discord.com/privacy).
- Canal de Telegram: [Política de privacidad de Telegram](https://telegram.org/privacy). Los demás sitios abiertos manualmente aplican sus propias políticas.

Consulte [ajustes de actualización](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/updates.md) y [sensores del kernel](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/kernel-sensors.md) para instrucciones en chino simplificado. Contacte al responsable mediante [Incidencias en GitHub](https://github.com/Ray-lea/Argus/issues) sobre privacidad, o use un [informe de seguridad privado](https://github.com/Ray-lea/Argus/security/advisories/new) para vulnerabilidades o material sensible.
