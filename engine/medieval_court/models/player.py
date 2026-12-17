_role = {'king' : 1, 'advisor' : 2, 'courtier' : 3, 'peasant' : 4}
inverse_role = {v:k for k, v in _role.items()}


class Player:
    def __init__(self, id, name, role, ambition, loyalty):
        self.id = id
        self.name = name
        self.role = role
        self.ambition = ambition
        self.loyalty = loyalty
        self.popularity = 25

    def update_popularity(self, gain):
        self.popularity += gain
        if self.popularity < 0:
            self.popularity = 0
        elif self.popularity > 100:
            self.popularity = 100

    def next_grade(self):
        if _role[self.role] > 1:
            return inverse_role[(_role[self.role] - 1)]
        else:
            return "you are the best btw"

    def previous_grade(self):
        if _role[self.role] < 4:
            return inverse_role[(_role[self.role] + 1)]
        else:
            return "you are the worst btw"

    def __str__(self):
        return f"Player(id={self.id}, name={self.name}, role={self.role}, ambition={self.ambition}, loyalty={self.loyalty})"

    def __repr__(self):
        return self.__str__()