import datetime
from django.db.models.fields.files import ImageFieldFile
class BaseModel(object):
    def to_dict(self):
        # return dict([(attr, getattr(self, attr)) for attr in [f.name for f in self._meta.fields] ])
        l = []
        for f in self._meta.fields:
            value = getattr(self, f.name)
            if isinstance(value, (datetime.datetime)):
                value = value.strftime("%Y-%m-%d %H:%M:%S")
            if isinstance(value, (ImageFieldFile)):
                value = value.name
            l.append((f.name, value))
        return dict(l)