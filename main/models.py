from django.db import models

class HoneyProduct(models.Model):
    # Основная информация
    title = models.CharField(max_length=200, verbose_name="Название продукта")
    short_description = models.CharField(
        max_length=300,
        verbose_name="Краткое описание",
        help_text="Короткое описание под названием (например: 'Натуральный мед высшего качества')"
    )

    # Детали продукта
    detailed_description = models.TextField(
        verbose_name="Подробное описание",
        help_text="Полное описание продукта с деталями"
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Цена",
        help_text="Цена в рублях"
    )
    weight = models.CharField(
        max_length=50,
        verbose_name="Вес",
        default="1000P",
        help_text="Например: 500г, 1кг, 1000P"
    )

    # Изображение
    image = models.ImageField(
        upload_to='honey_products/',
        verbose_name="Изображение продукта",
        help_text="Рекомендуемый размер: 400x400px"
    )

    # Статус
    is_active = models.BooleanField(default=True, verbose_name="Активный товар")
    is_featured = models.BooleanField(default=False, verbose_name="Рекомендуемый товар")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Медовая продукция"
        verbose_name_plural = "Медовая продукция"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.weight}"