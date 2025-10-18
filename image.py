from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding


# Load private key
with open("private_key.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(f.read(), password=None)

# Read image or file to sign
with open(r"C:\\Users\\ASHOKA MS\\Pictures\\Screenshots\\Screenshot 2025-07-25 221746.png", "rb") as f:
    data = f.read()

# Create signature
signature = private_key.sign(
    data,
    padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
    hashes.SHA256()
)

# Load public key
with open("public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

# Read original data and signature
with open(r"C:\\Users\\ASHOKA MS\\Pictures\\Screenshots\\Screenshot 2025-07-25 221746.png", "rb") as f:
    data = f.read()
with open("C:/Users/ASHOKA MS/Pictures/Screenshots/Screenshot 2025-07-25 221746.png.sig", "rb") as f:
     signature = f.read()

# Verify signature
try:
    public_key.verify(
        signature,
        data,
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256()
    )
    print("✅ Signature is valid. Image is authentic.")
except:
    print("❌ Signature is invalid or file was tampered.")