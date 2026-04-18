# ✅ Checklist de Verificación - Proyecto Twitter gRPC

## 📋 Antes de Entregar el Proyecto

### ✅ Instalación y Configuración

- [ ] Python 3.11+ está instalado
- [ ] Se creó el entorno virtual (`venv`)
- [ ] Se instalaron todas las dependencias (`pip install -r requirements.txt`)
- [ ] Se generó el código gRPC (`twitter_pb2.py` y `twitter_pb2_grpc.py`)
- [ ] No hay errores al importar los módulos

### ✅ Funcionalidad del Servidor

- [ ] El servidor inicia correctamente (`python server.py`)
- [ ] Se muestra el mensaje: "Server is running on localhost:50051"
- [ ] La base de datos se crea automáticamente (`tweets.db`)
- [ ] No hay errores en la consola al iniciar

### ✅ Operaciones CRUD

**CREATE:**

- [ ] Se puede crear un tweet con datos válidos
- [ ] Se valida que username no esté vacío
- [ ] Se valida que content no esté vacío
- [ ] Se valida que content no exceda 280 caracteres
- [ ] El tweet creado tiene un ID único

**READ:**

- [ ] Se puede obtener un tweet por ID
- [ ] Se pueden obtener todos los tweets
- [ ] Se pueden obtener tweets con límite
- [ ] Se pueden obtener tweets por usuario
- [ ] Devuelve error cuando el tweet no existe

**UPDATE:**

- [ ] Se puede actualizar el contenido de un tweet
- [ ] Se valida que el ID exista
- [ ] Se valida que el nuevo content no esté vacío
- [ ] Se valida que el nuevo content no exceda 280 caracteres

**DELETE:**

- [ ] Se puede eliminar un tweet
- [ ] Devuelve error cuando el ID no existe
- [ ] El tweet eliminado ya no aparece en consultas

### ✅ Operaciones Adicionales

- [ ] Se puede dar like a un tweet
- [ ] El contador de likes se incrementa correctamente
- [ ] Se puede hacer retweet
- [ ] El contador de retweets se incrementa correctamente

### ✅ Cliente Python

- [ ] El cliente de demo ejecuta sin errores (`python client.py`)
- [ ] El cliente interactivo funciona (`python interactive_client.py`)
- [ ] Los ejemplos funcionan (`python examples.py`)
- [ ] El cliente se conecta correctamente al servidor
- [ ] El cliente muestra los mensajes de respuesta

### ✅ Pruebas con grpcurl

- [ ] grpcurl está instalado
- [ ] `grpcurl -plaintext localhost:50051 list` muestra el servicio
- [ ] Se puede crear un tweet con grpcurl
- [ ] Se pueden ejecutar todas las operaciones con grpcurl
- [ ] Los comandos de `grpcurl_examples.sh` funcionan

### ✅ Docker (Puntos Extra)

- [ ] Docker y Docker Compose están instalados
- [ ] La imagen se construye sin errores (`docker build -t twitter-grpc .`)
- [ ] El contenedor inicia correctamente (`docker-compose up`)
- [ ] El servidor está accesible en localhost:50051 desde el host
- [ ] La base de datos persiste entre reinicios

### ✅ Documentación

- [ ] README.md está completo y actualizado
- [ ] QUICKSTART.md tiene instrucciones claras
- [ ] API_DOCUMENTATION.md documenta todos los endpoints
- [ ] Los ejemplos de código funcionan
- [ ] Las instrucciones son fáciles de seguir

### ✅ Estructura del Proyecto

```
✅ Archivos principales:
- [ ] twitter.proto (definición del servicio)
- [ ] server.py (implementación del servidor)
- [ ] client.py (cliente de demostración)
- [ ] database.py (capa de acceso a datos)
- [ ] config.py (configuración)

✅ Archivos de configuración:
- [ ] requirements.txt (dependencias)
- [ ] .gitignore (archivos a ignorar)
- [ ] Dockerfile
- [ ] docker-compose.yml

✅ Scripts de utilidad:
- [ ] generate_grpc.bat (Windows)
- [ ] generate_grpc.sh (Linux/Mac)
- [ ] start.bat (Windows)
- [ ] start.sh (Linux/Mac)

✅ Documentación:
- [ ] README.md
- [ ] QUICKSTART.md
- [ ] API_DOCUMENTATION.md
- [ ] CHECKLIST.md (este archivo)

✅ Ejemplos:
- [ ] interactive_client.py
- [ ] examples.py
- [ ] grpcurl_examples.sh
- [ ] postman_collection.json
```

---

## 🧪 Tests Manuales

### Test 1: Flujo Completo CRUD

```bash
# 1. Iniciar servidor
python server.py

# 2. En otra terminal, crear tweet
grpcurl -plaintext -d '{"username": "test_user", "content": "Test tweet"}' localhost:50051 twitter.TwitterService/CreateTweet
# ✅ Debe devolver success: true y un ID

# 3. Obtener el tweet
grpcurl -plaintext -d '{"id": 1}' localhost:50051 twitter.TwitterService/GetTweet
# ✅ Debe mostrar el tweet creado

# 4. Actualizar el tweet
grpcurl -plaintext -d '{"id": 1, "content": "Tweet actualizado"}' localhost:50051 twitter.TwitterService/UpdateTweet
# ✅ Debe devolver success: true

# 5. Eliminar el tweet
grpcurl -plaintext -d '{"id": 1}' localhost:50051 twitter.TwitterService/DeleteTweet
# ✅ Debe devolver success: true

# 6. Verificar que fue eliminado
grpcurl -plaintext -d '{"id": 1}' localhost:50051 twitter.TwitterService/GetTweet
# ✅ Debe devolver success: false
```

### Test 2: Validaciones

```bash
# Tweet vacío (debe fallar)
grpcurl -plaintext -d '{"username": "test", "content": ""}' localhost:50051 twitter.TwitterService/CreateTweet
# ✅ Debe devolver success: false

# Tweet muy largo (debe fallar)
grpcurl -plaintext -d '{"username": "test", "content": "Lorem ipsum dolor sit amet..."}' localhost:50051 twitter.TwitterService/CreateTweet
# ✅ Debe devolver success: false

# ID inexistente (debe fallar)
grpcurl -plaintext -d '{"id": 9999}' localhost:50051 twitter.TwitterService/GetTweet
# ✅ Debe devolver success: false
```

### Test 3: Cliente Python

```bash
# Ejecutar cliente de demo
python client.py
# ✅ Debe completarse sin errores y mostrar tweets

# Ejecutar cliente interactivo
python interactive_client.py
# ✅ Debe mostrar el menú y permitir interacción
```

### Test 4: Docker

```bash
# Iniciar con Docker Compose
docker-compose up --build
# ✅ Debe iniciar sin errores

# En otra terminal, probar conexión
grpcurl -plaintext -d '{"username": "docker_test", "content": "Test desde Docker"}' localhost:50051 twitter.TwitterService/CreateTweet
# ✅ Debe funcionar igual que sin Docker

# Detener y reiniciar
docker-compose down
docker-compose up -d
# ✅ Los tweets deben persistir (si está configurado el volumen)
```

---

## 📊 Métricas de Calidad

### Código

- [ ] El código tiene comentarios explicativos
- [ ] Las funciones tienen docstrings
- [ ] No hay código duplicado
- [ ] El código sigue convenciones de Python (PEP 8)
- [ ] No hay credenciales hardcodeadas

### Manejo de Errores

- [ ] Todas las operaciones manejan errores
- [ ] Los mensajes de error son descriptivos
- [ ] No se muestran stack traces al usuario final
- [ ] Los errores de DB se capturan correctamente

### Base de Datos

- [ ] La tabla se crea automáticamente
- [ ] Los índices están configurados (si aplica)
- [ ] No hay SQL injection (se usan placeholders)
- [ ] La conexión se cierra correctamente

### gRPC

- [ ] Los mensajes protobuf están bien definidos
- [ ] Los servicios implementan todos los métodos
- [ ] Las respuestas incluyen success y message
- [ ] El servidor maneja múltiples conexiones

---

## 🎯 Requisitos del Ejercicio

### Requisitos Obligatorios

- [x] ✅ Crear un Microservicio GRPC LOCAL
- [x] ✅ Incluir CRUD Operations
- [x] ✅ Llamar a una base de datos
- [x] ✅ Hacer llamadas usando el cliente creado en gRPC
- [x] ✅ Hacer llamadas usando grpcurl o Postman

### Puntos Extra

- [x] ✅ Usar containerización con Docker (docker-compose)

### Caso de Uso

- [x] ✅ Relacionado a proyecto final (sistema de tweets/Twitter)

---

## 📝 Antes de Entregar

1. **Limpieza:**
   - [ ] Eliminar archivos `*.pyc` y `__pycache__`
   - [ ] Eliminar `tweets.db` si quieres empezar con DB limpia
   - [ ] Revisar que `.gitignore` esté completo

2. **Documentación:**
   - [ ] README tiene instrucciones claras de instalación
   - [ ] README tiene ejemplos de uso
   - [ ] README explica la arquitectura
   - [ ] API_DOCUMENTATION documenta todos los endpoints

3. **Testing:**
   - [ ] Probar en una máquina limpia (sin dependencias previas)
   - [ ] Verificar que todos los scripts funcionan
   - [ ] Probar con Docker en máquina limpia

4. **Entrega:**
   - [ ] Todo el código está en el repositorio
   - [ ] El README es el primer archivo que se ve
   - [ ] Incluir capturas de pantalla (opcional pero recomendado)
   - [ ] Incluir archivo `.proto` en el repositorio

---

## ✨ Extras Recomendados (Opcional)

- [ ] Tests unitarios con `pytest`
- [ ] CI/CD con GitHub Actions
- [ ] Metrics con Prometheus
- [ ] Logging estructurado
- [ ] Health check endpoint
- [ ] Versioning de la API
- [ ] OpenAPI/Swagger documentation
- [ ] Rate limiting

---

## 🎓 Evaluación

### Criterios de Evaluación (estimados)

| Criterio                | Puntos | Completado |
| ----------------------- | ------ | ---------- |
| Servidor gRPC funcional | 20%    | [ ]        |
| CRUD completo           | 30%    | [ ]        |
| Integración con BD      | 20%    | [ ]        |
| Cliente funcional       | 15%    | [ ]        |
| Documentación           | 10%    | [ ]        |
| Docker (extra)          | 5%     | [ ]        |

---

## 📞 Troubleshooting

Si algo no funciona, verifica:

1. **Puerto ocupado:**

   ```bash
   # Windows
   netstat -ano | findstr :50051

   # Linux/Mac
   lsof -i :50051
   ```

2. **Dependencias:**

   ```bash
   pip list | grep grpc
   # Debe mostrar grpcio y grpcio-tools
   ```

3. **Archivos generados:**

   ```bash
   ls -la twitter_pb2*
   # Deben existir twitter_pb2.py y twitter_pb2_grpc.py
   ```

4. **Base de datos:**
   ```bash
   ls -la tweets.db
   # Debe existir después de iniciar el servidor
   ```

---

¡Buena suerte con el proyecto! 🚀
