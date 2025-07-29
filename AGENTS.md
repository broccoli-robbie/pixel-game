# AGENTS.md - Development Guidelines

## Build/Run Commands
- Run game: `python3 main.py` or `uv run main.py`
- Install dependencies: `uv sync` or `pip install pygame>=2.6.1`
- No test framework configured - create tests using standard unittest or pytest if needed

## Code Style Guidelines
- **Language**: Python 3.12+ with pygame for game development
- **Imports**: Standard library first, then third-party (pygame), then local imports
- **Spacing**: Use spaces around operators (e.g., `= pos`, `* speed`)
- **Classes**: PascalCase (Game, Player, Level, Tile)
- **Variables/Methods**: snake_case (display_surface, obstacle_sprites, create_map)
- **Constants**: UPPER_CASE in settings.py (WIDTH, HEIGHT, FPS, TILESIZE)

## Architecture Patterns
- Game objects inherit from pygame.sprite.Sprite
- Use sprite groups for collision detection and rendering
- Separate concerns: main.py (game loop), level.py (world), player.py (character)
- Store game constants in settings.py
- Asset paths use forward slashes: 'assets/graphics/test/player.png'

## Error Handling
- No explicit error handling patterns observed - add try/catch for file operations
- Use pygame's built-in collision detection methods