"""Реализация классической игры «Змейка» на Python и Pygame."""

from pathlib import Path
from random import choice, randint

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Все возможные направления движения змейки:
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки:
BORDER_COLOR = (93, 216, 228)

# Цвет яблока:
APPLE_COLOR = (255, 0, 0)

# Цвет змейки:
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 20

# Минимальная и максимальная скорость игры:
MIN_SPEED = 5
MAX_SPEED = 40

# Шаг изменения скорости клавишами q и w:
SPEED_STEP = 1

# Центральная точка игрового поля:
CENTER_POSITION = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

# Все ячейки игрового поля:
ALL_CELLS = {
    (x * GRID_SIZE, y * GRID_SIZE)
    for x in range(GRID_WIDTH)
    for y in range(GRID_HEIGHT)
}

# Новое направление для пары «клавиша, текущее направление»:
DIRECTIONS_BY_KEY = {
    (pygame.K_UP, LEFT): UP,
    (pygame.K_UP, RIGHT): UP,
    (pygame.K_DOWN, LEFT): DOWN,
    (pygame.K_DOWN, RIGHT): DOWN,
    (pygame.K_LEFT, UP): LEFT,
    (pygame.K_LEFT, DOWN): LEFT,
    (pygame.K_RIGHT, UP): RIGHT,
    (pygame.K_RIGHT, DOWN): RIGHT,
}

# Файл для хранения рекордного размера змейки:
RECORD_FILE = Path(__file__).with_name('.the_snake_record')

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


class GameObject:
    """Базовый класс всех игровых объектов."""

    def __init__(self, position=CENTER_POSITION, body_color=None):
        """Инициализирует позицию и цвет игрового объекта.

        :param position: позиция объекта на игровом поле,
            по умолчанию - центральная точка поля.
        :param body_color: цвет объекта, по умолчанию не задан:
            он определяется в дочерних классах.
        """
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Рисует объект на игровом поле.

        Метод предназначен для переопределения в дочерних
        классах, поэтому по умолчанию не выполняет действий.
        """
        pass

    def draw_cell(self, position, color, border=True):
        """Закрашивает ячейку по координатам указанным цветом.

        :param position: координаты левого верхнего угла ячейки.
        :param color: цвет заливки ячейки.
        :param border: нужно ли рисовать рамку ячейки.
        """
        cell = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, color, cell)
        if border:
            pygame.draw.rect(screen, BORDER_COLOR, cell, 1)


class Apple(GameObject):
    """Класс яблока - еды для змейки."""

    def __init__(self, occupied_positions=()):
        """Создаёт яблоко и размещает его в случайной ячейке.

        :param occupied_positions: координаты ячеек, занятых
            змейкой: в них яблоко попасть не должно.
        """
        super().__init__(body_color=APPLE_COLOR)
        self.randomize_position(occupied_positions)

    def randomize_position(self, occupied_positions=()):
        """Перемещает яблоко в случайную свободную ячейку поля.

        :param occupied_positions: координаты занятых ячеек.
        """
        free_cells = tuple(ALL_CELLS - set(occupied_positions))
        if not free_cells:
            return
        self.position = free_cells[randint(0, len(free_cells) - 1)]

    def draw(self):
        """Отрисовывает яблоко на игровом поле."""
        self.draw_cell(self.position, self.body_color)


class Snake(GameObject):
    """Класс змейки: движение, рост, управление и отрисовка."""

    def __init__(self):
        """Инициализирует змейку и задаёт ей начальное состояние."""
        super().__init__(body_color=SNAKE_COLOR)
        self.speed = SPEED
        self.reset(direction=RIGHT)

    def get_head_position(self):
        """Возвращает координаты головы змейки."""
        return self.positions[0]

    def update_direction(self):
        """Применяет направление, выбранное игроком, к движению."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Перемещает змейку на одну ячейку в сторону движения."""
        head_x, head_y = self.get_head_position()
        delta_x, delta_y = self.direction
        new_head = (
            (head_x + delta_x * GRID_SIZE) % SCREEN_WIDTH,
            (head_y + delta_y * GRID_SIZE) % SCREEN_HEIGHT,
        )
        self.positions.insert(0, new_head)
        if len(self.positions) > self.length:
            self.last = self.positions.pop()
        else:
            self.last = None

    def draw(self):
        """Отрисовывает голову и затирает след последнего сегмента."""
        if self.last is not None:
            self.draw_cell(self.last, BOARD_BACKGROUND_COLOR, border=False)
        self.draw_cell(self.positions[0], self.body_color)

    def reset(self, direction=None):
        """Сбрасывает змейку в начальное состояние.

        :param direction: направление движения после сброса,
            по умолчанию выбирается случайное направление.
        """
        self.length = 1
        self.positions = [CENTER_POSITION]
        if direction is None:
            direction = choice(DIRECTIONS)
        self.direction = direction
        self.next_direction = None
        self.last = None


def load_record():
    """Возвращает рекордный размер змейки из файла или ноль."""
    try:
        return int(RECORD_FILE.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return 0


def save_record(record):
    """Сохраняет рекордный размер змейки в файл.

    :param record: рекордный размер змейки.
    """
    try:
        RECORD_FILE.write_text(str(record), encoding='utf-8')
    except OSError:
        pass


def handle_keys(game_object):
    """Обрабатывает нажатия клавиш управления змейкой.

    :param game_object: змейка, которой управляет игрок.
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type != pygame.KEYDOWN:
            continue
        if event.key == pygame.K_ESCAPE:
            pygame.quit()
            raise SystemExit
        if event.key == pygame.K_q:
            game_object.speed = max(
                MIN_SPEED, game_object.speed - SPEED_STEP
            )
        elif event.key == pygame.K_w:
            game_object.speed = min(
                MAX_SPEED, game_object.speed + SPEED_STEP
            )
        else:
            game_object.next_direction = DIRECTIONS_BY_KEY.get(
                (event.key, game_object.direction),
                game_object.direction,
            )


def main():
    """Запускает основной игровой цикл игры «Змейка»."""
    # Инициализация PyGame:
    pygame.init()
    # Создание экземпляров классов:
    snake = Snake()
    apple = Apple(snake.positions)
    record = max(load_record(), snake.length)

    while True:
        clock.tick(snake.speed)
        handle_keys(snake)
        snake.update_direction()
        snake.move()

        head_position = snake.get_head_position()
        if head_position == apple.position:
            snake.length += 1
            apple.randomize_position(snake.positions)

        if (
            len(snake.positions) > 1
            and head_position in snake.positions[1:]
        ):
            snake.reset()
            screen.fill(BOARD_BACKGROUND_COLOR)

        snake.draw()
        apple.draw()
        pygame.display.update()

        if snake.length > record:
            record = snake.length
            save_record(record)
        pygame.display.set_caption(
            f'Змейка | Рекорд: {record} | Скорость: {snake.speed} '
            '| клавиши q и w'
        )


if __name__ == '__main__':
    main()
