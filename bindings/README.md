# Sprite Transforms - Rust-Python Bindings

Ce dossier contient un module Rust lié à Python pour gérer les transformations de sprites 2D en utilisant des quaternions.

## Structure

- `Cargo.toml` - Configuration du projet Rust
- `src/lib.rs` - Code Rust implémentant Quaternion et Transform
- `sprite2d.py` - Classe Python Sprite2D utilisant les bindings Rust
- `test_sprite_transforms.py` - Tests pour le module Rust
- `test_sprite2d.py` - Tests pour la classe Sprite2D
- `playbook.yml` - Playbook Ansible pour l'installation sur Arch Linux

## Installation sur Arch Linux

### Prérequis

- Ansible installé (`sudo pacman -S ansible`)
- Collection community.general (`ansible-galaxy collection install community.general`)

### Exécution du playbook

```bash
cd bindings
ansible-playbook playbook.yml
```

Le playbook va :
1. Mettre à jour les paquets système
2. Installer Rust, Cargo, Python et pytest
3. Installer maturin (outil de build pour extensions Python/Rust)
4. Compiler le module Rust
5. Exécuter les tests

## Utilisation

```python
from sprite2d import Sprite2D

# Créer un sprite
sprite = Sprite2D(name="player", width=32.0, height=64.0)

# Définir la position
sprite.set_position(100.0, 200.0, 0.0)

# Définir l'échelle
sprite.set_scale(2.0, 2.0)

# Définir une rotation (en radians, autour de l'axe Z par défaut)
import math
sprite.set_rotation(math.pi / 4.0)  # 45 degrés

# Transformer un point local en monde
world_x, world_y, world_z = sprite.transform_point(1.0, 0.0)

# Obtenir les coins transformés du sprite
corners = sprite.get_corners()
```

## API Rust

### Quaternion

- `new(w, x, y, z)` - Créer un quaternion
- `identity()` - Quaternion identité
- `from_axis_angle(axis_x, axis_y, axis_z, angle_rad)` - Créer depuis un axe-angle
- `multiply(other)` - Multiplier deux quaternions
- `normalize()` - Normaliser le quaternion
- `rotate_point(x, y, z)` - Tourner un point 3D

### Transform

- `new()` - Créer une transformation identité
- `set_position(x, y, z)` - Définir la position
- `set_scale(sx, sy)` - Définir l'échelle
- `set_rotation_axis_angle(ax, ay, az, angle)` - Définir la rotation
- `rotate_point(x, y, z)` - Tourner un point
- `transform_point(x, y)` - Appliquer toute la transformation

## Tests

Les tests utilisent pytest :

```bash
pytest test_sprite_transforms.py -v
pytest test_sprite2d.py -v
```
