# Linear Algebra Interactive Learning Tool

Streamlit app for the Linear Algebra Final Project.

- **Vector Operations**: addition, subtraction, scalar multiplication, dot product, cross product (3D), magnitude, angle, projection, with 2D/3D Plotly graphs.
- **Geometric Transformations**: upload an image, then apply rotation, scaling, reflection, shearing or translation; shows parameters, matrix, original and transformed image.

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```

## Deploy
Push `app.py`, `requirements.txt` and `.streamlit/config.toml` to GitHub, then create the app at share.streamlit.io with `app.py` as the main file.
