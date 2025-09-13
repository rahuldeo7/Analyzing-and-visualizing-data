import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import base64
import io

def create_plot(df, columns):
    fig, ax = plt.subplots()
    df[columns[0]].plot(ax=ax)
    ax.set_title(f"Plot of {columns[0]}")
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    plt.close(fig)
    buf.seek(0)
    return "data:image/png;base64," + base64.b64encode(buf.read()).decode('utf-8')
