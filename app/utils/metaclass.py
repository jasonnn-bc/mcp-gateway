from threading import Lock
from uuid import uuid4

class ThreadSafeSingletonMixins(object):
    __lock = Lock()
    __instance = None

    @classmethod
    def instance(cls, *args, **kwargs):
        if not cls.__instance:
            with cls.__lock:
                if not cls.__instance:
                    cls.__instance = cls.__call__(*args, **kwargs)
        return cls.__instance


class SingletonMeta(type):
    _instances = {}
    _lock = Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    inst = super().__call__(*args, **kwargs)
                    inst.uuid = str(uuid4())
                    cls._instances[cls] = inst
        return cls._instances[cls]