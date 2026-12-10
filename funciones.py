def encontrar_numero_maximo(l:list[int])->int:
    maximo : int = l[0]
    for i in l:
        if i > maximo:
            maximo = i
    return maximo

def promedio(l:list[float])->float:
    p : float = 0
    for i in l:
        p += i
    return p/len(l)

            
def eliminar_mas_grande(l:list[int])->list[int]:
    lista : list[int] = l.copy()
    maximo : int = l[0]
    for i in l:
        if i > maximo:
            maximo = i
    lista.remove(maximo)
    return lista

