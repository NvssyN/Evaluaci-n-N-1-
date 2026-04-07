acl = int(input("Ingrese número de ACL IPv4: "))

if 1 <= acl <= 99:
    print("ACL Estándar")
elif 100 <= acl <= 199:
    print("ACL Extendida")
else:
    print("El número no corresponde a una ACL")
