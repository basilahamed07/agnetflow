class DummyCelery:
    def task(self, *args, **kwargs):
        def decorator(func):
            return func

        return decorator


celery_app = DummyCelery()
