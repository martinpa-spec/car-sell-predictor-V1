# AutoPulse V1

Aplicacion web de demostracion que estima la probabilidad de compra de un
cliente a partir de su edad y salario anual. La interfaz esta construida con
Streamlit y utiliza un modelo de Random Forest entrenado con los datos del
proyecto.

En esta V1, la estimacion se limita a un unico modelo de automovil y utiliza
variables del cliente como edad y salario anual.

> La estimacion es orientativa y no debe utilizarse como unico criterio para
> tomar decisiones comerciales.

## Funcionalidades

- Calcula una probabilidad estimada de compra usando edad y salario anual.
- Limita las entradas a los rangos cubiertos por el entrenamiento: edades de
  18 a 63 anos y salarios anuales de 15.000 a 152.500.
- Incluye notebooks para explorar los datos y entrenar el modelo.

## Estructura del proyecto

```text
.
|-- App.py
|-- modelo_compra.joblib
|-- car_data.csv
|-- eda.ipynb
|-- entrenamiento_modelo.ipynb
|-- requirements.txt
`-- .gitignore
```

La aplicacion carga `modelo_compra.joblib` desde la raiz del proyecto.
`car_data.csv` se utiliza en los notebooks para explorar los datos y entrenar
el modelo.

## Ejecutar localmente

Se requiere Python y `pip`.

```bash
python -m venv .venv
```

Activa el entorno virtual y luego instala las dependencias:

```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS o Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run App.py
```

Streamlit mostrara una URL local para abrir la aplicacion en el navegador.

## Publicar en Streamlit Community Cloud

1. Sube el proyecto a un repositorio de GitHub.
2. Incluye `App.py`, `requirements.txt` y `modelo_compra.joblib` en el
   repositorio. Incluye tambien `car_data.csv` si quieres conservar los
   notebooks reproducibles.
3. En Streamlit Community Cloud, crea una app seleccionando el repositorio,
   la rama y `App.py` como archivo principal.
4. Despliega la app. Community Cloud instalara las dependencias declaradas en
   `requirements.txt`.

No subas el entorno virtual `.venv`; esta excluido mediante `.gitignore`.

## Notebooks y modelo

- `eda.ipynb`: carga `car_data.csv`, explora sus columnas y visualiza una
  matriz de correlacion.
- `entrenamiento_modelo.ipynb`: entrena un `RandomForestClassifier` con las
  columnas `Age` y `AnnualSalary`, evalua su exactitud en una particion de
  prueba y guarda el modelo como `modelo_compra.joblib`.
- `requirements.txt` fija las versiones de NumPy, pandas, scikit-learn y
  joblib usadas para este modelo.
