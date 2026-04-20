from simulation.engine import run_replications
from simulation.models import SimulationConfig, PolicyParams

# Parameters that show differences
cfg = SimulationConfig(
    simulation_horizon=365,
    replications_per_scenario=5,
    random_seed=40,
    demand_distribution_type="poisson",
    demand_lambda=105,
    transport_delay_t1_to_oem=2,
    transport_delay_t23_to_t1=5,
    t1_daily_capacity=95,
    t23_daily_capacity=100,
    initial_oem_inventory=140,
    initial_t1_inventory=180,
    selected_scenario_id=1,
    policy_params=PolicyParams(
        S_oem=160,
        S_t1=220,
        beta_f=1.6,
        alpha_inv=1.3,
        oem_inventory_target=160,
        oem_forecast_horizon=3,
    ),
)

result = run_replications(cfg)
print("Scenario 1 results:")
print(f"Mean Lead Time: {result['summary']['mean_lead_time']:.2f}")
print(f"Bullwhip: {result['summary']['bullwhip_ratio']:.2f}")
print(f"Mean T1 Backlog: {result['summary']['mean_t1_backlog_units']:.2f}")

from dataclasses import replace

# For scenario 2
cfg2 = replace(cfg, selected_scenario_id=2)
result2 = run_replications(cfg2)
print("\nScenario 2 results:")
print(f"Mean Lead Time: {result2['summary']['mean_lead_time']:.2f}")
print(f"Bullwhip: {result2['summary']['bullwhip_ratio']:.2f}")
print(f"Mean T1 Backlog: {result2['summary']['mean_t1_backlog_units']:.2f}")

# For scenario 3
cfg3 = replace(cfg, selected_scenario_id=3)
result3 = run_replications(cfg3)
print("\nScenario 3 results:")
print(f"Mean Lead Time: {result3['summary']['mean_lead_time']:.2f}")
print(f"Bullwhip: {result3['summary']['bullwhip_ratio']:.2f}")
print(f"Mean T1 Backlog: {result3['summary']['mean_t1_backlog_units']:.2f}")