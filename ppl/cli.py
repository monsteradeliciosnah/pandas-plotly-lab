import pathlib

import pandas as pd
import plotly.express as px
import typer

app = typer.Typer(help="Pandas + Plotly report generator")


@app.command()
def report(csv: str, out: str = "reports/report.html"):
    df = pd.read_csv(csv)
    fig = px.scatter(df, x=df.columns[0], y=df.columns[1])
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    fig.write_html(out, include_plotlyjs="cdn", full_html=True)
    typer.echo(f"Wrote {out}")


if __name__ == "__main__":
    app()
