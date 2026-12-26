import pandas as pd
df = pd.read_csv('/app/files/Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv', skiprows=7)
print(df.columns)

df['time_reach_single'] = df[df['T_unexposed_max_C'] >= 181]['time_min']
time_single_point_sim = df['time_reach_single'].dropna().iloc[0]

df['time_reach_avg'] = df[df['T_unexposed_avg_C'] >= 139]['time_min']
time_avg_sim = df['time_reach_avg'].dropna().iloc[0]

print(f"Simulation Single-Point Criterion reached: {time_single_point_sim} min")
print(f"Simulation Average Criterion reached: {time_avg_sim} min")
print(f"Sim separation: {time_avg_sim - time_single_point_sim} min")

row_at_governance = df[df['time_min'] == time_single_point_sim]
mean_at_sim_governance = row_at_governance['T_unexposed_avg_C'].values[0]
max_at_sim_governance = row_at_governance['T_unexposed_max_C'].values[0]
print(f"Sim governing point (max) above mean at governance: {max_at_sim_governance - mean_at_sim_governance} C")
