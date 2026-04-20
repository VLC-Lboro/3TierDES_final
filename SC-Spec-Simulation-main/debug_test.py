from simulation.engine import run_simulation
from simulation.models import SimulationConfig, PolicyParams

# Test with parameters that show differences
scenarios = [1, 2]
results = {}

for scenario in scenarios:
    cfg = SimulationConfig(
        simulation_horizon=365,
        replications_per_scenario=1,
        random_seed=40,
        demand_distribution_type="poisson",
        demand_lambda=105,
        transport_delay_t1_to_oem=2,
        transport_delay_t23_to_t1=5,
        t1_daily_capacity=95,
        t23_daily_capacity=100,
        initial_oem_inventory=140,
        initial_t1_inventory=180,
        selected_scenario_id=scenario,
        policy_params=PolicyParams(
            S_oem=160,
            S_t1=220,
            beta_f=1.6,
            alpha_inv=1.3,
            oem_inventory_target=160,
            oem_forecast_horizon=3,
        ),
    )

    result = run_simulation(cfg)
    results[scenario] = {
        'mean_lead_time': result.kpis.mean_lead_time,
        'bullwhip': result.kpis.bullwhip_ratio,
        'mean_backlog': result.kpis.mean_t1_backlog_units
    }

print("Scenario comparison (stress test params):")
for s, r in results.items():
    print(f"Scenario {s}: Lead Time={r['mean_lead_time']:.2f}, Bullwhip={r['bullwhip']:.2f}, Backlog={r['mean_backlog']:.2f}")