from __future__ import annotations

from pathlib import Path

import pandas as pd


def calculate_monthly_costs(
	energy_operators_path: str | Path,
	monthly_usage_path: str | Path,
	output_path: str | Path,
) -> None:
	energy_operators_path = Path(energy_operators_path)
	monthly_usage_path = Path(monthly_usage_path)
	output_path = Path(output_path)

	operators = pd.read_csv(energy_operators_path, sep=";", encoding="utf-8-sig")
	usage = pd.read_csv(monthly_usage_path, sep=";", encoding="utf-8-sig")

	if usage.empty:
		raise ValueError("monthly usage CSV is empty")

	operators = operators.rename(columns={operators.columns[0]: "Operador"})
	results = usage.merge(operators, how="cross")
	results["datemonth"] = results["month"]
	results["own_consumption"] = results["consumed_total"] - (
		results["Consumo P1"] + results["Consumo P2"] + results["Consumo P3"]
	)
	results["own_saving"] = results["own_consumption"] * results["P1 Punta"]
	results["fixed_cost"] = results["Potencia"] * results["Dias"] * (
		results["Termino fijo 1"] + results["Termino fijo 2"]
	)
	results["variable_cost"] = (
		results["Consumo P1"] * results["P1 Punta"]
		+ results["Consumo P2"] * results["P2 Llano"]
		+ results["Consumo P3"] * results["P3 Valle"]
	)
	results["excedentes_compensation"] = results["excedentes"] * results["Precio Excedente"]
	results["total_cost"] = (
		results["fixed_cost"]
		+ results["variable_cost"]
		- results["excedentes_compensation"]
	)

	output = results[
		[
			"datemonth",
			"Operador",
			"own_consumption",
			"own_saving",
			"fixed_cost",
			"variable_cost",
			"excedentes_compensation",
			"total_cost",
		]
	].copy()

	for column in [
		"own_consumption",
		"own_saving",
		"fixed_cost",
		"variable_cost",
		"excedentes_compensation",
		"total_cost",
	]:
		output[column] = output[column].map(lambda value: f"{value:.2f}")

	output.to_csv(output_path, sep=";", index=False)


if __name__ == "__main__":
	base_path = Path(__file__).resolve().parent
	input_path = base_path / "input"
	output_path = base_path / "output"
	calculate_monthly_costs(
		input_path / "energy_operator.csv",
		input_path / "monthly_usage.csv",
		output_path / "calculated_costs.csv",
	)
    