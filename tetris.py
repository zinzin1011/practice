import pygame
import random

# 화면 설정
WIDTH = 300
HEIGHT = 600
CELL_SIZE = 30
ROWS = HEIGHT // CELL_SIZE
COLS = WIDTH // CELL_SIZE

# 색상
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
COLORS = [
    (0, 255, 255),
    (0, 0, 255),
    (255, 165, 0),
    (255, 255, 0),
    (0, 255, 0),
    (255, 0, 255),
    (255, 0, 0),
]

# 테트리스 블록 모양
SHAPES = [
    [[1, 1], [1, 1]],
    [[1, 0, 0], [1, 1, 1]],
    [[0, 0, 1], [1, 1, 1]],
    [[1, 1, 1, 1]],
    [[1, 1, 0], [0, 1, 1]],
    [[0, 1, 1], [1, 1, 0]],
    [[1, 1, 1], [0, 1, 0]],
]


class Tetris:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tetris")
        self.clock = pygame.time.Clock()
        self.running = True
        self.board = [[None for _ in range(COLS)] for _ in range(ROWS)]
        self.current_piece = self.create_piece()
        self.current_pos = [0, self.get_spawn_col()]
        self.drop_interval = 500
        self.last_drop_time = pygame.time.get_ticks()

    def create_piece(self):
        shape = random.choice(SHAPES)
        color = random.choice(COLORS)
        return {"shape": shape, "color": color}

    def get_spawn_col(self):
        shape_width = len(self.current_piece["shape"][0])
        return max(0, COLS // 2 - shape_width // 2)

    def rotate(self):
        shape = self.current_piece["shape"]
        rotated = [list(row) for row in zip(*shape[::-1])]
        if self.is_valid_move(rotated, self.current_pos[0], self.current_pos[1]):
            self.current_piece["shape"] = rotated

    def is_valid_move(self, shape, row, col):
        for r in range(len(shape)):
            for c in range(len(shape[r])):
                if shape[r][c]:
                    nr = row + r
                    nc = col + c
                    if nr >= ROWS or nc < 0 or nc >= COLS:
                        return False
                    if nr >= 0 and self.board[nr][nc] is not None:
                        return False
        return True

    def hard_drop(self):
        while self.is_valid_move(self.current_piece["shape"], self.current_pos[0] + 1, self.current_pos[1]):
            self.current_pos[0] += 1
        self.lock_piece()

    def move(self, dx):
        if self.is_valid_move(self.current_piece["shape"], self.current_pos[0], self.current_pos[1] + dx):
            self.current_pos[1] += dx

    def move_down(self):
        if self.is_valid_move(self.current_piece["shape"], self.current_pos[0] + 1, self.current_pos[1]):
            self.current_pos[0] += 1
        else:
            self.lock_piece()

    def lock_piece(self):
        shape = self.current_piece["shape"]
        color = self.current_piece["color"]
        for r in range(len(shape)):
            for c in range(len(shape[r])):
                if shape[r][c]:
                    nr = self.current_pos[0] + r
                    nc = self.current_pos[1] + c
                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        self.board[nr][nc] = color

        self.clear_lines()
        self.current_piece = self.create_piece()
        self.current_pos = [0, self.get_spawn_col()]
        if not self.is_valid_move(self.current_piece["shape"], self.current_pos[0], self.current_pos[1]):
            self.running = False

    def clear_lines(self):
        for row in range(ROWS - 1, -1, -1):
            if all(cell is not None for cell in self.board[row]):
                del self.board[row]
                self.board.insert(0, [None for _ in range(COLS)])

    def draw_board(self):
        self.screen.fill(BLACK)
        for r in range(ROWS):
            for c in range(COLS):
                if self.board[r][c] is not None:
                    pygame.draw.rect(self.screen, self.board[r][c], (c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE))
                    pygame.draw.rect(self.screen, GRAY, (c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)
        self.draw_piece()
        pygame.display.flip()

    def draw_piece(self):
        shape = self.current_piece["shape"]
        color = self.current_piece["color"]
        for r in range(len(shape)):
            for c in range(len(shape[r])):
                if shape[r][c]:
                    pygame.draw.rect(
                        self.screen,
                        color,
                        (self.current_pos[1] * CELL_SIZE + c * CELL_SIZE, self.current_pos[0] * CELL_SIZE + r * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                    )
                    pygame.draw.rect(
                        self.screen,
                        GRAY,
                        (self.current_pos[1] * CELL_SIZE + c * CELL_SIZE, self.current_pos[0] * CELL_SIZE + r * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                        1,
                    )

    def run(self):
        while self.running:
            self.clock.tick(60)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.move(-1)
                    elif event.key == pygame.K_RIGHT:
                        self.move(1)
                    elif event.key == pygame.K_UP:
                        self.rotate()
                    elif event.key == pygame.K_DOWN:
                        self.move_down()
                    elif event.key == pygame.K_SPACE:
                        self.hard_drop()

            now = pygame.time.get_ticks()
            if now - self.last_drop_time >= self.drop_interval:
                self.move_down()
                self.last_drop_time = now

            self.draw_board()

        pygame.quit()


if __name__ == "__main__":
    game = Tetris()
    game.run()
