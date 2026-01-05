def run_episode(env, planner, executor, reward_model, memory, max_steps=50):
    obs = env.reset()
    trajectory = executor.init_trajectory(obs)

    for step in range(max_steps):
        plan = planner.plan(obs, memory)
        result = executor.execute(plan)

        trajectory["observations"].append(obs)
        trajectory["actions"].append(plan["actions"])
        trajectory["infos"].append(result.get("info", {}))

        obs = result["observation"]
        if result.get("done", False):
            trajectory["success"] = True
            break

    reward = reward_model.evaluate(trajectory)
    memory.store(trajectory, reward)

    return trajectory, reward


