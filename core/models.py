"""
Models for the transfer company website.
All content is fully editable through Django admin.
"""

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _


class SiteSettings(models.Model):
    """Global site settings - single instance in admin."""
    logo = models.ImageField(upload_to='site/', blank=True, verbose_name=_('Логотип'))
    phone = models.CharField(max_length=50, blank=True, verbose_name=_("Телефон"))
    phone_2 = models.CharField(max_length=50, blank=True, verbose_name=_("Дополнительный телефон"))
    email = models.EmailField(blank=True, verbose_name=_("Email"))
    whatsapp = models.CharField(max_length=50, blank=True, verbose_name=_("WhatsApp"))
    telegram = models.CharField(max_length=100, blank=True, verbose_name=_("Telegram"))
    address = models.CharField(max_length=300, blank=True, verbose_name=_("Адрес"))
    working_hours = models.CharField(max_length=100, blank=True, verbose_name=_("Часы работы"))
    facebook = models.URLField(blank=True, verbose_name=_("Facebook"))
    instagram = models.URLField(blank=True, verbose_name=_("Instagram"))
    seo_text_ru = models.TextField(blank=True, verbose_name=_('SEO текст (RU)'))
    seo_text_en = models.TextField(blank=True, verbose_name=_('SEO текст (EN)'))

    class Meta:
        verbose_name = _("Настройки сайта")
        verbose_name_plural = _("Настройки сайта")

    def __str__(self):
        return str(_("Настройки сайта"))

    @classmethod
    def get_settings(cls):
        settings, created = cls.objects.get_or_create(pk=1)
        return settings

class HeroSection(models.Model):
    badge = models.CharField(max_length=100, blank=True, verbose_name=_('Бейдж'), default='Premium Service')
    title_ru = models.CharField(max_length=300, verbose_name=_('Заголовок (RU)'))
    title_en = models.CharField(max_length=300, verbose_name=_('Заголовок (EN)'))
    subtitle_ru = models.TextField(max_length=500, blank=True, verbose_name=_('Подзаголовок (RU)'))
    subtitle_en = models.TextField(max_length=500, blank=True, verbose_name=_('Подзаголовок (EN)'))
    button_text_ru = models.CharField(max_length=100, verbose_name=_('Текст кнопки (RU)'), default='Забронировать сейчас')
    button_text_en = models.CharField(max_length=100, verbose_name=_('Текст кнопки (EN)'), default='Book Now')
    secondary_button_text_ru = models.CharField(max_length=100, blank=True, verbose_name=_('Вторая кнопка (RU)'))
    secondary_button_text_en = models.CharField(max_length=100, blank=True, verbose_name=_('Вторая кнопка (EN)'))
    image = models.ImageField(upload_to='hero/', blank=True, verbose_name=_('Фото (Mercedes Vito)'))
    is_active = models.BooleanField(default=True, verbose_name=_('Активен'))

    class Meta:
        verbose_name = _('Hero секция')
        verbose_name_plural = _('Hero секция')

    def __str__(self):
        return self.title_ru


class HeroSlider(models.Model):
    title_ru = models.CharField(max_length=300, verbose_name=_('Заголовок H1 (RU)'))
    title_en = models.CharField(max_length=300, verbose_name=_('Заголовок H1 (EN)'))
    subtitle_ru = models.TextField(max_length=500, blank=True, verbose_name=_('Подзаголовок (RU)'))
    subtitle_en = models.TextField(max_length=500, blank=True, verbose_name=_('Подзаголовок (EN)'))
    image = models.ImageField(upload_to='hero_slider/', blank=True, verbose_name=_('Фоновое изображение'))
    button_text_ru = models.CharField(max_length=150, blank=True, verbose_name=_('Текст кнопки (RU)'))
    button_text_en = models.CharField(max_length=150, blank=True, verbose_name=_('Текст кнопки (EN)'))
    button_link = models.CharField(max_length=300, blank=True, verbose_name=_('Ссылка кнопки'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('Порядок'))
    is_active = models.BooleanField(default=True, verbose_name=_('Показывать'))

    class Meta:
        verbose_name = _('Слайд Hero')
        verbose_name_plural = _('Слайды Hero')
        ordering = ['order']

    def __str__(self):
        return self.title_ru

class Service(models.Model):
    title_ru = models.CharField(max_length=200, verbose_name=_('Название (RU)'))
    title_en = models.CharField(max_length=200, verbose_name=_('Название (EN)'))
    description_ru = models.TextField(max_length=500, blank=True, verbose_name=_('Описание (RU)'))
    description_en = models.TextField(max_length=500, blank=True, verbose_name=_('Описание (EN)'))
    icon = models.CharField(max_length=100, default='fas fa-car', verbose_name=_('Иконка (FontAwesome)'))
    image = models.ImageField(upload_to='services/', blank=True, verbose_name=_('Изображение'))
    link = models.CharField(max_length=200, blank=True, verbose_name=_('Ссылка'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('Порядок'))
    is_active = models.BooleanField(default=True, verbose_name=_('Показывать'))

    class Meta:
        verbose_name = _('Услуга')
        verbose_name_plural = _('Услуги')
        ordering = ['order']

    def __str__(self):
        return self.title_ru

class Feature(models.Model):
    title_ru = models.CharField(max_length=200, verbose_name=_('Название (RU)'))
    title_en = models.CharField(max_length=200, verbose_name=_('Название (EN)'))
    description_ru = models.TextField(max_length=500, blank=True, verbose_name=_('Описание (RU)'))
    description_en = models.TextField(max_length=500, blank=True, verbose_name=_('Описание (EN)'))
    icon = models.CharField(max_length=100, default='fas fa-check', verbose_name=_('Иконка (FontAwesome)'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('Порядок'))
    is_active = models.BooleanField(default=True, verbose_name=_('Показывать'))

    class Meta:
        verbose_name = _('Преимущество')
        verbose_name_plural = _('Преимущества')
        ordering = ['order']

    def __str__(self):
        return self.title_ru

class Statistic(models.Model):
    value = models.CharField(max_length=50, verbose_name=_('Значение'))
    label_ru = models.CharField(max_length=100, verbose_name=_('Подпись (RU)'))
    label_en = models.CharField(max_length=100, verbose_name=_('Подпись (EN)'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('Порядок'))

    class Meta:
        verbose_name = _('Статистика')
        verbose_name_plural = _('Статистика')
        ordering = ['order']

    def __str__(self):
        return self.value

class FAQ(models.Model):
    question_ru = models.CharField(max_length=300, verbose_name=_('Вопрос (RU)'))
    question_en = models.CharField(max_length=300, verbose_name=_('Вопрос (EN)'))
    answer_ru = models.TextField(max_length=2000, verbose_name=_('Ответ (RU)'))
    answer_en = models.TextField(max_length=2000, verbose_name=_('Ответ (EN)'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('Порядок'))
    is_active = models.BooleanField(default=True, verbose_name=_('Показывать'))

    class Meta:
        verbose_name = _('Вопрос')
        verbose_name_plural = _('FAQ')
        ordering = ['order']

    def __str__(self):
        return self.question_ru

class Testimonial(models.Model):
    name = models.CharField(max_length=100, verbose_name=_('Имя клиента'))
    text_ru = models.TextField(max_length=1000, verbose_name=_('Отзыв (RU)'))
    text_en = models.TextField(max_length=1000, verbose_name=_('Отзыв (EN)'))
    rating = models.PositiveSmallIntegerField(
        default=5,
        verbose_name=_('Рейтинг (1-5)'),
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    avatar = models.ImageField(upload_to='testimonials/', blank=True, verbose_name=_('Фото'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('Порядок'))
    is_active = models.BooleanField(default=True, verbose_name=_('Показывать'))

    class Meta:
        verbose_name = _('Отзыв')
        verbose_name_plural = _('Отзывы')
        ordering = ['order']

    def __str__(self):
        return self.name

class Route(models.Model):
    title_ru = models.CharField(max_length=200, verbose_name=_('Название (RU)'))
    title_en = models.CharField(max_length=200, verbose_name=_('Название (EN)'))
    description_ru = models.TextField(max_length=500, blank=True, verbose_name=_('Описание (RU)'))
    description_en = models.TextField(max_length=500, blank=True, verbose_name=_('Описание (EN)'))
    price = models.CharField(max_length=50, verbose_name=_('Цена'))
    image = models.ImageField(upload_to='routes/', blank=True, verbose_name=_('Изображение'))
    link = models.CharField(max_length=200, blank=True, verbose_name=_('Ссылка'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('Порядок'))
    is_active = models.BooleanField(default=True, verbose_name=_('Показывать'))

    class Meta:
        verbose_name = _('Маршрут')
        verbose_name_plural = _('Маршруты')
        ordering = ['order']

    def __str__(self):
        return self.title_ru


class LandscapeImage(models.Model):
    title_ru = models.CharField(max_length=200, verbose_name=_('Название (RU)'))
    title_en = models.CharField(max_length=200, verbose_name=_('Название (EN)'))
    caption_ru = models.CharField(max_length=200, blank=True, verbose_name=_('Подпись (RU)'))
    caption_en = models.CharField(max_length=200, blank=True, verbose_name=_('Подпись (EN)'))
    image = models.ImageField(upload_to='landscapes/', blank=True, verbose_name=_('Фото пейзажа'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('Порядок'))
    is_active = models.BooleanField(default=True, verbose_name=_('Показывать'))

    class Meta:
        verbose_name = _('Картинка пейзажа')
        verbose_name_plural = _('Картинки пейзажей')
        ordering = ['order']

    def __str__(self):
        return self.title_ru


class BookingRequest(models.Model):
    name = models.CharField(max_length=100, verbose_name=_('Имя'))
    phone = models.CharField(max_length=50, verbose_name=_('Телефон'))
    email = models.EmailField(blank=True, verbose_name=_('Email'))
    route = models.CharField(max_length=200, blank=True, verbose_name=_('Маршрут'))
    date = models.DateField(blank=True, null=True, verbose_name=_('Дата'))
    time = models.TimeField(blank=True, null=True, verbose_name=_('Время'))
    message = models.TextField(blank=True, verbose_name=_('Сообщение'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Создано'))

    class Meta:
        verbose_name = _('Заявка на трансфер')
        verbose_name_plural = _('Заявки на трансфер')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Car(models.Model):
    title_ru = models.CharField(max_length=200, verbose_name=_('Модель (RU)'), default='Mercedes Vito')
    title_en = models.CharField(max_length=200, verbose_name=_('Модель (EN)'), default='Mercedes Vito')
    photo = models.ImageField(upload_to='cars/', blank=True, verbose_name=_('Фото автомобиля'))
    embed_url = models.URLField(
        blank=True,
        verbose_name=_('Ссылка на Sketchfab'),
        help_text=_('URL для iframe embed, например https://sketchfab.com/models/.../embed')
    )
    baggage = models.CharField(max_length=100, blank=True, verbose_name=_('Багаж'))
    passengers = models.CharField(max_length=100, blank=True, verbose_name=_('Пассажиры'))
    air_conditioning = models.BooleanField(default=True, verbose_name=_('Кондиционер'))
    description_ru = models.TextField(blank=True, verbose_name=_('Описание (RU)'))
    description_en = models.TextField(blank=True, verbose_name=_('Описание (EN)'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('Порядок'))
    is_active = models.BooleanField(default=True, verbose_name=_('Показывать'))

    class Meta:
        verbose_name = _('Автомобиль')
        verbose_name_plural = _('Автомобили')
        ordering = ['order']
        db_table = 'core_cardetail'

    def __str__(self):
        return self.title_ru
    
