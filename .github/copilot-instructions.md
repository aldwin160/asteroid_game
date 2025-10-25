# Asteroid Game - AI Development Guide

This document provides essential information for AI agents working with this Pygame-based Asteroid game codebase.

## Project Architecture

### Core Components
- `circleshape.py`: Base class for all game objects, implementing common physics properties
- `player.py`: Player ship implementation inheriting from CircleShape
- `constants.py`: Game-wide configuration constants
- `main.py`: Game loop and initialization

### Design Patterns
1. Every game object inherits from `CircleShape` which provides:
   - Position vector
   - Velocity vector
   - Collision radius
   - Required method stubs (`draw`, `update`)

2. GameObject Rendering:
   - Each object implements its own `draw(screen)` method
   - Player uses polygon-based triangle rendering
   - Screen coordinates: (0,0) is top-left, y increases downward

## Development Environment

### Requirements
- Python 3.12+
- Pygame 2.6.1

### Game Constants
Key dimensions defined in `constants.py`:
- Screen: 1280x720
- Player radius: 20px
- Asteroid sizes: 20-60px (3 kinds)

## Working with the Codebase

### Adding New Game Objects
1. Create a new class inheriting from `CircleShape`
2. Implement required methods:
   ```python
   def draw(self, screen):
       # Rendering logic
   
   def update(self, dt):
       # Physics/movement logic
   ```

### Sprite Container System
CircleShape supports automatic sprite group management:
```python
if hasattr(self, "containers"):
    super().__init__(self.containers)
```
Set class-level `containers` attribute to enable auto-grouping.

## Current Project Status
Basic game loop and player rendering implemented. Next development phases:
- Player movement
- Asteroid spawning and movement
- Collision detection
- Scoring system