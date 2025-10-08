from django.core.exceptions import PermissionDenied


class UserIsOwnerMixin(object):
    def dispath(self, request, *args, **kwargs):
        instabnce = self.get_object()
        if instabnce.user != request.user:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)