import pytest
import math
from sprite_transforms import Quaternion, Transform


class TestQuaternion:
    """Tests for the Quaternion class"""

    def test_identity(self):
        """Test identity quaternion creation"""
        q = Quaternion.identity()
        assert q.w == 1.0
        assert q.x == 0.0
        assert q.y == 0.0
        assert q.z == 0.0

    def test_constructor(self):
        """Test quaternion construction"""
        q = Quaternion(1.0, 2.0, 3.0, 4.0)
        assert q.w == 1.0
        assert q.x == 2.0
        assert q.y == 3.0
        assert q.z == 4.0

    def test_from_axis_angle(self):
        """Test quaternion from axis-angle representation"""
        # 90 degree rotation around Z axis
        angle = math.pi / 2.0
        q = Quaternion.from_axis_angle(0.0, 0.0, 1.0, angle)
        
        half_angle = angle / 2.0
        expected_w = math.cos(half_angle)
        expected_z = math.sin(half_angle)
        
        assert abs(q.w - expected_w) < 1e-6
        assert abs(q.x) < 1e-6
        assert abs(q.y) < 1e-6
        assert abs(q.z - expected_z) < 1e-6

    def test_normalize(self):
        """Test quaternion normalization"""
        q = Quaternion(2.0, 0.0, 0.0, 0.0)
        normalized = q.normalize()
        
        norm = math.sqrt(normalized.w**2 + normalized.x**2 + normalized.y**2 + normalized.z**2)
        assert abs(norm - 1.0) < 1e-6

    def test_multiply(self):
        """Test quaternion multiplication"""
        q1 = Quaternion.identity()
        q2 = Quaternion(1.0, 0.0, 0.0, 0.0)
        
        result = q1.multiply(q2)
        assert abs(result.w - 1.0) < 1e-6
        assert abs(result.x) < 1e-6
        assert abs(result.y) < 1e-6
        assert abs(result.z) < 1e-6

    def test_rotate_point_no_rotation(self):
        """Test point rotation with identity quaternion (no rotation)"""
        q = Quaternion.identity()
        x, y, z = q.rotate_point(1.0, 0.0, 0.0)
        
        assert abs(x - 1.0) < 1e-6
        assert abs(y) < 1e-6
        assert abs(z) < 1e-6

    def test_rotate_point_90_degrees_z(self):
        """Test rotating a point 90 degrees around Z axis"""
        angle = math.pi / 2.0
        q = Quaternion.from_axis_angle(0.0, 0.0, 1.0, angle)
        
        # Rotate point (1, 0, 0) should give approximately (0, 1, 0)
        x, y, z = q.rotate_point(1.0, 0.0, 0.0)
        
        assert abs(x) < 1e-6
        assert abs(y - 1.0) < 1e-6
        assert abs(z) < 1e-6

    def test_repr(self):
        """Test string representation"""
        q = Quaternion(1.0, 2.0, 3.0, 4.0)
        repr_str = repr(q)
        assert "Quaternion" in repr_str
        assert "1.0" in repr_str
        assert "2.0" in repr_str


class TestTransform:
    """Tests for the Transform class"""

    def test_default_constructor(self):
        """Test default transform construction"""
        t = Transform()
        assert t.position_x == 0.0
        assert t.position_y == 0.0
        assert t.position_z == 0.0
        assert t.scale_x == 1.0
        assert t.scale_y == 1.0

    def test_set_position(self):
        """Test setting position"""
        t = Transform()
        t.set_position(5.0, 10.0, 15.0)
        
        assert t.position_x == 5.0
        assert t.position_y == 10.0
        assert t.position_z == 15.0

    def test_set_scale(self):
        """Test setting scale"""
        t = Transform()
        t.set_scale(2.0, 3.0)
        
        assert t.scale_x == 2.0
        assert t.scale_y == 3.0

    def test_transform_point_no_transform(self):
        """Test transforming point with no transformation applied"""
        t = Transform()
        x, y, z = t.transform_point(1.0, 2.0)
        
        assert abs(x - 1.0) < 1e-6
        assert abs(y - 2.0) < 1e-6
        assert abs(z) < 1e-6

    def test_transform_point_translation_only(self):
        """Test transforming point with translation only"""
        t = Transform()
        t.set_position(10.0, 20.0, 0.0)
        
        x, y, z = t.transform_point(1.0, 2.0)
        
        assert abs(x - 11.0) < 1e-6
        assert abs(y - 22.0) < 1e-6
        assert abs(z) < 1e-6

    def test_transform_point_scale_only(self):
        """Test transforming point with scale only"""
        t = Transform()
        t.set_scale(2.0, 3.0)
        
        x, y, z = t.transform_point(1.0, 2.0)
        
        assert abs(x - 2.0) < 1e-6
        assert abs(y - 6.0) < 1e-6
        assert abs(z) < 1e-6

    def test_transform_point_rotation_only(self):
        """Test transforming point with 90 degree rotation around Z"""
        t = Transform()
        angle = math.pi / 2.0
        t.set_rotation_axis_angle(0.0, 0.0, 1.0, angle)
        
        # Point (1, 0) rotated 90 degrees should be (0, 1)
        x, y, z = t.transform_point(1.0, 0.0)
        
        assert abs(x) < 1e-6
        assert abs(y - 1.0) < 1e-6
        assert abs(z) < 1e-6

    def test_transform_point_combined(self):
        """Test transforming point with scale, rotation, and translation"""
        t = Transform()
        t.set_scale(2.0, 2.0)
        angle = math.pi / 2.0
        t.set_rotation_axis_angle(0.0, 0.0, 1.0, angle)
        t.set_position(10.0, 20.0, 5.0)
        
        # Point (1, 0): scale to (2, 0), rotate 90 deg to (0, 2), translate to (10, 22, 5)
        x, y, z = t.transform_point(1.0, 0.0)
        
        assert abs(x - 10.0) < 1e-6
        assert abs(y - 22.0) < 1e-6
        assert abs(z - 5.0) < 1e-6

    def test_rotate_point(self):
        """Test rotate_point method directly"""
        t = Transform()
        angle = math.pi / 2.0
        t.set_rotation_axis_angle(0.0, 0.0, 1.0, angle)
        
        x, y, z = t.rotate_point(1.0, 0.0, 0.0)
        
        assert abs(x) < 1e-6
        assert abs(y - 1.0) < 1e-6
        assert abs(z) < 1e-6

    def test_repr(self):
        """Test string representation"""
        t = Transform()
        repr_str = repr(t)
        assert "Transform" in repr_str
        assert "pos=" in repr_str


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
