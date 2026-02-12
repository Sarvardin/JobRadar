from django.db import models



from django.db import models


class Vacancy(models.Model):
    # Основная информация
    title = models.CharField(max_length=255, verbose_name="Название вакансии")
    company = models.CharField(max_length=255, verbose_name="Компания")

    # Ссылки и идентификация (unique=True не даст сохранить одну и ту же вакансию дважды)
    url = models.URLField(unique=True, verbose_name="Ссылка на вакансию")
    source_site = models.CharField(max_length=100, verbose_name="Источник (например, Habr, HH)")

    # Зарплата (делаем раздельной для фильтрации "от" и "до")
    salary_from = models.IntegerField(null=True, blank=True, verbose_name="Зарплата от")
    salary_to = models.IntegerField(null=True, blank=True, verbose_name="Зарплата до")
    currency = models.CharField(max_length=10, default='RUB', verbose_name="Валюта")

    # Детали
    description = models.TextField(verbose_name="Описание вакансии", blank=True)
    skills = models.CharField(max_length=500, verbose_name="Ключевые навыки (через запятую)", blank=True)

    # Метаданные
    is_junior = models.BooleanField(default=True, verbose_name="Для джунов?")
    remote = models.BooleanField(default=False, verbose_name="Удаленка")

    # Даты
    date_published = models.DateTimeField(verbose_name="Дата публикации на источнике")
    date_found = models.DateTimeField(auto_now_add=True, verbose_name="Дата нахождения ботом")

    class Meta:
        verbose_name = "Вакансия"
        verbose_name_plural = "Вакансии"
        ordering = ['-date_published']  # Новые вакансии будут сверху

    def __str__(self):
        return f"{self.title} в {self.company}"
# Create your models here.
