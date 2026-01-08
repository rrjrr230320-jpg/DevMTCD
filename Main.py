def check_ml_account(u: str, z: str) -> dict:
    import time, hmac, hashlib, secrets, requests

    API_URL = "https://artixlucien.x10.mx/mlbb/creation"
    k = b"jarellisgod0"

    # early check for invalid digits
    if not u.isdigit() or not z.isdigit():
        return {"success": False, "error": "Invalid ID or Zone"}

    try:
        ts = str(int(time.time()))
        nonce = secrets.token_hex(8)

        sig = hmac.new(
            k,
            f"{u}:{z}:{ts}:{nonce}".encode(),
            hashlib.sha256
        ).digest()  

        raw = b"|".join([
            u.encode(),
            z.encode(),
            ts.encode(),
            nonce.encode(),
            sig
        ])

        payload = raw.hex()  

        r = requests.post(
            API_URL,
            data={"data": payload},
            timeout=15
        )
        r.raise_for_status()
        result = r.json()

        # check for placeholder / invalid values
        if result.get("success") and (result.get("nickname") == "Unknown" or result.get("country", "").upper() == "UNKNOWN"):
            return {"success": False, "error": "Invalid ID or Zone (no player found)."}

        return result

    except Exception as e:
        return {"success": False, "error": str(e)}
        
               
                      
                                    
if __name__ == "__main__":
    
    print("----------------------")
    print("MLBB account creation date")
    print("@BY DEVMOONTONREAL")
    print("----------------------")
    user_id = input("Enter User ID  : ").strip()
    zone_id = input("Enter Zone ID  : ").strip()  
    result = check_ml_account(user_id, zone_id)
    if result.get("success") == True:
        print("User ID       :", result["user_id"])
        print("Nickname      :", result["nickname"])
        print("Country       :", result["country"])
        print("Creation Date :", result["estimated_creation_date"])
        
    else:
        print("Error:", result.get("error"))
