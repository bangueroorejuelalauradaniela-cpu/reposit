import pandas as pd

edad = [25, 30, 35, 40]
print("SERIES")
serie_edad = pd.Series(edad)
print(serie_edad)
print(edad)

print("DATAFRAME")
datos = {
    "Nombre": ["Ana", "Luis", "Carlos", "Sara"],
    "Edad": [25, 30, 22, 28],
    "Ciudad": ["Bogotá", "Medellín", "Cali", "Bogotá"]
}

df = pd.DataFrame(datos)
print(df)
print("=====HEAD=====")
print(df.head()) #Muestra las primeras 5 filas del DataFrame
print("===============")
print(df.head(2)) #Muestra las primeras 2 filas del DataFrame
print("=====TAIL=====")
print(df.tail()) #Muestra las últimas 5 filas del DataFrame
print("===============")
print(df.tail(2)) #Muestra las últimas 2 filas del DataFrame
print("=====INFO=====")
print(df.info()) #Muestra información sobre el DataFrame
print("=====DESCRIBE=====")
print(df.describe()) #Muestra estadísticas descriptivas del DataFrame
print("=====COLUMNS=====")
print(df.columns) #Muestra las columnas del DataFrame
print(df["Nombre"]) #Muestra la columna "Nombre" del DataFrame
print("=====SHAPE=====")
print(df.shape) #Muestra las dimensiones del DataFrame (Cantidad de filas y columnas)

print("=====ACCESO A DATOS=====")
resumen = df[["Nombre", "Edad"]]
print(resumen) #Muestra solo las columnas "Nombre" y "Edad" del DataFrame
#Ejemplo de modificacion de listas enlazadas
lista = [2,3,4,5]
lista2 = lista[::]
lista2.append(6)
print(lista)
print("=====MODIFICACION DE DATAFRAME=====")
resumen["Correo"] = ["test@cesde.net","prueba@test.com",None,None]
print(resumen) 
print(df)