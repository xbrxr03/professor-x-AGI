def load_handler(module_name):
    module = __import__(f"pkg.ops.{module_name}", fromlist=["apply"])
    return module.apply
