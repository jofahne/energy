from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px


def build_operator_comparison_chart(
	input_path: str | Path,
	output_path: str | Path,
) -> None:
	input_path = Path(input_path)
	output_path = Path(output_path)

	data = pd.read_csv(input_path, sep=";", encoding="utf-8-sig")
	if data.empty:
		raise ValueError("calculated costs CSV is empty")

	data["datemonth"] = pd.to_datetime(data["datemonth"], format="%Y-%m")
	data["total_cost"] = pd.to_numeric(data["total_cost"], errors="raise")
	data = data.sort_values(["datemonth", "Operador"])

	figure = px.line(
		data,
		x="datemonth",
		y="total_cost",
		color="Operador",
		markers=True,
		title="Monthly Energy Cost by Operator",
		labels={
			"datemonth": "Month",
			"total_cost": "Total cost (EUR)",
			"Operador": "Operator",
		},
	)

	figure.update_layout(
		template="plotly_white",
		hovermode="x unified",
		xaxis_title="Month",
		yaxis_title="Total cost (EUR)",
		legend_title_text="Operator",
	)
	figure.update_traces(mode="lines+markers")
	figure.write_html(output_path, include_plotlyjs="cdn")


if __name__ == "__main__":
	base_path = Path(__file__).resolve().parent
	output_dir = base_path / "output"
	build_operator_comparison_chart(
		output_dir / "calculated_costs.csv",
		output_dir / "operator_comparison.html",
	)
