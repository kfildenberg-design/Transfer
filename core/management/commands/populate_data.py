"""
Django management command to populate the database with sample content.
Run with: python manage.py populate_data
"""

from django.core.management.base import BaseCommand
from core.models import (
    SiteSettings, HeroSection, Service, Feature, 
    Statistic, FAQ, Testimonial, Car
)


class Command(BaseCommand):
    help = 'Populate database with sample content for the transfer website'

    def handle(self, *args, **options):
        self.stdout.write('Populating database with sample content...')
        
        # Site Settings
        settings, created = SiteSettings.objects.get_or_create(pk=1)
        if created:
            settings.phone = '+43 660 123 4567'
            settings.email = 'info@transfervienna.at'
            settings.whatsapp = '436601234567'
            settings.telegram = '@transfervienna'
            settings.address = 'Vienna, Austria'
            settings.working_hours = '24/7'
            settings.save()
            self.stdout.write(self.style.SUCCESS('CСreated SiteSettings'))
        else:
            self.stdout.write('SiteSettings already exists, skipping...')
        
        # Hero Section
        hero, created = HeroSection.objects.get_or_create(pk=1)
        if created:
            hero.badge = '⭐ Premium Service'
            hero.title_ru = 'Премиум <span class="text-accent">трансферы</span> в Вене'
            hero.title_en = 'Premium <span class="text-accent">Transfers</span> in Vienna'
            hero.subtitle_ru = 'Комфортные поездки на Mercedes Vito. Профессиональные водители. Работаем круглосуточно.'
            hero.subtitle_en = 'Comfortable rides in Mercedes Vito. Professional drivers. Available 24/7.'
            hero.button_text_ru = 'Забронировать сейчас'
            hero.button_text_en = 'Book Now'
            hero.secondary_button_text_ru = 'Подробнее'
            hero.secondary_button_text_en = 'Learn More'
            hero.is_active = True
            hero.save()
            self.stdout.write(self.style.SUCCESS('Created HeroSection'))
        else:
            self.stdout.write('HeroSection already exists, skipping...')
        
        # Default Car
        car, created = Car.objects.get_or_create(
            title_ru='Mercedes Vito',
            defaults={
                'title_en': 'Mercedes Vito',
                'description_ru': 'Mercedes Vito для вашего максимального комфорта',
                'description_en': 'Mercedes Vito for your maximum comfort',
                'baggage': '2 suitcases',
                'passengers': '8',
                'air_conditioning': True,
                'embed_url': 'https://sketchfab.com/models/d206a33be51e40f4ac1321d0692de745/embed?ui_theme=dark',
                'order': 1,
                'is_active': True,
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('Created default Car'))
        elif car.embed_url != 'https://sketchfab.com/models/d206a33be51e40f4ac1321d0692de745/embed?ui_theme=dark':
            car.embed_url = 'https://sketchfab.com/models/d206a33be51e40f4ac1321d0692de745/embed?ui_theme=dark'
            car.save()
            self.stdout.write(self.style.SUCCESS('Updated Car embed_url'))
        
        # Services
        services_data = [
            {
                'title_ru': 'Трансфер из аэропорта',
                'title_en': 'Airport Transfer',
                'description_ru': 'Встретим вас в аэропорту Вены и доставим в любую точку города комфортно и без задержек',
                'description_en': 'Meet you at Vienna airport and take you anywhere in the city comfortably and without delays',
                'icon': 'fas fa-plane',
                'order': 1,
            },
            {
                'title_ru': 'Городской трансфер',
                'title_en': 'City Transfer',
                'description_ru': 'Быстрые и комфортные поездки по Вене для шопинга, прогулок и деловых встреч',
                'description_en': 'Fast and comfortable rides around Vienna for shopping, sightseeing and business meetings',
                'icon': 'fas fa-city',
                'order': 2,
            },
            {
                'title_ru': 'Почасовая аренда',
                'title_en': 'Hourly Rental',
                'description_ru': 'Арендуйте автомобиль с водителем на нужное количество часов для ваших планов',
                'description_en': 'Rent a car with driver for the number of hours you need for your plans',
                'icon': 'fas fa-clock',
                'order': 3,
            },
            {
                'title_ru': 'Бизнес-трансфер',
                'title_en': 'Business Transfer',
                'description_ru': 'Премиум сервис для деловых поездок. Конфиденциальность и комфорт гарантированы',
                'description_en': 'Premium service for business trips. Privacy and comfort guaranteed',
                'icon': 'fas fa-briefcase',
                'order': 4,
            },
        ]
        
        for data in services_data:
            service, created = Service.objects.get_or_create(
                title_ru=data['title_ru'],
                defaults=data
            )
            if created:
                self.stdout.write(f"Created Service: {data['title_ru']}")
        
        # Features (Why Us)
        features_data = [
            {
                'title_ru': 'Профессиональные водители',
                'title_en': 'Professional Drivers',
                'description_ru': 'Опытные, вежливые водители с отличным знанием города',
                'description_en': 'Experienced, polite drivers with excellent city knowledge',
                'icon': 'fas fa-user-tie',
                'order': 1,
            },
            {
                'title_ru': 'Современный автопарк',
                'title_en': 'Modern Fleet',
                'description_ru': 'Mercedes Vito для вашего максимального комфорта',
                'description_en': 'Mercedes Vito for your maximum comfort',
                'icon': 'fas fa-car',
                'order': 2,
            },
            {
                'title_ru': 'Работаем 24/7',
                'title_en': 'Available 24/7',
                'description_ru': 'Круглосуточная поддержка и бронирование',
                'description_en': 'Round-the-clock support and booking',
                'icon': 'fas fa-headset',
                'order': 3,
            },
            {
                'title_ru': 'Фиксированные цены',
                'title_en': 'Fixed Prices',
                'description_ru': 'Без скрытых платежей и доплат',
                'description_en': 'No hidden fees or extra charges',
                'icon': 'fas fa-tag',
                'order': 4,
            },
            {
                'title_ru': 'Бесплатная отмена',
                'title_en': 'Free Cancellation',
                'description_ru': 'Отмена бронирования за 24 часа бесплатно',
                'description_en': 'Cancel booking 24 hours in advance for free',
                'icon': 'fas fa-times-circle',
                'order': 5,
            },
            {
                'title_ru': 'Быстрый отклик',
                'title_en': 'Quick Response',
                'description_ru': 'Ответим на вашу заявку в течение 15 минут',
                'description_en': 'We will respond to your request within 15 minutes',
                'icon': 'fas fa-bolt',
                'order': 6,
            },
        ]
        
        for data in features_data:
            feature, created = Feature.objects.get_or_create(
                title_ru=data['title_ru'],
                defaults=data
            )
            if created:
                self.stdout.write(f"Created Feature: {data['title_ru']}")
        
        # Statistics
        statistics_data = [
            {'value': '500+', 'label_ru': 'довольных клиентов', 'label_en': 'satisfied clients', 'order': 1},
            {'value': '24/7', 'label_ru': 'поддержка', 'label_en': 'support', 'order': 2},
            {'value': '5★', 'label_ru': 'рейтинг', 'label_en': 'rating', 'order': 3},
        ]
        
        for data in statistics_data:
            stat, created = Statistic.objects.get_or_create(
                value=data['value'],
                defaults=data
            )
            if created:
                self.stdout.write(f"Created Statistic: {data['value']}")
        
        # FAQ
        faqs_data = [
            {
                'question_ru': 'Как забронировать трансфер?',
                'question_en': 'How to book a transfer?',
                'answer_ru': 'Заполните форму на сайте или позвоните нам по телефону. Мы свяжемся с вами в течение 15 минут для подтверждения бронирования.',
                'answer_en': 'Fill out the form on the website or call us. We will contact you within 15 minutes to confirm your booking.',
                'order': 1,
            },
            {
                'question_ru': 'Можно ли отменить бронирование?',
                'question_en': 'Can I cancel my booking?',
                'answer_ru': 'Да, вы можете отменить бронирование бесплатно за 24 часа до поездки. При отмене менее чем за 24 часа может взиматься комиссия.',
                'answer_en': 'Yes, you can cancel your booking free of charge 24 hours before the trip. Cancellation less than 24 hours in advance may incur a fee.',
                'order': 2,
            },
            {
                'question_ru': 'Как оплатить трансфер?',
                'question_en': 'How to pay for the transfer?',
                'answer_ru': 'Оплатить можно наличными водителю или банковской картой. Также возможна оплата через PayPal или банковским переводом.',
                'answer_en': 'Payment can be made in cash to the driver or by bank card. Payment via PayPal or bank transfer is also possible.',
                'order': 3,
            },
            {
                'question_ru': 'Сколько стоит трансфер из аэропорта?',
                'question_en': 'How much does an airport transfer cost?',
                'answer_ru': 'Стоимость зависит от пункта назначения. Трансфер из аэропорта Вены в центр города начинается от 45€. Точную стоимость мы сообщим при бронировании.',
                'answer_en': 'The cost depends on the destination. Transfer from Vienna airport to the city center starts from 45€. We will provide the exact cost when booking.',
                'order': 4,
            },
            {
                'question_ru': 'Нужен ли детский бустер?',
                'question_en': 'Do I need a child seat?',
                'answer_ru': 'Если вы путешествуете с детьми, пожалуйста, укажите это при бронировании. Мы предоставим детское кресло или бустер бесплатно.',
                'answer_en': 'If you are traveling with children, please indicate this when booking. We will provide a child seat or booster free of charge.',
                'order': 5,
            },
        ]
        
        for data in faqs_data:
            faq, created = FAQ.objects.get_or_create(
                question_ru=data['question_ru'],
                defaults=data
            )
            if created:
                self.stdout.write(f"Created FAQ: {data['question_ru']}")
        
        # Testimonials
        testimonials_data = [
            {
                'name': 'Анна К.',
                'text_ru': 'Отличный сервис! Водитель встретил нас в аэропорту вовремя, машина была чистой и комфортной. Рекомендую всем!',
                'text_en': 'Excellent service! The driver met us at the airport on time, the car was clean and comfortable. I recommend to everyone!',
                'rating': 5,
            },
            {
                'name': 'Michael S.',
                'text_ru': 'Пользовались услугами несколько раз, всегда довольны. Профессионально и без задержек. Отличная команда!',
                'text_en': 'Used the service several times, always satisfied. Professional and without delays. Great team!',
                'rating': 5,
            },
            {
                'name': 'Елена В.',
                'text_ru': 'Заказывали трансфер на свадьбу. Всё прошло идеально! Водитель был пунктуален и очень вежлив.',
                'text_en': 'Ordered a transfer for a wedding. Everything went perfectly! The driver was punctual and very polite.',
                'rating': 5,
            },
            {
                'name': 'Thomas M.',
                'text_ru': 'Perfect service for business trips. Always on time, comfortable cars, and excellent communication. Will use again!',
                'text_en': 'Perfect service for business trips. Always on time, comfortable cars, and excellent communication. Will use again!',
                'rating': 5,
            },
        ]
        
        for data in testimonials_data:
            testimonial, created = Testimonial.objects.get_or_create(
                name=data['name'],
                defaults=data
            )
            if created:
                self.stdout.write(f"Created Testimonial: {data['name']}")
        
        self.stdout.write(self.style.SUCCESS('Database populated successfully!'))