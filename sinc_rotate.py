import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.title("Interactive 3D Surface (rotatable)")

# Make a grid
x = np.linspace(-4, 4, 100)
y = np.linspace(-4, 4, 100)
X, Y = np.meshgrid(x, y)

# Example surface: z = sinc(r)
R = np.sqrt(X**2 + Y**2) + 1e-9
Z = np.sin(R) / R

fig = go.Figure(data=[
    go.Surface(x=X, y=Y, z=Z, contours={"z": {"show": True, "usecolormap": True}})
])

fig.update_layout(
    scene=dict(
        xaxis_title="X",
        yaxis_title="Y",
        zaxis_title="Z",
    ),
    margin=dict(l=0, r=0, t=30, b=0),
    height=600,
)

if st.button("Spin once"):
    frames = []
    for angle in np.linspace(0, 2*np.pi, 60):
        camera = dict(eye=dict(x=1.6*np.cos(angle), y=1.6*np.sin(angle), z=0.8))
        frames.append(go.Frame(layout=dict(scene_camera=camera)))
    fig.frames = frames
    fig.update_layout(updatemenus=[{
        "type": "buttons",
        "buttons": [{"label": "Play", "method": "animate", "args": [None, {"frame": {"duration": 60}}]}]
    }])
    st.plotly_chart(fig, use_container_width=True)

#st.plotly_chart(fig, use_container_width=True)
