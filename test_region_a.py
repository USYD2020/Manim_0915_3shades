from manim import *
import numpy as np


class TestRegionA(Scene):
    """Test scene to draw ONLY Region A for verification"""
    
    def construct(self):
        # Set background to black
        self.camera.background_color = BLACK
        
        # Create the basic geometry
        self.create_geometry()
        
        # Draw only Region A
        self.draw_region_a()
        
        # Wait to show Region A
        self.wait(5)

    def create_geometry(self):
        """Create square, diagonal, quarter circle, and semicircle"""
        # Square
        self.square = Square(
            side_length=4,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        
        # Diagonal from top-left to bottom-right
        self.diagonal = Line(
            self.square.get_corner(UL),
            self.square.get_corner(DR),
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
            Create(self.diagonal),
            Create(self.quarter_circle),
            Create(self.semicircle),
            run_time=2
        )
        self.wait(1)

    def draw_region_a(self):
        """Draw Region A: Top-left area bounded by square's top edge, diagonal, and quarter circle"""
        
        # Region A is the area in the top-left that is:
        # - Below the top edge of the square
        # - Above the diagonal
        # - OUTSIDE the quarter circle (not inside it)
        
        square_size = 2  # Half of 4 (scaled square side)
        region_a_points = []
        
        # Quarter circle center is at (2, -2) in our coordinate system
        # Radius is 4
        
        # Start from top-left corner
        top_left = self.square.get_corner(UL)  # (-2, 2)
        region_a_points.append(top_left)
        
        # Move along the top edge to the top-right corner
        top_right = self.square.get_corner(UR)  # (2, 2)
        region_a_points.append(top_right)
        
        # Now we need to find where the quarter circle intersects the diagonal
        # Diagonal: y = -x
        # Quarter circle: (x - 2)^2 + (y + 2)^2 = 16
        # Substitute: (x - 2)^2 + (-x + 2)^2 = 16
        # 2(x - 2)^2 = 16
        # (x - 2)^2 = 8
        # x = 2 - 2√2 (for the intersection in the upper part)
        
        intersection_x = 2 - 2 * np.sqrt(2)
        intersection_y = -intersection_x
        intersection_point = [intersection_x, intersection_y, 0]
        
        # Now trace along the quarter circle from top-right down to the intersection
        # The quarter circle goes from angle PI/2 (top) to PI (left)
        # We need the portion that's in the top-left region (above diagonal)
        
        for t in np.linspace(PI/2, 3*PI/4, 30):
            x = 2 + 4 * np.cos(t)  # Center at (2, -2)
            y = -2 + 4 * np.sin(t)
            # Only include points that are above the diagonal (y > -x)
            if y >= -x - 0.01:  # Small tolerance
                region_a_points.append([x, y, 0])
            else:
                break
        
        # Add the intersection point
        region_a_points.append(intersection_point)
        
        # Close the region by going back to top-left along the diagonal
        region_a_points.append(top_left)
        
        # Create the polygon for Region A
        self.region_a = Polygon(
            *region_a_points,
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        # Animate Region A
        self.play(FadeIn(self.region_a))
        
        # Add label
        label = Text("Region A", font_size=24, color=YELLOW)
        label.move_to(self.square.get_corner(UL) + DR * 0.5)
        self.play(FadeIn(label))
        
        # Add description
        description = Text(
            "Top-left area bounded by square's top edge,\ndiagonal, and quarter circle (outside the arc)",
            font_size=16,
            color=WHITE
        )
        description.move_to(DOWN * 3)
        self.play(FadeIn(description))