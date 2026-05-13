from typing import Any, override

from rest_framework import serializers


class NullCharFieldsMixin(serializers.Serializer):
    def get_char_fields(self) -> list[str]:
        return [key for key, value in self.fields.fields.items() if isinstance(value, serializers.CharField)]

    @override
    def to_internal_value(self, data: dict[str, Any]) -> Any:
        for field in self.get_char_fields():
            if field in data and data[field] is None:
                data[field] = ''
        return super().to_internal_value(data)

    @override
    def to_representation(self, instance: Any) -> dict[str, Any]:
        data: dict[str, Any] = super().to_representation(instance)
        for field in self.get_char_fields():
            if field in data and not data[field]:
                data[field] = None
        return data
