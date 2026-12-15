import math

class Circle:
    def __init__(self, name: str):
        self.name = name
        self._radius = None

    @property
    def radius(self) -> float:
        return self._radius
    # Обрабатываем данные через сеттер
    @radius.setter
    def radius(self, value: float):
        if value <= 0:
            raise ValueError('Радиус должен быть больше нуля')
        self._radius = float(value)
    # Возвращаем значение через геттер
    @property
    def area(self) -> float:
        return (self.radius ** 2) * math.pi

# Наследуем класс от Circle
class Sphere(Circle):

    @property
    def area(self) -> float:
        # Переопределяем только формулу для 3D
        return (self.radius ** 2) * math.pi * 4

# Блок выполнения
def get_radius_from_user() -> float:
    while True:
        try:
            # Обработка ошибок
            return float(input('Введите число: '))
        except ValueError:
            print('Введено не число! Попробуйте снова.')


if __name__ == "__main__":
    # Работа с 2D
    my_circle = Circle('Мой круг')
    my_circle.radius = get_radius_from_user()
    print(f'Площадь вашего круга: {my_circle.area:.2f}')

    # Работа с 3D
    my_sphere = Sphere('Моя сфера')
    my_sphere.radius = my_circle.radius  # Используем уже введенный радиус
    print(f'Площадь вашей сферы: {my_sphere.area:.2f}')

    # Словари для хранения данных
    stats_dict = {
        my_circle.name: my_circle.area,
        my_sphere.name: my_sphere.area
    }
    print(f'Статистика: {stats_dict}')
