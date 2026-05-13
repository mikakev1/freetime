use pyo3::prelude::*;

/// Quaternion structure for 3D rotations
#[pyclass]
#[derive(Clone)]
pub struct Quaternion {
    #[pyo3(get, set)]
    pub w: f64,
    #[pyo3(get, set)]
    pub x: f64,
    #[pyo3(get, set)]
    pub y: f64,
    #[pyo3(get, set)]
    pub z: f64,
}

#[pymethods]
impl Quaternion {
    #[new]
    fn new(w: f64, x: f64, y: f64, z: f64) -> Self {
        Quaternion { w, x, y, z }
    }

    /// Create identity quaternion
    #[staticmethod]
    fn identity() -> Self {
        Quaternion { w: 1.0, x: 0.0, y: 0.0, z: 0.0 }
    }

    /// Create quaternion from axis-angle representation
    #[staticmethod]
    fn from_axis_angle(axis_x: f64, axis_y: f64, axis_z: f64, angle_rad: f64) -> Self {
        let half_angle = angle_rad / 2.0;
        let sin_half = half_angle.sin();
        let cos_half = half_angle.cos();
        
        Quaternion {
            w: cos_half,
            x: axis_x * sin_half,
            y: axis_y * sin_half,
            z: axis_z * sin_half,
        }
    }

    /// Multiply two quaternions
    fn multiply(&self, other: &Quaternion) -> Quaternion {
        Quaternion {
            w: self.w * other.w - self.x * other.x - self.y * other.y - self.z * other.z,
            x: self.w * other.x + self.x * other.w + self.y * other.z - self.z * other.y,
            y: self.w * other.y - self.x * other.z + self.y * other.w + self.z * other.x,
            z: self.w * other.z + self.x * other.y - self.y * other.x + self.z * other.w,
        }
    }

    /// Normalize the quaternion
    fn normalize(&self) -> Quaternion {
        let norm = (self.w * self.w + self.x * self.x + self.y * self.y + self.z * self.z).sqrt();
        if norm > 0.0 {
            Quaternion {
                w: self.w / norm,
                x: self.x / norm,
                y: self.y / norm,
                z: self.z / norm,
            }
        } else {
            self.clone()
        }
    }

    /// Rotate a 3D point using this quaternion
    fn rotate_point(&self, x: f64, y: f64, z: f64) -> (f64, f64, f64) {
        let q = self.normalize();
        
        // Pure quaternion representing the point
        let p = Quaternion { w: 0.0, x, y, z };
        
        // Conjugate of q
        let q_conj = Quaternion { w: q.w, x: -q.x, y: -q.y, z: -q.z };
        
        // q * p * q_conj
        let temp = q.multiply(&p);
        let result = temp.multiply(&q_conj);
        
        (result.x, result.y, result.z)
    }

    fn __repr__(&self) -> String {
        format!("Quaternion(w={}, x={}, y={}, z={})", self.w, self.x, self.y, self.z)
    }
}

/// Transform structure for 2D sprites with 3D rotation capabilities
#[pyclass]
pub struct Transform {
    #[pyo3(get, set)]
    pub position_x: f64,
    #[pyo3(get, set)]
    pub position_y: f64,
    #[pyo3(get, set)]
    pub position_z: f64,
    #[pyo3(get, set)]
    pub scale_x: f64,
    #[pyo3(get, set)]
    pub scale_y: f64,
    #[pyo3(get, set)]
    pub rotation: Quaternion,
}

#[pymethods]
impl Transform {
    #[new]
    fn new() -> Self {
        Transform {
            position_x: 0.0,
            position_y: 0.0,
            position_z: 0.0,
            scale_x: 1.0,
            scale_y: 1.0,
            rotation: Quaternion::identity(),
        }
    }

    /// Set position
    fn set_position(&mut self, x: f64, y: f64, z: f64) {
        self.position_x = x;
        self.position_y = y;
        self.position_z = z;
    }

    /// Set scale
    fn set_scale(&mut self, sx: f64, sy: f64) {
        self.scale_x = sx;
        self.scale_y = sy;
    }

    /// Set rotation from axis-angle
    fn set_rotation_axis_angle(&mut self, axis_x: f64, axis_y: f64, axis_z: f64, angle_rad: f64) {
        self.rotation = Quaternion::from_axis_angle(axis_x, axis_y, axis_z, angle_rad);
    }

    /// Apply rotation to a point
    fn rotate_point(&self, x: f64, y: f64, z: f64) -> (f64, f64, f64) {
        self.rotation.rotate_point(x, y, z)
    }

    /// Transform a 2D point (applies scale, rotation, then translation)
    fn transform_point(&self, x: f64, y: f64) -> (f64, f64, f64) {
        // Apply scale
        let scaled_x = x * self.scale_x;
        let scaled_y = y * self.scale_y;
        
        // Apply rotation
        let (rot_x, rot_y, rot_z) = self.rotation.rotate_point(scaled_x, scaled_y, 0.0);
        
        // Apply translation
        (rot_x + self.position_x, rot_y + self.position_y, rot_z + self.position_z)
    }

    fn __repr__(&self) -> String {
        format!(
            "Transform(pos=({}, {}, {}), scale=({}, {}), rotation={})",
            self.position_x, self.position_y, self.position_z,
            self.scale_x, self.scale_y, self.rotation.__repr__()
        )
    }
}

/// Python module definition
#[pymodule]
fn sprite_transforms(_py: Python, m: &PyModule) -> PyResult<()> {
    m.add_class::<Quaternion>()?;
    m.add_class::<Transform>()?;
    Ok(())
}
