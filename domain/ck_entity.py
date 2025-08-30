import jsonpickle


class CK:
    def __init__(self, id=None, name=None, ck=None, status=0, create_time=None, update_time=None):
        self.id = id
        self.name = name
        self.ck = ck
        self.status = status
        self.create_time = create_time
        self.update_time = update_time

    def to_json(self):
        return jsonpickle.encode(self)
    @staticmethod
    def row2po(row):
        return CK(
            id=row[0],
            name=row[1],
            ck=row[2],
            status=row[3],
            create_time=row[4],
            update_time=row[5]
        )

