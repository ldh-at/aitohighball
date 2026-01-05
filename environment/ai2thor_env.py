class AI2ThorEnv:
    def reset(self):
        return {"dummy_obs": True}

    def step(self, action):
        obs = {"dummy_obs": True}
        done = False
        info = {}
        return obs, done, info


