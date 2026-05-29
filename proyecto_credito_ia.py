#!/usr/bin/env python
# coding: utf-8

# In[35]:


import pandas as pd
import sqlite3
import matplotlib.pyplot as plt


# In[36]:


#carga del csv
df_csv = pd.read_csv("solicitudes_credito.csv")
df_csv.head()


# In[37]:


#carga de la base de datos
conexion = sqlite3.connect("clientes_credito.db")

df_clientes = pd.read_sql_query("SELECT * FROM clientes", conexion)

df_clientes.head()


# In[38]:


#union de los dataset
df_final = pd.merge(df_csv, df_clientes, on="id_cliente", how="inner")
df_final.head()


# In[39]:


#guardar dataset
df_final.to_csv("dataset_final_credito.csv", index=False, encoding="utf-8")
print("Dataset final guardado correctamente.")


# In[40]:


#visualizaciones de aprobados y no aprobados
conteo_aprobados = df_final["aprobado"].value_counts()

plt.figure(figsize=(6,4))
conteo_aprobados.plot(kind="bar")
plt.title("Cantidad de solicitudes aprobadas y no aprobadas")
plt.xlabel("Estado de aprobación")
plt.ylabel("Cantidad de solicitudes")
plt.xticks([0, 1], ["Aprobado", "No aprobado"], rotation=0)
plt.show()


# In[41]:


#visualizacion ingresos vc aprobacion
plt.figure(figsize=(6,4))
df_final.boxplot(column="ingresos_mensuales", by="aprobado")
plt.title("Ingresos mensuales según estado de aprobación")
plt.suptitle("")
plt.xlabel("Estado de aprobación")
plt.ylabel("Ingresos mensuales")
plt.xticks([1, 2], ["No aprobado", "Aprobado"])
plt.show()


# In[42]:


#Monto solicitado por ciudad
monto_ciudad = df_final.groupby("ciudad")["monto_solicitado"].sum()

plt.figure(figsize=(8,4))
monto_ciudad.plot(kind="bar")
plt.title("Monto total solicitado por ciudad")
plt.xlabel("Ciudad")
plt.ylabel("Monto solicitado")
plt.xticks(rotation=45)
plt.show()


# In[43]:


get_ipython().system('pip install bokeh')


# In[44]:


from bokeh.plotting import figure, show
print("Bokeh instalado correctamente")


# In[45]:


get_ipython().system('pip install pygwalker')


# In[46]:


import pygwalker as pyg

print("PyGWalker OK")


# In[47]:


from bokeh.plotting import figure

print("Bokeh OK")


# In[48]:


from bokeh.plotting import figure, show
from bokeh.io import output_notebook

output_notebook()

aprobados = df_final["aprobado"].value_counts()

p = figure(
    x_range=["No aprobado", "Aprobado"],
    height=350,
    title="Solicitudes aprobadas y no aprobadas"
)

p.vbar(
    x=["No aprobado", "Aprobado"],
    top=[aprobados[0], aprobados[1]],
    width=0.5
)

show(p)


# In[49]:


from bokeh.plotting import figure, show
from bokeh.io import output_notebook

output_notebook()

datos_bokeh = df_final["aprobado"].value_counts().sort_index()

estados = ["No aprobado", "Aprobado"]
valores = [
    int(datos_bokeh.get(0, 0)),
    int(datos_bokeh.get(1, 0))
]

grafico_bokeh = figure(
    x_range=estados,
    height=350,
    title="Solicitudes de crédito por estado de aprobación",
    toolbar_location=None
)

grafico_bokeh.vbar(
    x=estados,
    top=valores,
    width=0.5
)

grafico_bokeh.xaxis.axis_label = "Estado de aprobación"
grafico_bokeh.yaxis.axis_label = "Cantidad de solicitudes"

show(grafico_bokeh)


# In[50]:


import pygwalker as pyg

pyg.walk(df_final)


# In[51]:


import sklearn

print("Scikit-learn OK")


# In[52]:


#preparacion de datos para IA
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

df_modelo = df_final.copy()

df_modelo["historial_crediticio"] = df_modelo["historial_crediticio"].map({
    "malo": 0,
    "regular": 1,
    "bueno": 2
})

X = df_modelo[["edad", "ingresos_mensuales", "monto_solicitado", "plazo_meses", "historial_crediticio"]]
y = df_modelo["aprobado"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42
)


# In[53]:


#entrenar el modelo
modelo = DecisionTreeClassifier(random_state=42)
modelo.fit(X_train, y_train)

print("Modelo entrenado correctamente.")


# In[54]:


#evaluar modelo
predicciones = modelo.predict(X_test)

exactitud = accuracy_score(y_test, predicciones)

print("Exactitud del modelo:", exactitud)
print(classification_report(y_test, predicciones))


# In[55]:


#prueba de prediccion
nuevo_cliente = pd.DataFrame({
    "edad": [35],
    "ingresos_mensuales": [1200],
    "monto_solicitado": [2500],
    "plazo_meses": [24],
    "historial_crediticio": [2]
})

resultado = modelo.predict(nuevo_cliente)

if resultado[0] == 1:
    print("Resultado: Crédito posiblemente aprobado")
else:
    print("Resultado: Crédito posiblemente no aprobado")


# In[ ]:




