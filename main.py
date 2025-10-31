import pygame as pg
from object import Object
from snake import Snake
from helpers import (
    BACKGROUND_COLOR,
    SNAKE_COLOR,
    FOOD_COLOR,
    BASE_FONT,
    FPS,
    TILE_SIZE,
    TIME,
    TIME_STEP,
    WINDOW,
    input_active,
    input_color,
    clock,
    db,
    gameScreen,
    get_random_position,
)

# Создание змейки
snake = Snake()
segments = [snake.rect.copy()]

# Создание еды
food = Object()

# Флаг инициализации пользователя
user_initialized = False
# Имя пользователя
username = ""

# Создание инпута
input_label_rect = pg.Rect(100, 100, 200, 100)
input_rect = pg.Rect(100, 200, 140, 32)

# Создание экрана завершения игры
game_over_rect = pg.Rect(150, 100, 200, 200)
game_over = False

# Главный цикл игры
while True:
    # Частота обновления экрана
    clock.tick(FPS)
    # Цикл обработки событий
    for event in pg.event.get():
        # Выход из игры
        if event.type == pg.QUIT:
            exit()
        # Если игрок не авторизован
        elif not user_initialized:
            # Смена статуса активности инпута при нажатии на кнопку мыши
            if event.type == pg.MOUSEBUTTONDOWN:
                input_active = input_rect.collidepoint(event.pos)
            # Обработка событий клавиатуры
            if event.type == pg.KEYDOWN:
                # Проверка на нажатие Backspace
                if event.key == pg.K_BACKSPACE:
                    # Избавление от последнего символа при нажатии на Backspace
                    username = username[:-1]
                # При нажатии на Enter игрок считается авторизованным
                elif event.key == pg.K_RETURN:
                    user_initialized = True
                # Использование юникода для формирования строки
                else:
                    username += event.unicode
            # Заливка игрового экрана цветом
            gameScreen.fill(BACKGROUND_COLOR)

            # Текст заголовка инпута
            input_label_text = "Write your name below\nPress Enter to begin the game\nYou win at reaching 20 points and above!"

            # Отрисовка текста заголовка инпута
            input_label_text_surface = BASE_FONT.render(
                input_label_text, True, pg.Color("white")
            )
            gameScreen.blit(
                input_label_text_surface,
                (input_label_rect.x + 5, input_label_rect.y + 5),
            )

            # В зависимости от активности инпута меняется цвет инпута
            input_color = FOOD_COLOR if input_active else SNAKE_COLOR

            # Отрисовка инпута
            pg.draw.rect(gameScreen, input_color, input_rect)

            # Отрисовка текста инпута
            text_surface = BASE_FONT.render(username, True, pg.Color("white"))
            gameScreen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))

            # Установка ширины инпута в зависимости от введённого текста
            input_rect.w = max(100, text_surface.get_width() + 10)
        else:
            # Если игра была окончена
            if game_over:
                # Внесение в БД результатов игры
                db.insert_score(username, snake.length - 1)
                # Взятие из БД топ 5 игроков
                top_5_player = db.get_score()
                # Если новая игра не начата
                if not begin_new_game:
                    # Заливка игрового экрана цветом
                    gameScreen.fill(BACKGROUND_COLOR)

                    # Формирование текста окончания игры
                    game_over_text = f"GAME OVER\nYour score: {snake.length - 1}"
                    if snake.length > 20:
                        game_over_text += "\nYou won!"
                    game_over_text += "\n\nTop 5 players:"
                    for line in top_5_player:
                        game_over_text += f"\n{line[1]}: {line[2]}"
                    game_over_text += "\n\nPress Enter to start new game"

                    # Отрисовка текста окончания игры
                    text_surface = BASE_FONT.render(
                        game_over_text, True, pg.Color("white")
                    )
                    gameScreen.blit(
                        text_surface, (game_over_rect.x + 5, game_over_rect.y + 5)
                    )

                    # Если игрок нажал Enter, меняется флаг начала игры
                    if event.type == pg.KEYDOWN and event.key == pg.K_RETURN:
                        begin_new_game = True
                        # Заливка игрового экрана цветом
                        gameScreen.fill(BACKGROUND_COLOR)
                        # Отрисовка текста загрузки новой игры
                        game_over_text = "Now loading..."
                        text_surface = BASE_FONT.render(
                            game_over_text, True, pg.Color("white")
                        )
                        gameScreen.blit(
                            text_surface,
                            (game_over_rect.x + 80, game_over_rect.y + 100),
                        )

                # Если новая игра начата
                else:
                    # Сброс длины змейки и расположения объектов
                    snake.rect.center, food.rect.center = (
                        get_random_position(),
                        get_random_position(),
                    )
                    snake.length, snake.dir = 1, (0, 0)
                    segments = [snake.rect.copy()]

                    # Изменение флага окончания игры
                    game_over = False
            # Если игра не окончена
            else:
                # Обработка нажатий WASD
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_w:
                        snake.dir = (0, -TILE_SIZE)
                    if event.key == pg.K_s:
                        snake.dir = (0, TILE_SIZE)
                    if event.key == pg.K_a:
                        snake.dir = (-TILE_SIZE, 0)
                    if event.key == pg.K_d:
                        snake.dir = (TILE_SIZE, 0)

                # Заливка игрового экрана цветом
                gameScreen.fill(BACKGROUND_COLOR)

                # Управление змейкой
                time_now = pg.time.get_ticks()
                if time_now - TIME > TIME_STEP:
                    time = time_now
                    snake.rect.move_ip(snake.dir)
                    segments.append(snake.rect.copy())
                    segments = segments[-snake.length :]

                # Поедание объекта змейкой
                if snake.rect.center == food.rect.center:
                    food.rect.center = get_random_position()
                    snake.length += 1

                # Столкновение с границами и телом змейки
                snake_collision = pg.Rect.collidelist(snake.rect, segments[:-1]) != -1
                if (
                    snake.rect.left < 0
                    or snake.rect.right > WINDOW
                    or snake.rect.top < 0
                    or snake.rect.bottom > WINDOW
                    or snake_collision
                ):
                    # В таком случае игра закончена и не начата снова
                    game_over = True
                    begin_new_game = False

                # Отрисовка объекта змейки
                [pg.draw.rect(gameScreen, SNAKE_COLOR, segment) for segment in segments]
                # Отрисовка объекта еды
                pg.draw.rect(gameScreen, FOOD_COLOR, food.rect)

        # Обновление экрана
        pg.display.flip()
