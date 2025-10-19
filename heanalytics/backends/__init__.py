"""
后端工厂
"""
from typing import Dict, Any, List
from heanalytics.core.exceptions import BackendNotAvailableError

class HomomorphicEncryptionFactory:
    _backends = {}

    @classmethod
    def register_backend(cls, name: str, backend_class: type):
        cls._backends[name.upper()] = backend_class

    @classmethod
    def create(cls, library: str, scheme: str, parameters: Dict[str, Any]):
        backend_class = cls._backends.get(library.upper())
        if not backend_class:
            raise BackendNotAvailableError(f"不支持的库: {library}")
        return backend_class(scheme, parameters)

    @classmethod
    def list_backends(cls) -> List[str]:
        return list(cls._backends.keys())

# 动态注册 SEAL 后端
try:
    from heanalytics.backends.seal_backend import SEALBackend
    HomomorphicEncryptionFactory.register_backend('SEAL', SEALBackend)
except ImportError:
    pass
