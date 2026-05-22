import plotly.graph_objects as go
import plotly.io as pio

pio.renderers.default = "png"

try:
    pio.kaleido.scope.default_scale = 2
except AttributeError:
    pass

PRIMARY = "#404040"
PRIMARY_DARK = "#4A4A4A"
PRIMARY_LIGHT = "#8A8A8A"
PRIMARY_VERY_LIGHT = "#D9D9D9"
ACCENT = "#8C8C8C"
ACCENT_DARK = "#666666"
ACCENT_LIGHT = "#CFCFCF"
NEUTRAL = "#7A7A7A"
AXIS_COLOR = "#666666"
GRID_COLOR = "#E3E3E3"

FONT_FAMILY = "Times New Roman"
FONT_SIZE = 23


def apply_layout(fig, *, width=900, height=500, x_title="", y_title="",
                 y_max=None, tickangle=0, show_legend=False):
    layout = dict(
        showlegend=show_legend,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family=FONT_FAMILY, size=FONT_SIZE, color="#000000"),
        xaxis=dict(title=x_title, showgrid=False, tickfont=dict(size=FONT_SIZE),
                   linecolor=AXIS_COLOR, linewidth=1, tickangle=tickangle),
        yaxis=dict(title=dict(text=y_title, font=dict(size=FONT_SIZE + 1)),
                   tickfont=dict(size=FONT_SIZE), showgrid=True,
                   gridcolor=GRID_COLOR, zeroline=False,
                   linecolor=AXIS_COLOR, linewidth=1),
        margin=dict(l=60, r=60, t=40, b=80),
        width=width, height=height,
    )
    if y_max is not None:
        layout["yaxis"]["range"] = [0, y_max]
    fig.update_layout(**layout)
    return fig


def save_fig(fig, path, *, scale=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.write_image(str(path), scale=scale)


def save_table(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding='utf-8')


def vbar_with_counts(labels, values, *, percentages=None,
                     y_title='Количество респондентов, чел.',
                     width=900, height=500, tickangle=0):
    values = list(values)
    if percentages is None:
        total = sum(values)
        percentages = [v / total * 100 for v in values]
    text = [f'{v} чел.<br>{p:.1f}%' for v, p in zip(values, percentages)]
    fig = go.Figure(data=[go.Bar(
        x=list(labels), y=values, text=text,
        textposition='outside',
        textfont=dict(size=FONT_SIZE, color='#000000', family=FONT_FAMILY),
        marker=dict(color=PRIMARY, line=dict(color='white', width=2)),
        hovertemplate='<b>%{x}</b><br>Количество: %{y} чел.<extra></extra>',
    )])
    return apply_layout(fig, width=width, height=height, y_title=y_title,
                        y_max=max(values) * 1.25, tickangle=tickangle)


def hbar_with_counts(labels, values, *, x_title='Количество респондентов, чел.',
                     width=1100, height=600):
    values = list(values)
    fig = go.Figure(data=[go.Bar(
        y=list(labels), x=values, orientation='h',
        text=[f'{v} чел.' for v in values],
        textposition='outside', cliponaxis=False,
        textfont=dict(size=FONT_SIZE, color='#000000', family=FONT_FAMILY),
        marker=dict(color=PRIMARY, line=dict(color='white', width=2)),
        hovertemplate='<b>%{y}</b><br>Количество: %{x} чел.<extra></extra>',
    )])
    fig.update_layout(
        showlegend=False, paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family=FONT_FAMILY, size=FONT_SIZE, color='#000000'),
        xaxis=dict(title=x_title, showgrid=True, gridcolor=GRID_COLOR,
                   linecolor=AXIS_COLOR, linewidth=1,
                   tickfont=dict(size=FONT_SIZE),
                   range=[0, max(values) * 1.2]),
        yaxis=dict(title='', tickfont=dict(size=FONT_SIZE),
                   showgrid=False, linecolor=AXIS_COLOR, linewidth=1,
                   automargin=True),
        margin=dict(l=200, r=80, t=40, b=60),
        width=width, height=height,
    )
    return fig


def pie_two_segments(values, labels, *, colors=None):
    if colors is None:
        colors = [PRIMARY, ACCENT]
    fig = go.Figure(data=[go.Pie(
        labels=list(labels), values=list(values),
        marker=dict(colors=colors, line=dict(color='white', width=4)),
        textposition='outside', textinfo='label+percent',
        textfont=dict(size=FONT_SIZE, color='#000000', family=FONT_FAMILY),
        hovertemplate='<b>%{label}</b><br>Количество: %{value} чел.<br>Доля: %{percent}<extra></extra>',
    )])
    fig.update_layout(
        showlegend=False, paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family=FONT_FAMILY, size=FONT_SIZE, color='#000000'),
        margin=dict(l=40, r=40, t=40, b=40),
    )
    return fig


def box_panel(df, columns, *, y_range=(1, 5.1), y_title='Значение индекса (1--5)'):
    fig = go.Figure()
    for c in columns:
        fig.add_trace(go.Box(
            y=df[c], name=c,
            marker_color=PRIMARY, line_color=PRIMARY_DARK, boxmean=True,
        ))
    fig.update_layout(
        showlegend=False, paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family=FONT_FAMILY, size=FONT_SIZE, color='#000000'),
        xaxis=dict(tickfont=dict(size=FONT_SIZE),
                   linecolor=AXIS_COLOR, linewidth=1),
        yaxis=dict(title=dict(text=y_title, font=dict(size=FONT_SIZE + 1)),
                   tickfont=dict(size=FONT_SIZE), showgrid=True,
                   gridcolor=GRID_COLOR, zeroline=False,
                   linecolor=AXIS_COLOR, linewidth=1, range=list(y_range)),
        margin=dict(l=70, r=60, t=40, b=80),
        width=1100, height=720,
    )
    return fig


def coefficient_lollipop(codes, values, *, significance=None,
                         x_title='', value_format='.3f'):
    codes = list(codes)
    values = list(values)
    if significance is None:
        colors = [PRIMARY] * len(codes)
        texts = [f'{v:{value_format}}' for v in values]
    else:
        significance = list(significance)
        colors = [PRIMARY if s != 'н.з.' else ACCENT_LIGHT for s in significance]
        texts = [f'{v:{value_format}}{s}' if s != 'н.з.' else f'{v:{value_format}}'
                 for v, s in zip(values, significance)]
    fig = go.Figure(data=[go.Bar(
        y=codes, x=values, orientation='h',
        text=texts, textposition='outside', cliponaxis=False,
        textfont=dict(size=FONT_SIZE, color='#000000', family=FONT_FAMILY),
        marker=dict(color=colors, line=dict(color='white', width=2)),
        hovertemplate='<b>%{y}</b><br>%{x:' + value_format + '}<extra></extra>',
    )])
    fig.update_layout(
        showlegend=False, paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family=FONT_FAMILY, size=FONT_SIZE, color='#000000'),
        xaxis=dict(title=dict(text=x_title, font=dict(size=FONT_SIZE + 1)),
                   tickfont=dict(size=FONT_SIZE), showgrid=True,
                   gridcolor=GRID_COLOR, zeroline=False,
                   linecolor=AXIS_COLOR, linewidth=1),
        yaxis=dict(title='', tickfont=dict(size=FONT_SIZE),
                   showgrid=False, linecolor=AXIS_COLOR, linewidth=1),
        margin=dict(l=90, r=100, t=40, b=70),
        width=1100, height=720,
    )
    return fig
