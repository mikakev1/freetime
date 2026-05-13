"""
Sprite2D class that uses Rust bindings for transformations.
This module provides a Python interface for 2D sprites with 
transformations powered by quaternion-based Rust code.
"""

from sprite_transforms import Quaternion, Transform


class Sprite2D:
    """
    A 2D sprite class that uses Rust bindings for spatial transformations.
    
    The transformation system uses quaternions internally (via Rust binding)
    to handle rotations, which avoids gimbal lock and provides smooth interpolation.
    
    Attributes:
        name (str): Name identifier for the sprite
        width (float): Width of the sprite
        height (float): Height of the sprite
        transform (Transform): Rust-backed transform object
    """
    
    def __init__(self, name: str = "sprite", width: float = 1.0, height: float = 1.0):
        """
        Initialize a new Sprite2D instance.
        
        Args:
            name: Identifier name for the sprite
            width: Width of the sprite in world units
            height: Height of the sprite in world units
        """
        self.name = name
        self.width = width
        self.height = height
        self.transform = Transform()
    
    def set_position(self, x: float, y: float, z: float = 0.0) -> None:
        """
        Set the position of the sprite in 3D space.
        
        Args:
            x: X coordinate
            y: Y coordinate
            z: Z coordinate (depth)
        """
        self.transform.set_position(x, y, z)
    
    def get_position(self) -> tuple:
        """
        Get the current position of the sprite.
        
        Returns:
            Tuple of (x, y, z) coordinates
        """
        return (self.transform.position_x, self.transform.position_y, self.transform.position_z)
    
    def set_scale(self, scale_x: float, scale_y: float) -> None:
        """
        Set the scale of the sprite.
        
        Args:
            scale_x: Scale factor along X axis
            scale_y: Scale factor along Y axis
        """
        self.transform.set_scale(scale_x, scale_y)
    
    def get_scale(self) -> tuple:
        """
        Get the current scale of the sprite.
        
        Returns:
            Tuple of (scale_x, scale_y)
        """
        return (self.transform.scale_x, self.transform.scale_y)
    
    def set_rotation(self, angle_rad: float, axis: tuple = (0.0, 0.0, 1.0)) -> None:
        """
        Set the rotation of the sprite using axis-angle representation.
        
        By default, rotates around the Z axis for 2D rotation.
        
        Args:
            angle_rad: Rotation angle in radians
            axis: Tuple of (x, y, z) defining the rotation axis
        """
        self.transform.set_rotation_axis_angle(axis[0], axis[1], axis[2], angle_rad)
    
    def rotate_point(self, x: float, y: float, z: float = 0.0) -> tuple:
        """
        Rotate a point using the sprite's current rotation.
        
        Args:
            x: X coordinate of the point
            y: Y coordinate of the point
            z: Z coordinate of the point
            
        Returns:
            Tuple of (x, y, z) rotated coordinates
        """
        return self.transform.rotate_point(x, y, z)
    
    def transform_point(self, x: float, y: float) -> tuple:
        """
        Transform a 2D point through the sprite's complete transformation.
        
        Applies scale, then rotation, then translation.
        
        Args:
            x: X coordinate of the point (in local space)
            y: Y coordinate of the point (in local space)
            
        Returns:
            Tuple of (x, y, z) in world space
        """
        return self.transform.transform_point(x, y)
    
    def get_corners(self) -> list:
        """
        Get the transformed corner positions of the sprite.
        
        Returns:
            List of 4 tuples representing the corners in world space:
            [(top_left), (top_right), (bottom_right), (bottom_left)]
        """
        half_w = self.width / 2.0
        half_h = self.height / 2.0
        
        # Local space corners
        corners_local = [
            (-half_w, half_h),   # top left
            (half_w, half_h),    # top right
            (half_w, -half_h),   # bottom right
            (-half_w, -half_h),  # bottom left
        ]
        
        # Transform to world space
        corners_world = []
        for x, y in corners_local:
            transformed = self.transform_point(x, y)
            corners_world.append(transformed)
        
        return corners_world
    
    def __repr__(self) -> str:
        """Return string representation of the sprite."""
        pos = self.get_position()
        scale = self.get_scale()
        return (
            f"Sprite2D(name='{self.name}', size={self.width}x{self.height}, "
            f"pos=({pos[0]:.2f}, {pos[1]:.2f}, {pos[2]:.2f}), "
            f"scale=({scale[0]:.2f}, {scale[1]:.2f}))"
        )
