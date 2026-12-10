"""Linear Algebra Interactive Learning Tool.

Two menus (see the project instructions):
  1. Vector Operations and Visualization
  2. Geometric Transformations

Run locally with:  streamlit run app.py
"""
from __future__ import annotations

import io
import math

import numpy as np
import plotly.graph_objects as go
import streamlit as st
from PIL import Image, ImageDraw, ImageOps

# --------------------------------------------------------------------------
# Team information: EDIT THIS BLOCK
# --------------------------------------------------------------------------
GROUP_NUMBER = ""          # e.g. "3"
TEAM = [
    {
        "name": "Meiza Adela Putri",
        "nim": "004202500056",
        "role": "Team Member",
        "photo": "photos/meiza.jpg",
        "contributions": [],
    },
    {
        "name": "Reja Gussaeri",
        "nim": "004202500138",
        "role": "Team Member",
        "photo": "photos/reja.jpg",
        "contributions": [],
    },
]
PROJECT_OBJECTIVES = [
    "Perform vector operations with step-by-step calculations",
    "Visualize vectors in 2D and 3D, including the cross product",
    "Demonstrate geometric transformations of images with matrices",
    "Deploy a working web application with Streamlit Community Cloud",
    "Document the development process and results",
]
TECHNOLOGIES = {
    "Language": "Python",
    "Framework": "Streamlit",
    "Math": "NumPy",
    "Graphics": "Plotly, Pillow (PIL)",
    "Deployment": "GitHub, Streamlit Community Cloud",
    "Design": "Custom CSS, Google Fonts",
}

# --------------------------------------------------------------------------
# Page setup and theme
# --------------------------------------------------------------------------
st.set_page_config(
    page_title="Linear Algebra Interactive Learning Tool",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded",
)

INK = "#12263A"
GRID = "#D9E0E7"
COL_A = "#E4572E"   # vector A
COL_B = "#0E7C86"   # vector B
COL_R = "#5B3FA4"   # result
COL_H = "#B7791F"   # helper / construction lines

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700&family=Sora:wght@500;600;700&display=swap');
html, body, .stApp, [data-testid="stMarkdownContainer"] { font-family: 'Nunito Sans', sans-serif; }
h1, h2, h3, h4 { font-family: 'Sora', sans-serif !important; letter-spacing: -0.01em; color: #12263A; }
.block-container { padding-top: 2.2rem; padding-bottom: 3rem; max-width: 1180px; }
[data-testid="stSidebar"] { background: #12263A; }
[data-testid="stSidebar"] * { color: #E8EEF4 !important; }
[data-testid="stSidebar"] hr { border-color: #2B4560; }
.brand { font-family: 'Sora', sans-serif; font-weight: 700; font-size: 1.15rem; line-height: 1.25; }
.brand small { display:block; font-family:'Nunito Sans',sans-serif; font-weight:400; opacity:.75; margin-top:.35rem; font-size:.82rem; }
.lede { font-size: 1.12rem; line-height: 1.6; max-width: 38rem; }
.step-note { color:#4A6075; font-size:.92rem; }
[data-testid="stMetricValue"] { font-family: 'Sora', sans-serif; }
.banner { background: linear-gradient(90deg,#12263A,#0E7C86); color:#fff; border-radius:16px; padding:1.1rem 1.4rem; font-family:'Sora',sans-serif; font-weight:600; letter-spacing:.02em; }
.member { background:#fff; border:1px solid #D9E0E7; border-radius:16px; padding:1.1rem 1.1rem 1.3rem; box-shadow:0 6px 18px rgba(18,38,58,.07); height:100%; }
.member .ph { width:100%; aspect-ratio:3/4; object-fit:cover; border-radius:12px; display:block; }
.member .av { width:100%; aspect-ratio:3/4; border-radius:12px; display:flex; align-items:center; justify-content:center; background:linear-gradient(160deg,#12263A,#0E7C86); color:#fff; font-family:'Sora',sans-serif; font-size:3rem; font-weight:700; }
.member h3, .info-card h3 { color:#12263A !important; }
.member li, .member b, .info-card li, .info-card b { color:#12263A !important; }
.member h3 { text-align:center; margin:.9rem 0 .2rem; font-size:1.15rem; text-transform:uppercase; }
.member .nim { text-align:center; font-weight:700; color:#4A6075; }
.member .role { display:block; width:fit-content; margin:.7rem auto; background:#0E7C86; color:#fff; border-radius:999px; padding:.35rem .9rem; font-size:.82rem; font-weight:700; text-align:center; }
.member ul { padding-left:1.1rem; margin:.3rem 0 0; font-size:.93rem; }
.info-card { background:#fff; border:1px solid #D9E0E7; border-radius:16px; padding:1.1rem 1.3rem; box-shadow:0 6px 18px rgba(18,38,58,.07); height:100%; }
.foot { text-align:center; color:#4A6075; font-size:.85rem; border-top:1px solid #D9E0E7; padding-top:1rem; margin-top:2rem; }
@media (max-width: 640px) { .block-container { padding-left: 1rem; padding-right: 1rem; } }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

HERO_SVG = f"""
<!doctype html><html><body style="margin:0;background:transparent">
<svg viewBox="0 0 360 240" width="100%" xmlns="http://www.w3.org/2000/svg" role="img"
     aria-label="Vectors A and B and their sum A plus B drawn on graph paper">
  <defs>
    <pattern id="g" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M20 0H0V20" fill="none" stroke="{GRID}" stroke-width="1"/></pattern>
    <marker id="mA" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{COL_A}"/></marker>
    <marker id="mB" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{COL_B}"/></marker>
    <marker id="mR" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{COL_R}"/></marker>
  </defs>
  <rect width="360" height="240" rx="10" fill="#FFFFFF"/>
  <rect width="360" height="240" rx="10" fill="url(#g)"/>
  <line x1="40" y1="205" x2="350" y2="205" stroke="{INK}" stroke-width="1.5"/>
  <line x1="40" y1="205" x2="40" y2="12" stroke="{INK}" stroke-width="1.5"/>
  <line x1="210" y1="150" x2="265" y2="25" stroke="{COL_H}" stroke-width="2" stroke-dasharray="5 4"/>
  <line x1="95" y1="80" x2="265" y2="25" stroke="{COL_H}" stroke-width="2" stroke-dasharray="5 4"/>
  <line x1="40" y1="205" x2="210" y2="150" stroke="{COL_A}" stroke-width="3.5" marker-end="url(#mA)"/>
  <line x1="40" y1="205" x2="95" y2="80" stroke="{COL_B}" stroke-width="3.5" marker-end="url(#mB)"/>
  <line x1="40" y1="205" x2="265" y2="25" stroke="{COL_R}" stroke-width="3.5" marker-end="url(#mR)"/>
  <g font-family="Sora, sans-serif" font-size="15" font-weight="700">
    <text x="150" y="190" fill="{COL_A}">A</text>
    <text x="58" y="125" fill="{COL_B}">B</text>
    <text x="165" y="96" fill="{COL_R}">A + B</text>
  </g>
</svg></body></html>
"""

# --------------------------------------------------------------------------
# Formatting helpers
# --------------------------------------------------------------------------

def num(x: float, nd: int = 4) -> str:
    """Compact number: up to `nd` decimals, no trailing zeros, no '-0'."""
    x = float(x)
    if abs(x) < 0.5 * 10 ** (-nd):
        return "0"
    s = f"{x:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def par(x: float) -> str:
    """Number wrapped in parentheses when negative (for substitutions)."""
    return f"({num(x)})" if x < 0 else num(x)


def vec_tex(v) -> str:
    return r"\begin{bmatrix}" + r" \\ ".join(num(c) for c in v) + r"\end{bmatrix}"


def expr_tex(items) -> str:
    return r"\begin{bmatrix}" + r" \\ ".join(items) + r"\end{bmatrix}"


def mat_tex(M) -> str:
    rows = [" & ".join(num(c) for c in row) for row in np.asarray(M)]
    return r"\begin{bmatrix}" + r" \\ ".join(rows) + r"\end{bmatrix}"


def is_zero(v) -> bool:
    return bool(np.allclose(v, 0.0, atol=1e-12))


# --------------------------------------------------------------------------
# Plot helper (2D and 3D share one interface)
# --------------------------------------------------------------------------
class Canvas:
    def __init__(self, dim: int, points, height: int = 520):
        self.dim = dim
        pts = np.array([list(p) for p in points] + [[0.0] * dim], dtype=float)
        lo, hi = pts.min(axis=0), pts.max(axis=0)
        self.fig = go.Figure()
        common = dict(gridcolor=GRID, zerolinecolor=INK, zerolinewidth=2, linecolor=INK)
        if dim == 2:
            span = max(float((hi - lo).max()), 1.0)
            pad = 0.15 * span
            self.span = span
            self.fig.update_xaxes(range=[lo[0] - pad, hi[0] + pad], title="x", **common)
            self.fig.update_yaxes(range=[lo[1] - pad, hi[1] + pad], title="y",
                                  scaleanchor="x", scaleratio=1, **common)
            self.fig.update_layout(plot_bgcolor="#FFFFFF")
        else:
            g_lo, g_hi = float(lo.min()), float(hi.max())
            span = max(g_hi - g_lo, 1.0)
            pad = 0.15 * span
            self.span = span
            rng = [g_lo - pad, g_hi + pad]
            ax = dict(range=rng, backgroundcolor="#FFFFFF", showbackground=True, **common)
            self.fig.update_layout(scene=dict(
                xaxis=dict(title="x", **ax), yaxis=dict(title="y", **ax),
                zaxis=dict(title="z", **ax), aspectmode="cube",
                camera=dict(eye=dict(x=1.6, y=1.6, z=1.0))))
        self.fig.update_layout(
            height=height, margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)", font=dict(family="Nunito Sans, sans-serif", color=INK),
            legend=dict(orientation="h", yanchor="bottom", y=1.01, x=0),
        )

    # ---- drawing primitives
    def vec(self, v, origin=None, name="", color=INK, dash=None, arrow=True,
            width=4, label=True):
        v = np.asarray(v, dtype=float)
        o = np.zeros(self.dim) if origin is None else np.asarray(origin, dtype=float)
        t = o + v
        n = float(np.linalg.norm(v))
        hover = f"{name}: ({', '.join(num(c) for c in v)})"
        if self.dim == 2:
            self.fig.add_trace(go.Scatter(
                x=[o[0], t[0]], y=[o[1], t[1]], mode="lines", name=name,
                line=dict(color=color, width=width, dash=dash), hovertext=hover, hoverinfo="text"))
            if arrow and n > 1e-12:
                self.fig.add_annotation(x=t[0], y=t[1], ax=o[0], ay=o[1], xref="x", yref="y",
                                        axref="x", ayref="y", showarrow=True, text="",
                                        arrowhead=3, arrowsize=1.3, arrowwidth=width,
                                        arrowcolor=color)
            if label and name:
                self.fig.add_trace(go.Scatter(x=[t[0]], y=[t[1]], mode="text", text=[name],
                                              textposition="top right", showlegend=False,
                                              textfont=dict(color=color, size=14),
                                              hoverinfo="skip"))
        else:
            self.fig.add_trace(go.Scatter3d(
                x=[o[0], t[0]], y=[o[1], t[1]], z=[o[2], t[2]], mode="lines", name=name,
                line=dict(color=color, width=width + 2, dash=dash if dash else "solid"),
                hovertext=hover, hoverinfo="text"))
            if arrow and n > 1e-12:
                self._cone(t, v / n, min(0.12 * self.span, 0.35 * n), color)
            if label and name:
                self.fig.add_trace(go.Scatter3d(x=[t[0]], y=[t[1]], z=[t[2]], mode="text",
                                                text=[name], showlegend=False,
                                                textfont=dict(color=color, size=14),
                                                hoverinfo="skip"))

    def _cone(self, tip, d, length, color, n=18):
        a = np.array([1.0, 0, 0]) if abs(d[0]) < 0.9 else np.array([0, 1.0, 0])
        e1 = np.cross(d, a)
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(d, e1)
        base = tip - d * length
        r = 0.4 * length
        th = np.linspace(0, 2 * np.pi, n, endpoint=False)
        ring = base + r * (np.outer(np.cos(th), e1) + np.outer(np.sin(th), e2))
        verts = np.vstack([ring, tip[None, :], base[None, :]])
        ti, bi = n, n + 1
        I, J, K = [], [], []
        for k in range(n):
            k2 = (k + 1) % n
            I += [k, k]; J += [k2, k2]; K += [ti, bi]
        self.fig.add_trace(go.Mesh3d(x=verts[:, 0], y=verts[:, 1], z=verts[:, 2],
                                     i=I, j=J, k=K, color=color, flatshading=True,
                                     hoverinfo="skip", showlegend=False))

    def line(self, pts, name="", color=COL_H, dash="dot", width=3):
        P = np.asarray(pts, dtype=float)
        if self.dim == 2:
            self.fig.add_trace(go.Scatter(x=P[:, 0], y=P[:, 1], mode="lines", name=name,
                                          line=dict(color=color, width=width, dash=dash),
                                          hoverinfo="skip", showlegend=bool(name)))
        else:
            self.fig.add_trace(go.Scatter3d(x=P[:, 0], y=P[:, 1], z=P[:, 2], mode="lines",
                                            name=name, line=dict(color=color, width=width + 1,
                                                                 dash=dash),
                                            hoverinfo="skip", showlegend=bool(name)))

    def arc(self, a, b, name="angle", color=COL_H):
        """Arc between directions of a and b (works in 2D and 3D)."""
        na, nb = np.linalg.norm(a), np.linalg.norm(b)
        if na < 1e-12 or nb < 1e-12:
            return
        u, w = np.asarray(a) / na, np.asarray(b) / nb
        th = math.acos(float(np.clip(u @ w, -1, 1)))
        if th < 1e-6 or abs(th - math.pi) < 1e-6:
            return
        r = 0.3 * min(na, nb)
        ts = np.linspace(0, 1, 40)
        pts = [r * (math.sin((1 - t) * th) * u + math.sin(t * th) * w) / math.sin(th) for t in ts]
        self.line(pts, name=name, color=color, dash=None, width=3)

    def parallelogram(self, a, b, color=COL_R):
        a, b = np.asarray(a, float), np.asarray(b, float)
        P = np.array([np.zeros(self.dim), a, a + b, b])
        if self.dim == 2:
            self.fig.add_trace(go.Scatter(x=list(P[:, 0]) + [0], y=list(P[:, 1]) + [0],
                                          fill="toself", mode="lines", line=dict(width=0),
                                          fillcolor="rgba(91,63,164,0.12)", hoverinfo="skip",
                                          showlegend=False))
        else:
            self.fig.add_trace(go.Mesh3d(x=P[:, 0], y=P[:, 1], z=P[:, 2], i=[0, 0], j=[1, 2],
                                         k=[2, 3], color=color, opacity=0.22,
                                         hoverinfo="skip", showlegend=False, name="area"))

    def show(self):
        st.plotly_chart(self.fig, width="stretch", config={"displaylogo": False})


# --------------------------------------------------------------------------
# Menu 1: Vector Operations and Visualization
# --------------------------------------------------------------------------
OPERATIONS = [
    "Vector Addition",
    "Vector Subtraction",
    "Scalar Multiplication",
    "Dot Product",
    "Cross Product",
    "Vector Magnitude",
    "Angle Between Two Vectors",
    "Vector Projection",
]
SINGLE_VECTOR_OPS = {"Scalar Multiplication", "Vector Magnitude"}

OP_BLURB = {
    "Vector Addition": "Add two vectors component by component. Geometrically, place B at the tip of A.",
    "Vector Subtraction": "A − B is the vector that points from the tip of B to the tip of A.",
    "Scalar Multiplication": "Multiplying by k stretches (|k| > 1), shrinks (|k| < 1) or flips (k < 0) a vector.",
    "Dot Product": "A · B is a single number that measures how much two vectors point the same way.",
    "Cross Product": "A × B is a 3D vector perpendicular to both A and B; its length is the area of their parallelogram.",
    "Vector Magnitude": "The magnitude |A| is the length of the vector; dividing by it gives the unit vector.",
    "Angle Between Two Vectors": "The angle comes from the dot product: cos θ = (A · B) / (|A||B|).",
    "Vector Projection": "The projection of A onto B is the shadow A casts along the direction of B.",
}


def vector_input(label: str, dim: int, defaults, color: str) -> np.ndarray:
    axes = "xyz"[:dim]
    st.markdown(f"<span style='color:{color};font-weight:700'>Vector {label}</span>",
                unsafe_allow_html=True)
    cols = st.columns(dim)
    vals = []
    for i, col in enumerate(cols):
        vals.append(col.number_input(f"{label}: {axes[i]}", value=float(defaults[i]), step=0.5,
                                     format="%g", key=f"vec_{label}_{i}"))
    return np.array(vals, dtype=float)


def page_vectors():
    st.title("Vector Operations")
    st.write("Choose an operation, enter the components, and read the result as numbers, "
             "worked steps and a graph.")

    op = st.selectbox("Operation", OPERATIONS, key="vec_op")
    st.caption(OP_BLURB[op])

    with st.container(border=True):
        st.subheader("1 · Input")
        if op == "Cross Product":
            dim = 3
            st.info("The cross product is only defined for three-dimensional vectors, "
                    "so this operation always uses 3D.")
        else:
            dim = 3 if st.radio("Dimension", ["2D", "3D"], horizontal=True, key="vec_dim") == "3D" else 2
        two = op not in SINGLE_VECTOR_OPS
        defaults_a = [3, 2, 1]
        defaults_b = [1, 4, 2]
        c1, c2 = st.columns(2) if two else (st.container(), None)
        with c1:
            A = vector_input("A", dim, defaults_a, COL_A)
        B = None
        if two:
            with c2:
                B = vector_input("B", dim, defaults_b, COL_B)
        k = 1.0
        if op == "Scalar Multiplication":
            k = st.number_input("Scalar k", value=2.0, step=0.5, format="%g", key="vec_k")

    vals = list(A) + (list(B) if B is not None else []) + [k]
    if max(abs(v) for v in vals) > 1e6:
        st.warning("Very large components make the graph hard to read. Try values below 1,000,000.")

    RENDER = {
        "Vector Addition": op_add, "Vector Subtraction": op_sub,
        "Scalar Multiplication": op_scalar, "Dot Product": op_dot,
        "Cross Product": op_cross, "Vector Magnitude": op_magnitude,
        "Angle Between Two Vectors": op_angle, "Vector Projection": op_projection,
    }
    RENDER[op](dim, A, B, k)


def result_header(title: str):
    st.subheader(title)


def op_add(dim, A, B, k):
    R = A + B
    with st.container(border=True):
        result_header("2 · Calculation")
        st.latex(r"\vec A+\vec B=" + vec_tex(A) + "+" + vec_tex(B))
        st.latex(r"=" + expr_tex([f"{num(a)}+{par(b)}" for a, b in zip(A, B)]))
        st.latex(r"=" + vec_tex(R))
        st.success(f"A + B = ({', '.join(num(c) for c in R)})")
    with st.container(border=True):
        result_header("3 · Visualization")
        cv = Canvas(dim, [A, B, R])
        cv.parallelogram(A, B) if dim == 2 else None
        cv.vec(A, name="A", color=COL_A)
        cv.vec(B, name="B", color=COL_B)
        cv.vec(B, origin=A, name="B from tip of A", color=COL_B, dash="dot", label=False)
        cv.vec(A, origin=B, name="A from tip of B", color=COL_A, dash="dot", label=False)
        cv.vec(R, name="A + B", color=COL_R, width=5)
        cv.show()
        st.caption("The dotted copies complete the parallelogram; the diagonal from the origin is A + B.")


def op_sub(dim, A, B, k):
    R = A - B
    with st.container(border=True):
        result_header("2 · Calculation")
        st.latex(r"\vec A-\vec B=" + vec_tex(A) + "-" + vec_tex(B))
        st.latex(r"=" + expr_tex([f"{num(a)}-{par(b)}" for a, b in zip(A, B)]))
        st.latex(r"=" + vec_tex(R))
        st.success(f"A − B = ({', '.join(num(c) for c in R)})")
    with st.container(border=True):
        result_header("3 · Visualization")
        cv = Canvas(dim, [A, B, R])
        cv.vec(A, name="A", color=COL_A)
        cv.vec(B, name="B", color=COL_B)
        cv.vec(R, name="A − B", color=COL_R, width=5)
        cv.vec(R, origin=B, name="A − B from tip of B", color=COL_R, dash="dot", label=False)
        cv.show()
        st.caption("The dotted copy runs from the tip of B to the tip of A, which is exactly A − B.")


def op_scalar(dim, A, B, k):
    R = k * A
    with st.container(border=True):
        result_header("2 · Calculation")
        st.latex(r"k\vec A=" + num(k) + r"\cdot" + vec_tex(A))
        st.latex(r"=" + expr_tex([f"{par(k)}\\cdot{par(a)}" for a in A]))
        st.latex(r"=" + vec_tex(R))
        nA, nR = np.linalg.norm(A), np.linalg.norm(R)
        c1, c2, c3 = st.columns(3)
        c1.metric("|A|", num(nA))
        c2.metric("|kA|", num(nR))
        c3.metric("|k| · |A|", num(abs(k) * nA))
        if k == 0:
            st.info("k = 0 gives the zero vector, which has no direction.")
        elif k < 0:
            st.info("k < 0: the direction is reversed and the length is scaled by |k|.")
        elif k > 1:
            st.info("k > 1: same direction, longer.")
        elif k == 1:
            st.info("k = 1: the vector is unchanged.")
        else:
            st.info("0 < k < 1: same direction, shorter.")
    with st.container(border=True):
        result_header("3 · Visualization")
        cv = Canvas(dim, [A, R])
        cv.vec(A, name="A", color=COL_A)
        if not is_zero(R):
            cv.vec(R, name=f"{num(k)}A", color=COL_R, width=5)
        cv.show()


def op_dot(dim, A, B, k):
    d = float(A @ B)
    nA, nB = np.linalg.norm(A), np.linalg.norm(B)
    with st.container(border=True):
        result_header("2 · Calculation")
        st.latex(r"\vec A\cdot\vec B=\sum_i a_ib_i=" +
                 "+".join(f"{par(a)}\\cdot{par(b)}" for a, b in zip(A, B)))
        st.latex(r"=" + "+".join(num(a * b) for a, b in zip(A, B)) + "=" + num(d))
        st.metric("A · B", num(d))
        if abs(d) < 1e-9:
            st.info("A · B = 0, so A and B are orthogonal (perpendicular).")
        elif d > 0:
            st.info("A · B > 0, so the angle between the vectors is acute (less than 90°).")
        else:
            st.info("A · B < 0, so the angle between the vectors is obtuse (more than 90°).")
        if nA > 0 and nB > 0:
            th = math.degrees(math.acos(float(np.clip(d / (nA * nB), -1, 1))))
            st.caption(f"Equivalent form: |A||B|cos θ = {num(nA)} · {num(nB)} · cos({num(th)}°) = {num(d)}")
    with st.container(border=True):
        result_header("3 · Visualization")
        cv = Canvas(dim, [A, B])
        cv.vec(A, name="A", color=COL_A)
        cv.vec(B, name="B", color=COL_B)
        cv.arc(A, B, name="θ")
        cv.show()


def op_cross(dim, A, B, k):
    R = np.cross(A, B)
    a1, a2, a3 = A
    b1, b2, b3 = B
    with st.container(border=True):
        result_header("2 · Calculation")
        st.latex(r"\vec A\times\vec B=\begin{vmatrix}\hat\imath&\hat\jmath&\hat k\\"
                 f"{num(a1)}&{num(a2)}&{num(a3)}\\\\{num(b1)}&{num(b2)}&{num(b3)}"
                 r"\end{vmatrix}")
        st.latex(
            r"=\hat\imath\,(" f"{par(a2)}\\cdot{par(b3)}-{par(a3)}\\cdot{par(b2)}"
            r")-\hat\jmath\,(" f"{par(a1)}\\cdot{par(b3)}-{par(a3)}\\cdot{par(b1)}"
            r")+\hat k\,(" f"{par(a1)}\\cdot{par(b2)}-{par(a2)}\\cdot{par(b1)})")
        st.latex(r"=" + vec_tex(R))
        area = float(np.linalg.norm(R))
        c1, c2, c3 = st.columns(3)
        c1.metric("|A × B| (area)", num(area))
        c2.metric("A · (A × B)", num(float(A @ R)))
        c3.metric("B · (A × B)", num(float(B @ R)))
        if is_zero(R):
            st.warning("A × B is the zero vector: A and B are parallel (or one of them is zero), "
                       "so they do not span a parallelogram.")
        else:
            st.success(f"A × B = ({', '.join(num(c) for c in R)}). Both dot products above are 0, "
                       "confirming that the result is perpendicular to A and to B.")
    with st.container(border=True):
        result_header("3 · Visualization (3D)")
        cv = Canvas(3, [A, B, R, A + B], height=560)
        cv.parallelogram(A, B)
        cv.vec(A, name="A", color=COL_A)
        cv.vec(B, name="B", color=COL_B)
        if not is_zero(R):
            cv.vec(R, name="A × B", color=COL_R, width=5)
        cv.show()
        st.caption("The shaded parallelogram is spanned by A and B; its area equals |A × B|. "
                   "Drag the plot to rotate it.")


def op_magnitude(dim, A, B, k):
    n = float(np.linalg.norm(A))
    with st.container(border=True):
        result_header("2 · Calculation")
        sq = "+".join(f"{par(a)}^2" for a in A)
        st.latex(r"|\vec A|=\sqrt{" + "+".join(f"a_{i+1}^2" for i in range(dim)) + "}")
        st.latex(r"=\sqrt{" + sq + "}=\\sqrt{" + num(float(A @ A)) + "}=" + num(n))
        st.metric("|A|", num(n))
        if n < 1e-12:
            st.warning("A is the zero vector: its magnitude is 0 and it has no unit vector.")
        else:
            u = A / n
            st.latex(r"\hat A=\frac{\vec A}{|\vec A|}=" + vec_tex(u))
    with st.container(border=True):
        result_header("3 · Visualization")
        pts = [A] + ([A / n] if n > 1e-12 else [])
        cv = Canvas(dim, pts)
        cv.vec(A, name="A", color=COL_A)
        if n > 1e-12:
            cv.vec(A / n, name="Â (unit)", color=COL_R, width=5)
        cv.show()


def _need_nonzero(*vs) -> bool:
    for name, v in vs:
        if is_zero(v):
            st.error(f"Vector {name} is the zero vector, so this operation is undefined. "
                     f"Change at least one component of {name}.")
            return False
    return True


def op_angle(dim, A, B, k):
    if not _need_nonzero(("A", A), ("B", B)):
        return
    nA, nB = float(np.linalg.norm(A)), float(np.linalg.norm(B))
    d = float(A @ B)
    c = float(np.clip(d / (nA * nB), -1, 1))
    th = math.acos(c)
    with st.container(border=True):
        result_header("2 · Calculation")
        st.latex(r"\cos\theta=\frac{\vec A\cdot\vec B}{|\vec A||\vec B|}=\frac{" + num(d) + "}{" +
                 num(nA) + r"\cdot" + num(nB) + "}=" + num(c))
        st.latex(r"\theta=\arccos(" + num(c) + ")=" + num(math.degrees(th)) + r"^\circ")
        c1, c2 = st.columns(2)
        c1.metric("θ (degrees)", num(math.degrees(th)))
        c2.metric("θ (radians)", num(th))
    with st.container(border=True):
        result_header("3 · Visualization")
        cv = Canvas(dim, [A, B])
        cv.vec(A, name="A", color=COL_A)
        cv.vec(B, name="B", color=COL_B)
        cv.arc(A, B, name=f"θ = {num(math.degrees(th))}°")
        cv.show()


def op_projection(dim, A, B, k):
    if not _need_nonzero(("B", B)):
        return
    bb = float(B @ B)
    d = float(A @ B)
    P = (d / bb) * B
    perp = A - P
    with st.container(border=True):
        result_header("2 · Calculation")
        st.latex(r"\mathrm{proj}_{\vec B}\vec A=\frac{\vec A\cdot\vec B}{\vec B\cdot\vec B}\,\vec B=\frac{" +
                 num(d) + "}{" + num(bb) + r"}" + vec_tex(B))
        st.latex(r"=" + num(d / bb) + r"\cdot" + vec_tex(B) + "=" + vec_tex(P))
        c1, c2 = st.columns(2)
        c1.metric("Scalar projection (A · B / |B|)", num(d / math.sqrt(bb)))
        c2.metric("|proj| ", num(float(np.linalg.norm(P))))
        st.latex(r"\vec A_\perp=\vec A-\mathrm{proj}_{\vec B}\vec A=" + vec_tex(perp))
    with st.container(border=True):
        result_header("3 · Visualization")
        cv = Canvas(dim, [A, B, P])
        cv.vec(A, name="A", color=COL_A)
        cv.vec(B, name="B", color=COL_B)
        if not is_zero(P):
            cv.vec(P, name="proj_B A", color=COL_R, width=5)
        if not is_zero(perp):
            cv.vec(perp, origin=P, name="A − proj (perpendicular part)", color=COL_H,
                   dash="dot", label=False)
        cv.show()
        st.caption("The dotted segment meets B at a right angle: it is the part of A that is "
                   "not along B.")


# --------------------------------------------------------------------------
# Menu 2: Geometric Transformations
# --------------------------------------------------------------------------
MAX_INPUT_SIDE = 640
MAX_OUTPUT_SIDE = 2400
TRANSFORMS = ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"]

GENERAL_FORMS = {
    "Rotation": r"R(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{bmatrix}",
    "Scaling": r"S=\begin{bmatrix}s_x&0&0\\0&s_y&0\\0&0&1\end{bmatrix}",
    "Reflection": r"\text{e.g. across the x-axis: }\begin{bmatrix}1&0&0\\0&-1&0\\0&0&1\end{bmatrix}",
    "Shearing": r"H=\begin{bmatrix}1&sh_x&0\\sh_y&1&0\\0&0&1\end{bmatrix}",
    "Translation": r"T=\begin{bmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{bmatrix}",
}


def sample_image() -> Image.Image:
    """An asymmetric picture so rotations, flips and shears are easy to see."""
    w, h = 480, 320
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        for x in range(w):
            t = (x / w + y / h) / 2
            px[x, y] = (int(18 + 30 * t), int(38 + 90 * t), int(58 + 110 * t))
    d = ImageDraw.Draw(img)
    for gx in range(0, w, 40):
        d.line([(gx, 0), (gx, h)], fill=(255, 255, 255), width=1)
    for gy in range(0, h, 40):
        d.line([(0, gy), (w, gy)], fill=(255, 255, 255), width=1)
    d.rectangle([150, 60, 190, 260], fill=(228, 87, 46))       # F stem
    d.rectangle([150, 60, 310, 100], fill=(228, 87, 46))       # F top bar
    d.rectangle([190, 140, 280, 175], fill=(228, 87, 46))      # F middle bar
    d.ellipse([400, 20, 460, 80], fill=(242, 190, 60))         # marker, top right
    d.polygon([(20, 300), (80, 300), (20, 240)], fill=(255, 255, 255))  # marker, bottom left
    return img


def load_image(file) -> Image.Image:
    img = Image.open(file)
    img = ImageOps.exif_transpose(img)
    if img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGBA")
        bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
        img = Image.alpha_composite(bg, img)
    img = img.convert("RGB")
    img.thumbnail((MAX_INPUT_SIDE, MAX_INPUT_SIDE))
    return img


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def T_rotation(deg):
    t = math.radians(deg)
    c, s = math.cos(t), math.sin(t)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])


def T_scaling(sx, sy):
    return np.array([[sx, 0, 0], [0, sy, 0], [0, 0, 1.0]])


def T_shear(shx, shy):
    return np.array([[1, shx, 0], [shy, 1, 0], [0, 0, 1.0]])


def T_translation(tx, ty):
    return np.array([[1, 0, tx], [0, 1, ty], [0, 0, 1.0]])


REFLECTIONS = {
    "x-axis (flip vertically)": np.array([[1, 0, 0], [0, -1, 0], [0, 0, 1.0]]),
    "y-axis (flip horizontally)": np.array([[-1, 0, 0], [0, 1, 0], [0, 0, 1.0]]),
    "line y = x": np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1.0]]),
    "line y = −x": np.array([[0, -1, 0], [-1, 0, 0], [0, 0, 1.0]]),
    "origin (point reflection)": np.array([[-1, 0, 0], [0, -1, 0], [0, 0, 1.0]]),
}


def apply_transform(img: Image.Image, M: np.ndarray, expand: bool, bg, show_frame: bool):
    """Warp `img` with M (math coordinates: origin at the image centre, y up)."""
    w, h = img.size
    cx, cy = w / 2, h / 2
    P = np.array([[1, 0, -cx], [0, -1, cy], [0, 0, 1.0]])       # pixel -> math
    F = np.linalg.inv(P) @ M @ P                                # pixel -> pixel
    corners = np.array([[0, 0, 1], [w, 0, 1], [w, h, 1], [0, h, 1]], dtype=float).T
    moved = F @ corners
    if expand:
        xs = np.concatenate([corners[0], moved[0]])
        ys = np.concatenate([corners[1], moved[1]])
        minx, maxx, miny, maxy = xs.min(), xs.max(), ys.min(), ys.max()
    else:
        minx, miny, maxx, maxy = 0.0, 0.0, float(w), float(h)
    f = min(1.0, MAX_OUTPUT_SIDE / max(maxx - minx, maxy - miny, 1.0))
    S = np.array([[f, 0, -minx * f], [0, f, -miny * f], [0, 0, 1.0]])
    Fp = S @ F
    W, H = max(1, math.ceil((maxx - minx) * f)), max(1, math.ceil((maxy - miny) * f))
    G = np.linalg.inv(Fp)
    out = img.transform((W, H), Image.Transform.AFFINE,
                        (G[0, 0], G[0, 1], G[0, 2], G[1, 0], G[1, 1], G[1, 2]),
                        resample=Image.Resampling.BILINEAR, fillcolor=bg)
    if show_frame:
        fr = (S @ corners)[:2].T
        d = ImageDraw.Draw(out)
        d.line([tuple(p) for p in fr] + [tuple(fr[0])], fill=(228, 87, 46), width=2)
    return out, f


def page_transformations():
    st.title("Geometric Transformations")
    st.write("Upload an image, pick a transformation and adjust its parameters. "
             "Every transformation is a 3×3 matrix applied to the image's points.")

    with st.container(border=True):
        st.subheader("1 · Image and transformation")
        up = st.file_uploader("Upload an image (PNG or JPG)", type=["png", "jpg", "jpeg"])
        img = None
        if up is not None:
            try:
                img = load_image(up)
            except Exception:
                st.error("This file could not be read as an image. Upload a valid PNG or JPG file.")
        if img is None:
            img = sample_image()
            st.caption("No image uploaded yet, so a sample picture is shown. "
                       "Its asymmetric letter makes every transformation easy to recognise.")
        tname = st.selectbox("Transformation", TRANSFORMS, key="tf_name")

        st.markdown("**Parameters**")
        params: dict[str, str] = {}
        w, h = img.size
        if tname == "Rotation":
            ang = st.slider("Angle θ (degrees, counter-clockwise)", -360, 360, 30, key="tf_rot")
            M = T_rotation(ang)
            params = {"Angle θ": f"{ang}°", "Centre": "image centre"}
        elif tname == "Scaling":
            uni = st.checkbox("Uniform scaling (sx = sy)", value=False, key="tf_uni")
            sx = st.slider("Scale factor sx", 0.1, 3.0, 1.5, 0.1, key="tf_sx")
            sy = sx if uni else st.slider("Scale factor sy", 0.1, 3.0, 0.7, 0.1, key="tf_sy")
            M = T_scaling(sx, sy)
            params = {"sx": num(sx), "sy": num(sy)}
        elif tname == "Reflection":
            axis = st.radio("Reflect across", list(REFLECTIONS), key="tf_ref")
            M = REFLECTIONS[axis]
            params = {"Reflect across": axis, "Axes pass through": "image centre"}
        elif tname == "Shearing":
            shx = st.slider("Horizontal shear shx (x' = x + shx·y)", -1.0, 1.0, 0.5, 0.05, key="tf_shx")
            shy = st.slider("Vertical shear shy (y' = y + shy·x)", -1.0, 1.0, 0.0, 0.05, key="tf_shy")
            M = T_shear(shx, shy)
            params = {"shx": num(shx), "shy": num(shy)}
        else:
            tx = st.slider("Shift tx (pixels, positive = right)", -w, w, int(w * 0.25), key="tf_tx")
            ty = st.slider("Shift ty (pixels, positive = up)", -h, h, int(h * 0.15), key="tf_ty")
            M = T_translation(tx, ty)
            params = {"tx": f"{tx} px", "ty": f"{ty} px"}

        o1, o2, o3 = st.columns(3)
        expand = o1.checkbox("Enlarge canvas to fit result", value=True, key="tf_expand")
        show_frame = o2.checkbox("Outline the original frame", value=True, key="tf_frame")
        bgc = o3.color_picker("Empty-area colour", "#FFFFFF", key="tf_bg")

    if abs(np.linalg.det(M[:2, :2])) < 1e-9:
        st.error("This matrix is singular (determinant 0), so the picture would collapse and "
                 "cannot be drawn. Choose non-zero scale factors.")
        return

    out, f = apply_transform(img, M, expand, hex_to_rgb(bgc), show_frame)

    with st.container(border=True):
        st.subheader("2 · Original and transformed image")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Original**")
            st.image(img, caption=f"{w} × {h} px", width="stretch")
        with c2:
            st.markdown("**Transformed**")
            st.image(out, caption=f"{out.size[0]} × {out.size[1]} px", width="stretch")
        if f < 1:
            st.caption("The result was scaled down to keep the page responsive.")
        buf = io.BytesIO()
        out.save(buf, format="PNG")
        st.download_button("Download transformed image (PNG)", buf.getvalue(),
                           file_name=f"{tname.lower()}_result.png", mime="image/png")

    with st.container(border=True):
        st.subheader("3 · Parameters and transformation matrix")
        left, right = st.columns([1, 2])
        with left:
            st.markdown(f"**{tname}**")
            for key, val in params.items():
                st.markdown(f"- {key}: `{val}`")
            st.metric("Determinant of the 2×2 part", num(float(np.linalg.det(M[:2, :2]))))
            st.caption("Area scales by |det|. A negative determinant means the picture is mirrored.")
        with right:
            st.latex(r"\text{General form: }" + GENERAL_FORMS[tname])
            st.latex(r"M=" + mat_tex(M))
            st.latex(r"\begin{bmatrix}x'\\y'\\1\end{bmatrix}=M\begin{bmatrix}x\\y\\1\end{bmatrix}")
            st.caption("Coordinates are measured from the image centre with y pointing up. "
                       "A 3×3 matrix (homogeneous coordinates) lets translation be written "
                       "as a matrix product too.")

    with st.expander("See what happens to the image corners"):
        hw, hh = w / 2, h / 2
        rect = np.array([[-hw, -hh, 1], [hw, -hh, 1], [hw, hh, 1], [-hw, hh, 1], [-hw, -hh, 1]]).T
        mv = M @ rect
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=rect[0], y=rect[1], mode="lines+markers", name="Original",
                                 line=dict(color=COL_A, width=3), fill="toself",
                                 fillcolor="rgba(228,87,46,0.10)"))
        fig.add_trace(go.Scatter(x=mv[0], y=mv[1], mode="lines+markers", name="Transformed",
                                 line=dict(color=COL_B, width=3), fill="toself",
                                 fillcolor="rgba(14,124,134,0.12)"))
        fig.update_xaxes(title="x", gridcolor=GRID, zerolinecolor=INK, zerolinewidth=2)
        fig.update_yaxes(title="y", gridcolor=GRID, zerolinecolor=INK, zerolinewidth=2,
                         scaleanchor="x", scaleratio=1)
        fig.update_layout(height=440, margin=dict(l=10, r=10, t=10, b=10),
                          plot_bgcolor="#FFFFFF", paper_bgcolor="rgba(0,0,0,0)",
                          legend=dict(orientation="h", y=1.05))
        st.plotly_chart(fig, width="stretch", config={"displaylogo": False})
        st.caption("The rectangle is the image boundary before and after applying M.")


# --------------------------------------------------------------------------
# Team Profiles
# --------------------------------------------------------------------------
import base64
import html as _html
import os


def _photo_html(member: dict) -> str:
    path = member.get("photo", "")
    if path and not os.path.isabs(path):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), path)
    if path and os.path.exists(path):
        ext = os.path.splitext(path)[1].lower().lstrip(".")
        mime = "jpeg" if ext in ("jpg", "jpeg") else ext
        with open(path, "rb") as fh:
            b64 = base64.b64encode(fh.read()).decode()
        return f"<img class='ph' src='data:image/{mime};base64,{b64}' alt='{_html.escape(member['name'])}'>"
    initials = "".join(w[0] for w in member["name"].split()[:2]).upper()
    return f"<div class='av'>{_html.escape(initials)}</div>"


def _member_card(m: dict) -> str:
    items = "".join(f"<li>{_html.escape(c)}</li>" for c in m.get("contributions", []))
    return (
        "<div class='member'>" + _photo_html(m) +
        f"<h3>{_html.escape(m['name'])}</h3>"
        f"<div class='nim'>NIM: {_html.escape(m['nim'])}</div>"
        + (f"<span class='role'>{_html.escape(m['role'])}</span>" if m.get("role") else "")
        + (f"<b>Contributions:</b><ul>{items}</ul>" if items else "")
        + "</div>"
    )


def page_team():
    title = f"Group {GROUP_NUMBER}" if GROUP_NUMBER else "Our Team"
    st.markdown(f"<div class='banner'>📐 Linear Algebra Interactive Learning Tool · {_html.escape(title)}</div>",
                unsafe_allow_html=True)
    st.title("Team Member Profiles")
    st.subheader("Meet the team behind this project")
    per_row = 3
    for start in range(0, len(TEAM), per_row):
        chunk = TEAM[start:start + per_row]
        pad = (per_row - len(chunk)) / 2
        weights = ([pad] if pad else []) + [1] * len(chunk) + ([pad] if pad else [])
        cols = st.columns(weights)
        offset = 1 if pad else 0
        for col, m in zip(cols[offset:offset + len(chunk)], chunk):
            col.markdown(_member_card(m), unsafe_allow_html=True)
        st.write("")
    c1, c2 = st.columns(2)
    objs = "".join(f"<li>{_html.escape(o)}</li>" for o in PROJECT_OBJECTIVES)
    c1.markdown(f"<div class='info-card'><h3>🎯 Project Objectives</h3><ul>{objs}</ul></div>",
                unsafe_allow_html=True)
    techs = "".join(f"<li><b>{_html.escape(k)}:</b> {_html.escape(v)}</li>" for k, v in TECHNOLOGIES.items())
    c2.markdown(f"<div class='info-card'><h3>🛠️ Technologies Used</h3><ul>{techs}</ul></div>",
                unsafe_allow_html=True)
    st.markdown("<div class='foot'><b>Linear Algebra Interactive Learning Tool</b> · Final Project · "
                "Developed with Streamlit, NumPy, Plotly and Pillow</div>", unsafe_allow_html=True)


# --------------------------------------------------------------------------
# Home
# --------------------------------------------------------------------------

def go_to(page: str):
    st.session_state["nav"] = page


def page_home():
    left, right = st.columns([3, 2], vertical_alignment="center")
    with left:
        st.title("Linear Algebra Interactive Learning Tool")
        st.markdown(
            "<p class='lede'>Explore vectors and matrices by changing numbers and watching the "
            "geometry respond. Every result comes with its worked steps, its formula and a graph.</p>",
            unsafe_allow_html=True)
    with right:
        st.iframe(HERO_SVG, height=260)

    st.subheader("What this tool is for")
    st.write("Linear algebra is easier to trust once you have seen it. This app lets you compute "
             "with vectors and transform images with matrices, so you can check your own "
             "hand calculations and build intuition for what the formulas do.")

    c1, c2 = st.columns(2)
    with c1, st.container(border=True):
        st.markdown("#### Vector Operations")
        st.write("Addition, subtraction, scalar multiplication, dot product, cross product, "
                 "magnitude, angle between vectors and projection, in 2D or 3D. "
                 "The cross product is drawn in 3D.")
        st.button("Open Vector Operations", on_click=go_to, args=("Vector Operations",),
                  type="primary", width="stretch", key="home_vec")
    with c2, st.container(border=True):
        st.markdown("#### Geometric Transformations")
        st.write("Upload an image and apply rotation, scaling, reflection, shearing or "
                 "translation. See the parameters, the transformation matrix and the new image.")
        st.button("Open Geometric Transformations", on_click=go_to,
                  args=("Geometric Transformations",), type="primary", width="stretch",
                  key="home_tf")

    st.subheader("How to use it")
    st.markdown(
        "1. Pick a menu in the sidebar.\n"
        "2. Choose an operation or transformation.\n"
        "3. Enter components or move the sliders; results update immediately.\n"
        "4. Read the steps, then check them against the graph. Drag 3D plots to rotate them."
    )

    st.button("Meet the team", on_click=go_to, args=("Team Profiles",), key="home_team")


# --------------------------------------------------------------------------
# Navigation
# --------------------------------------------------------------------------
PAGES = {
    "Home": ("🏠", page_home),
    "Vector Operations": ("➕", page_vectors),
    "Geometric Transformations": ("🖼️", page_transformations),
    "Team Profiles": ("👥", page_team),
}

with st.sidebar:
    st.markdown("<div class='brand'>Linear Algebra<br>Interactive Learning Tool"
                "<small>Final project · vectors and matrices you can see</small></div>",
                unsafe_allow_html=True)
    st.divider()
    choice = st.radio("Menu", list(PAGES), key="nav", label_visibility="collapsed",
                      format_func=lambda p: f"{PAGES[p][0]}  {p}")
    st.divider()
    st.caption("Built with Python, Streamlit, NumPy, Plotly and Pillow.")

PAGES[choice][1]()
