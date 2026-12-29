from django.contrib.auth.password_validation import MinimumLengthValidator
from django.core.exceptions import ValidationError


class PersianMinimumLengthValidator(MinimumLengthValidator):
    """Keep Django's minimum-length rule, but show its message in Persian."""

    @staticmethod
    def _persian_digits(value):
        return str(value).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))

    def _message(self):
        minimum = self._persian_digits(self.min_length)
        return f"گذرواژه باید دست‌کم {minimum} نویسه داشته باشد."

    def validate(self, password, user=None):
        if len(password) < self.min_length:
            raise ValidationError(
                self._message(),
                code="password_too_short",
                params={"min_length": self.min_length},
            )

    def get_help_text(self):
        return self._message()
