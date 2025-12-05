from pymongo import MongoClient
from bson import ObjectId
import gridfs

# ====================================================
# CONEXIÓN A MONGO ATLAS
# ====================================================
def get_db():
    uri = "mongodb+srv://2124300359_db_user:brenda103@cluster0.xfinndp.mongodb.net/?retryWrites=true&w=majority"
    client = MongoClient(uri)
    db = client["UTJ"]
    print("✅ Conectado a MongoDB Atlas correctamente")
    return db

# Conexión global
db = get_db()

# GridFS para archivos (fotos)
fs = gridfs.GridFS(db)

# ====================================================
# SUBIR FOTO A GRIDFS
# ====================================================
def upload_photo(file_path):
    """Sube una foto a GridFS y regresa el ID."""
    with open(file_path, "rb") as f:
        photo_id = fs.put(f, filename=file_path.split("/")[-1])
    return photo_id


# ====================================================
# OBTENER FOTO (bytes)
# ====================================================
def get_photo(photo_id):
    """Obtiene los bytes de una foto guardada en GridFS."""
    try:
        return fs.get(ObjectId(photo_id)).read()
    except:
        return None


# ====================================================
# ACTUALIZAR USUARIO
# ====================================================
def update_user(user_id, new_data):
    """Actualiza los datos del usuario en Mongo."""
    filtro = {"_id": ObjectId(user_id)}
    
    if "photo_id" in new_data and not isinstance(new_data["photo_id"], ObjectId):
        new_data["photo_id"] = ObjectId(new_data["photo_id"])

    update = {"$set": new_data}

    return db.usuarios.update_one(filtro, update)


# ====================================================
# OBTENER UN USUARIO
# ====================================================
def get_user(user_id):
    return db.usuarios.find_one({"_id": ObjectId(user_id)})
