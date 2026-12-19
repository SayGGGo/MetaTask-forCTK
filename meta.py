from bases import Dict


class NetworkRegistryMeta(type):
    registry = Dict()
    
    def __new__(mcls, name, bases, namespace, *args, **kwargs):
        missing = [method for method in ("forward", "train") if not callable(namespace.get(method))]
        if missing:
            raise TypeError(f"Class {name} need have {' and '.join(missing)}")
        
        new_class = super().__new__(mcls, name, bases, namespace, **kwargs)
        mcls.registry[name] = new_class
        
        return new_class
