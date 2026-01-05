from pipeline.run_episode import run_episode

def run_alfred_tasks(tasks, planner, executor, reward_model, memory):
    for task in tasks:
        env = task["env"]
        run_episode(env, planner, executor, reward_model, memory)


