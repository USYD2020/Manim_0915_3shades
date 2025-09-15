from manim import *
import numpy as np


class TestRegionB(Scene):
    """Test scene to draw ONLY Region B for verification"""
    
    def construct(self):
        # Set background to black
        self.camera.background_color = BLACK
        
        # Create the basic geometry
        self.create_geometry()
        
        # Draw only Region B
        self.draw_region_b()
        
        # Wait to show Region B
        self.wait(5)

    def create_geometry(self):
        """Create square, both diagonals, quarter circle, and semicircle"""
        # Square
        self.square = Square(
            side_length=4,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        
        # Diagonal 1: from top-left to bottom-right (solid)
        self.diagonal1 = Line(
            self.square.get_corner(UL),
            self.square.get_corner(DR),
            stroke_color=WHITE,
            stroke_width=2
        )
        
        # Diagonal 2: from top-right to bottom-left (dotted)
        self.diagonal2 = DashedLine(
            self.square.get_corner(UR),
            self.square.get_corner(DL),
            stroke_color=WHITE,
            stroke_width=2
        )
        
        # Quarter circle: center at bottom-right, radius 10 (scaled to 4)
        bottom_right = self.square.get_corner(DR)
        self.quarter_circle = Arc(
            radius=4,
            start_angle=PI/2,
            angle=PI/2,
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(bottom_right)
        
        # Semicircle: center at bottom midpoint, radius 5 (scaled to 2)
        bottom_midpoint = np.array([
            (self.square.get_corner(DL)[0] + self.square.get_corner(DR)[0]) / 2,
            self.square.get_corner(DL)[1],
            0
        ])
        self.semicircle = Arc(
            radius=2,
            start_angle=0,
            angle=PI,
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(bottom_midpoint)
        
        # Create all geometry
        self.play(
            Create(self.square),
            Create(self.diagonal1),
            Create(self.diagonal2),
            Create(self.quarter_circle),
            Create(self.semicircle),
            run_time=2
        )
        self.wait(1)

    def draw_region_b(self):
        """Draw Region B: Bottom-left area bounded by quarter circle and square's two diagonals"""
        
        # Region B is the area in the bottom-left that is:
        # - Bounded by the quarter circle arc
        # - Bounded by diagonal 1 (top-left to bottom-right)
        # - Bounded by diagonal 2 (top-right to bottom-left)
        # - This is the curved triangular area INSIDE the quarter circle in bottom-left quadrant
        
        square_size = 2  # Half of 4 (scaled square side)
        region_b_points = []
        
        # The two diagonals meet at the center (0, 0)
        center = [0, 0, 0]
        
        # Start from the center
        region_b_points.append(center)
        
        # Move along diagonal 1 (top-left to bottom-right) toward bottom-left
        # From center (0,0) toward bottom-left (-2, -2)
        # But we need to stop where the quarter circle intersects this path
        
        # The quarter circle has center at (2, -2) and radius 4
        # We're in the bottom-left quadrant, so we trace the arc
        
        # Find where diagonal 2 (from top-right to bottom-left) intersects the quarter circle
        # Diagonal 2: y = x (in the bottom-left quadrant, going from (0,0) to (-2,-2))
        # Quarter circle: (x - 2)^2 + (y + 2)^2 = 16
        # Substitute y = x: (x - 2)^2 + (x + 2)^2 = 16
        # x^2 - 4x + 4 + x^2 + 4x + 4 = 16
        # 2x^2 + 8 = 16
        # 2x^2 = 8
        # x^2 = 4
        # x = -2 (for bottom-left quadrant)
        
        # So diagonal 2 meets the quarter circle at (-2, -2), which is the bottom-left corner
        
        # Find where diagonal 1 (y = -x) intersects the quarter circle in bottom-left
        # We already know this: x = 2 - 2√2 ≈ -0.83
        intersection_x = 2 - 2 * np.sqrt(2)
        intersection_y = -intersection_x
        
        # Move along diagonal 1 from center to intersection
        region_b_points.append([intersection_x, intersection_y, 0])
        
        # Now trace along the quarter circle from this intersection to bottom-left corner
        # The quarter circle goes from angle PI/2 (top) to PI (left)
        # We need the portion in the bottom-left quadrant
        
        # Calculate the angle for our intersection point
        dx = intersection_x - 2  # Relative to circle center at (2, -2)
        dy = intersection_y + 2
        start_angle = np.arctan2(dy, dx)
        
        # Trace quarter circle from intersection to bottom-left corner
        for t in np.linspace(start_angle, PI, 30):
            x = 2 + 4 * np.cos(t)  # Center at (2, -2)
            y = -2 + 4 * np.sin(t)
            if x <= 0 and y <= 0:  # Stay in bottom-left quadrant
                region_b_points.append([x, y, 0])
        
        # Add bottom-left corner
        bottom_left = self.square.get_corner(DL)
        region_b_points.append(bottom_left)
        
        # Close back to center along diagonal 2 (from bottom-left to center)
        region_b_points.append(center)
        
        # Create the polygon for Region B
        self.region_b = Polygon(
            *region_b_points,
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        # Animate Region B
        self.play(FadeIn(self.region_b))
        
        # Add label
        label = Text("Region B", font_size=24, color=YELLOW)
        label.move_to(self.square.get_corner(DL) + UR * 0.5)
        self.play(FadeIn(label))
        
        # Add description
        description = Text(
            "Bottom-left area bounded by quarter circle\nand square's two diagonals",
            font_size=16,
            color=WHITE
        )
        description.move_to(DOWN * 3)
        self.play(FadeIn(description))