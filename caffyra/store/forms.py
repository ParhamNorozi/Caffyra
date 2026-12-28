from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import ProductReview


class CatalogFilterForm(forms.Form):
    q = forms.CharField(required=False, max_length=80, label="جست‌وجو")
    roast = forms.ChoiceField(required=False, choices=[("", "همهٔ رست‌ها"), ("Light", "روشن"), ("Medium", "متوسط"), ("Dark", "تیره")], label="درجهٔ رست")
    process = forms.CharField(required=False, max_length=50, label="فرآوری")
    max_price = forms.DecimalField(required=False, min_value=0, max_value=100000000, decimal_places=2, label="حداکثر قیمت")
    sort = forms.ChoiceField(required=False, choices=[("featured", "پیشنهاد ویژه"), ("price", "ارزان‌ترین"), ("price-desc", "گران‌ترین"), ("name", "نام")], label="مرتب‌سازی")


class CoffeeQuizForm(forms.Form):
    flavor = forms.ChoiceField(choices=[("fruit", "میوه‌ای و گُل‌فام"), ("citrus", "مرکباتی و درخشان"), ("chocolate", "شکلاتی و آجیلی"), ("sweet", "نرم و شیرین")], label="طعم")
    roast = forms.ChoiceField(choices=[("Light", "روشن و پرعطر"), ("Medium", "متعادل و همه‌پسند"), ("Dark", "عمیق و پرقدرت")], label="رست")
    brew = forms.ChoiceField(choices=[("Pour-over", "پوراور"), ("Espresso", "اسپرسو"), ("French press", "فرنچ‌پرس"), ("Aeropress", "ایروپرس")], label="روش دم‌آوری")
    caffeine = forms.ChoiceField(choices=[("regular", "کافئین معمولی"), ("decaf", "بدون کافئین")], label="کافئین")
    acidity = forms.ChoiceField(choices=[("bright", "درخشان و زنده"), ("balanced", "متعادل"), ("soft", "ملایم و نرم")], label="اسیدیته")
    sweetness = forms.ChoiceField(choices=[("high", "شیرینی طبیعی"), ("medium", "تعادل دلپذیر")], label="شیرینی")


class CheckoutForm(forms.Form):
    full_name = forms.CharField(max_length=120, label="نام و نام خانوادگی", widget=forms.TextInput(attrs={"autocomplete": "name", "placeholder": "نام شما"}))
    email = forms.EmailField(label="ایمیل", widget=forms.EmailInput(attrs={"autocomplete": "email", "placeholder": "name@example.com"}))
    address = forms.CharField(max_length=220, label="نشانی", widget=forms.TextInput(attrs={"autocomplete": "street-address", "placeholder": "نشانی خیابان"}))
    city = forms.CharField(max_length=90, label="شهر", widget=forms.TextInput(attrs={"autocomplete": "address-level2"}))
    region = forms.CharField(max_length=90, required=False, label="استان", widget=forms.TextInput(attrs={"autocomplete": "address-level1"}))
    postal_code = forms.CharField(max_length=24, label="کد پستی", widget=forms.TextInput(attrs={"autocomplete": "postal-code"}))
    country = forms.CharField(max_length=80, initial="ایران", label="کشور", widget=forms.TextInput(attrs={"autocomplete": "country-name"}))
    delivery = forms.ChoiceField(choices=[("standard", "ارسال عادی · ۳ تا ۵ روز کاری"), ("express", "ارسال سریع · ۱ تا ۲ روز کاری")], label="روش ارسال")
    payment_method = forms.ChoiceField(choices=[("demo", "پرداخت نمایشی · بدون دریافت وجه")], label="روش پرداخت")
    accepted_terms = forms.BooleanField(required=True, label="سفارش نمایشی را می‌پذیرم")


class ContactForm(forms.Form):
    name = forms.CharField(max_length=120, label="نام")
    email = forms.EmailField(label="ایمیل")
    subject = forms.CharField(max_length=160, label="موضوع")
    message = forms.CharField(max_length=4000, label="پیام", widget=forms.Textarea(attrs={"rows": 5}))


class NewsletterForm(forms.Form):
    email = forms.EmailField(max_length=254, label="ایمیل", widget=forms.EmailInput(attrs={"placeholder": "ایمیل شما", "autocomplete": "email"}))


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(max_length=254, required=True, label="ایمیل")
    username = forms.CharField(max_length=150, label="نام کاربری")
    password1 = forms.CharField(label="گذرواژه", strip=False, widget=forms.PasswordInput)
    password2 = forms.CharField(label="تکرار گذرواژه", strip=False, widget=forms.PasswordInput)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("با این ایمیل قبلاً حساب ساخته شده است.")
        return email


class ProductReviewForm(forms.ModelForm):
    rating = forms.TypedChoiceField(choices=[(i, f"{i} از ۵") for i in range(1, 6)], coerce=int, label="امتیاز")
    comment = forms.CharField(max_length=1500, label="نظر شما", widget=forms.Textarea(attrs={"rows": 4, "placeholder": "تجربه‌تان از این قهوه را بنویسید…"}))

    class Meta:
        model = ProductReview
        fields = ("rating", "comment")
