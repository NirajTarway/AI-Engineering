import plotly.graph_objects as go  # missing? pip install plotly nbformat

BLUES = [[0, "#dbe9fb"], [0.5, "#5b9be6"], [1, "#123f73"]]


def space(steps, name, axes, start=0, camera=(1.7, -1.7, 1.0), **scene):
    """One 3D figure with a slider. steps: list of (label, title, traces); axes: three axis settings."""
    fig = go.Figure()
    for i, (_, _, traces) in enumerate(steps):
        for t in traces:
            t.visible = i == start
            fig.add_trace(t)
    owner = [i for i, s in enumerate(steps) for _ in s[2]]
    buttons = [{"label": label, "method": "update", "args": [{"visible": [o == i for o in owner]}, {"title.text": title}]} for i, (label, title, _) in enumerate(steps)]
    fig.update_layout(
        title={"text": steps[start][1], "font": {"size": 16}}, width=820, height=640, margin={"l": 0, "r": 0, "t": 60, "b": 50},
        scene={"xaxis": axes[0], "yaxis": axes[1], "zaxis": axes[2], "camera": {"eye": dict(zip("xyz", camera))}, **scene},
        sliders=[{"active": start, "steps": buttons, "currentvalue": {"prefix": name + ": "}, "x": 0.06, "len": 0.88, "pad": {"t": 10}}], legend={"x": 0, "y": 0.98})
    return fig


def sheet(x, y, height, color, name):
    """A flat, see-through sheet at one height."""
    return go.Surface(x=x, y=y, z=np.full((len(y), len(x)), float(height)), opacity=0.45, showscale=False, colorscale=[[0, color], [1, color]], name=name, hoverinfo="name", showlegend=True)
