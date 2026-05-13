"""
Tests for the Sprite2D class.
"""

import pytest
import math
from sprite2d import Sprite2D


class TestSprite2D:
    """Tests for the Sprite2D class"""

    def test_default_constructor(self):
        """Test default sprite construction"""
        sprite = Sprite2D()
        assert sprite.name == "sprite"
        assert sprite.width == 1.0
        assert sprite.height == 1.0

    def test_custom_constructor(self):
        """Test sprite construction with custom parameters"""
        sprite = Sprite2D(name="player", width=32.0, height=64.0)
        assert sprite.name == "player"
        assert sprite.width == 32.0
        assert sprite.height == 64.0

    def test_set_position(self):
        """Test setting sprite position"""
        sprite = Sprite2D()
        sprite.set_position(10.0, 20.0, 5.0)
        
        pos = sprite.get_position()
        assert pos[0] == 10.0
        assert pos[1] == 20.0
        assert pos[2] == 5.0

    def test_set_scale(self):
        """Test setting sprite scale"""
        sprite = Sprite2D()
        sprite.set_scale(2.0, 3.0)
        
        scale = sprite.get_scale()
        assert scale[0] == 2.0
        assert scale[1] == 3.0

    def test_set_rotation(self):
        """Test setting sprite rotation"""
        sprite = Sprite2D()
        angle = math.pi / 4.0  # 45 degrees
        sprite.set_rotation(angle)
        
        # Rotate a point and verify
        x, y, z = sprite.rotate_point(1.0, 0.0, 0.0)
        expected_x = math.cos(angle)
        expected_y = math.sin(angle)
        
        assert abs(x - expected_x) < 1e-6
        assert abs(y - expected_y) < 1e-6

    def test_set_rotation_custom_axis(self):
        """Test setting sprite rotation with custom axis"""
        sprite = Sprite2D()
        angle = math.pi / 2.0
        sprite.set_rotation(angle, axis=(1.0, 0.0, 0.0))  # Rotate around X
        
        # Point (0, 1, 0) rotated 90 deg around X should be (0, 0, 1)
        x, y, z = sprite.rotate_point(0.0, 1.0, 0.0)
        
        assert abs(x) < 1e-6
        assert abs(y) < 1e-6
        assert abs(z - 1.0) < 1e-6

    def test_transform_point(self):
        """Test transforming a point through sprite"""
        sprite = Sprite2D()
        sprite.set_position(10.0, 20.0, 0.0)
        
        x, y, z = sprite.transform_point(1.0, 2.0)
        
        assert abs(x - 11.0) < 1e-6
        assert abs(y - 22.0) < 1e-6

    def test_get_corners_no_transform(self):
        """Test getting corners with no transformation"""
        sprite = Sprite2D(width=2.0, height=2.0)
        corners = sprite.get_corners()
        
        assert len(corners) == 4
        
        # With no transform and size 2x2, corners should be at ±1 from origin
        assert corners[0][0] == -1.0  # top left x
        assert corners[0][1] == 1.0   # top left y
        
        assert corners[1][0] == 1.0   # top right x
        assert corners[1][1] == 1.0   # top right y
        
        assert corners[2][0] == 1.0   # bottom right x
        assert corners[2][1] == -1.0  # bottom right y
        
        assert corners[3][0] == -1.0  # bottom left x
        assert corners[3][1] == -1.0  # bottom left y

    def test_get_corners_with_translation(self):
        """Test getting corners with translation"""
        sprite = Sprite2D(width=2.0, height=2.0)
        sprite.set_position(5.0, 10.0, 0.0)
        
        corners = sprite.get_corners()
        
        # All corners should be translated by (5, 10)
        assert corners[0][0] == 4.0   # top left x: -1 + 5
        assert corners[0][1] == 11.0  # top left y: 1 + 10

    def test_get_corners_with_scale(self):
        """Test getting corners with scale"""
        sprite = Sprite2D(width=2.0, height=2.0)
        sprite.set_scale(2.0, 3.0)
        
        corners = sprite.get_corners()
        
        # Corners should be scaled
        assert corners[0][0] == -2.0  # top left x: -1 * 2
        assert corners[0][1] == 3.0   # top left y: 1 * 3

    def test_get_corners_with_rotation(self):
        """Test getting corners with 90 degree rotation"""
        sprite = Sprite2D(width=2.0, height=2.0)
        sprite.set_rotation(math.pi / 2.0)
        
        corners = sprite.get_corners()
        
        # Top left (-1, 1) rotated 90 deg should be (-1, -1)
        assert abs(corners[0][0] - (-1.0)) < 1e-6
        assert abs(corners[0][1] - (-1.0)) < 1e-6

    def test_get_corners_combined_transform(self):
        """Test getting corners with combined transformations"""
        sprite = Sprite2D(width=2.0, height=2.0)
        sprite.set_scale(2.0, 2.0)
        sprite.set_rotation(math.pi / 2.0)
        sprite.set_position(10.0, 20.0, 5.0)
        
        corners = sprite.get_corners()
        
        # Top left (-1, 1): scale to (-2, 2), rotate 90 deg to (-2, -2), translate to (8, 18, 5)
        assert abs(corners[0][0] - 8.0) < 1e-6
        assert abs(corners[0][1] - 18.0) < 1e-6
        assert abs(corners[0][2] - 5.0) < 1e-6

    def test_repr(self):
        """Test string representation"""
        sprite = Sprite2D(name="hero", width=10.0, height=20.0)
        repr_str = repr(sprite)
        
        assert "Sprite2D" in repr_str
        assert "hero" in repr_str
        assert "10.0" in repr_str
        assert "20.0" in repr_str

    def test_rotate_point_method(self):
        """Test rotate_point method directly"""
        sprite = Sprite2D()
        angle = math.pi / 2.0
        sprite.set_rotation(angle)
        
        x, y, z = sprite.rotate_point(1.0, 0.0, 0.0)
        
        assert abs(x) < 1e-6
        assert abs(y - 1.0) < 1e-6
        assert abs(z) < 1e-6


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
