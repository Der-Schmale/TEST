#!/usr/bin/env python3
"""
Classic Pong Game
A simple two-player Pong game with AI opponent
"""
import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
PADDLE_WIDTH = 15
PADDLE_HEIGHT = 90
BALL_SIZE = 15
PADDLE_SPEED = 7
BALL_SPEED_X = 5
BALL_SPEED_Y = 5
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)

# Game objects
class Paddle:
    """Represents a paddle in the game"""
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PADDLE_WIDTH, PADDLE_HEIGHT)
        self.speed = PADDLE_SPEED
        self.score = 0

    def move_up(self):
        """Move paddle up"""
        if self.rect.top > 0:
            self.rect.y -= self.speed

    def move_down(self):
        """Move paddle down"""
        if self.rect.bottom < WINDOW_HEIGHT:
            self.rect.y += self.speed

    def draw(self, screen):
        """Draw the paddle"""
        pygame.draw.rect(screen, WHITE, self.rect)


class Ball:
    """Represents the ball in the game"""
    def __init__(self):
        self.rect = pygame.Rect(WINDOW_WIDTH // 2 - BALL_SIZE // 2,
                                WINDOW_HEIGHT // 2 - BALL_SIZE // 2,
                                BALL_SIZE, BALL_SIZE)
        self.reset()

    def reset(self):
        """Reset ball to center with random direction"""
        self.rect.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
        self.speed_x = BALL_SPEED_X * random.choice([-1, 1])
        self.speed_y = BALL_SPEED_Y * random.choice([-1, 1])

    def move(self):
        """Move the ball"""
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        # Bounce off top and bottom walls
        if self.rect.top <= 0 or self.rect.bottom >= WINDOW_HEIGHT:
            self.speed_y *= -1

    def draw(self, screen):
        """Draw the ball"""
        pygame.draw.ellipse(screen, WHITE, self.rect)


class PongGame:
    """Main game class"""
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Pong")
        self.clock = pygame.time.Clock()

        # Create game objects
        self.player_paddle = Paddle(30, WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2)
        self.ai_paddle = Paddle(WINDOW_WIDTH - 30 - PADDLE_WIDTH,
                                WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2)
        self.ball = Ball()

        # Font for score display
        self.font = pygame.font.Font(None, 74)
        self.small_font = pygame.font.Font(None, 36)

        self.running = True
        self.paused = False

    def handle_events(self):
        """Handle user input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE:
                    self.paused = not self.paused
                elif event.key == pygame.K_r:
                    self.reset_game()

        # Player controls (W/S or Up/Down arrows)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.player_paddle.move_up()
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.player_paddle.move_down()

    def update_ai(self):
        """Simple AI for the opponent paddle"""
        # AI follows the ball with some reaction delay
        if self.ai_paddle.rect.centery < self.ball.rect.centery - 20:
            self.ai_paddle.move_down()
        elif self.ai_paddle.rect.centery > self.ball.rect.centery + 20:
            self.ai_paddle.move_up()

    def check_collisions(self):
        """Check for ball-paddle collisions"""
        # Player paddle collision
        if self.ball.rect.colliderect(self.player_paddle.rect):
            if self.ball.speed_x < 0:  # Only bounce if ball is moving towards paddle
                self.ball.speed_x *= -1
                # Add some variation based on where ball hits paddle
                relative_intersect_y = (self.player_paddle.rect.centery - self.ball.rect.centery)
                self.ball.speed_y = -relative_intersect_y * 0.1

        # AI paddle collision
        if self.ball.rect.colliderect(self.ai_paddle.rect):
            if self.ball.speed_x > 0:  # Only bounce if ball is moving towards paddle
                self.ball.speed_x *= -1
                # Add some variation based on where ball hits paddle
                relative_intersect_y = (self.ai_paddle.rect.centery - self.ball.rect.centery)
                self.ball.speed_y = -relative_intersect_y * 0.1

    def check_scoring(self):
        """Check if a player scored"""
        if self.ball.rect.left <= 0:
            # AI scores
            self.ai_paddle.score += 1
            self.ball.reset()
        elif self.ball.rect.right >= WINDOW_WIDTH:
            # Player scores
            self.player_paddle.score += 1
            self.ball.reset()

    def reset_game(self):
        """Reset the game"""
        self.player_paddle.score = 0
        self.ai_paddle.score = 0
        self.ball.reset()
        self.paused = False

    def draw(self):
        """Draw all game elements"""
        # Clear screen
        self.screen.fill(BLACK)

        # Draw center line
        for i in range(0, WINDOW_HEIGHT, 20):
            pygame.draw.rect(self.screen, GRAY, (WINDOW_WIDTH // 2 - 2, i, 4, 10))

        # Draw paddles and ball
        self.player_paddle.draw(self.screen)
        self.ai_paddle.draw(self.screen)
        self.ball.draw(self.screen)

        # Draw scores
        player_score_text = self.font.render(str(self.player_paddle.score), True, WHITE)
        ai_score_text = self.font.render(str(self.ai_paddle.score), True, WHITE)
        self.screen.blit(player_score_text, (WINDOW_WIDTH // 4, 30))
        self.screen.blit(ai_score_text, (3 * WINDOW_WIDTH // 4 - ai_score_text.get_width(), 30))

        # Draw pause message if paused
        if self.paused:
            pause_text = self.small_font.render("PAUSED - Press SPACE to resume", True, WHITE)
            text_rect = pause_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(pause_text, text_rect)

        # Draw controls hint
        controls_text = self.small_font.render("W/S or ↑/↓ to move | SPACE to pause | R to restart | ESC to quit", True, GRAY)
        self.screen.blit(controls_text, (10, WINDOW_HEIGHT - 40))

        pygame.display.flip()

    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()

            if not self.paused:
                # Update game state
                self.update_ai()
                self.ball.move()
                self.check_collisions()
                self.check_scoring()

            # Draw everything
            self.draw()

            # Control frame rate
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


def main():
    """Entry point for the game"""
    game = PongGame()
    game.run()


if __name__ == "__main__":
    main()
