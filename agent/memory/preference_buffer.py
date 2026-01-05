class PreferenceBuffer:
    def __init__(self):
        self.pairs = []

    def add(self, traj_a, traj_b, preferred):
        self.pairs.append({
            "A": traj_a,
            "B": traj_b,
            "preferred": preferred
        })


