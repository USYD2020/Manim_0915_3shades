from manim import *
import numpy as np


class SquareAreaRegionsTest(Scene):
    """Test scene to identify all regions formed by the geometric construction"""
    
    def construct(self):
        # Set background to black
        self.camera.background_color = BLACK
        
        # Create the basic geometry
        self.create_geometry()
        
        # Number all possible regions
        self.number_regions()
        
        # Wait to show numbered regions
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

    def number_regions(self):
        """Number all distinct regions formed by the lines and arcs"""
        # The geometry divides the square into several regions
        # Let's identify and number them
        
        regions = []
        labels = []
        
        # Region 1: Top-left corner (above diagonal, left of quarter circle arc)
        # This is the curved triangle in top-left
        region1_pos = self.square.get_corner(UL) + DR * 0.5
        label1 = Text("1", font_size=24, color=YELLOW)
        label1.move_to(region1_pos)
        regions.append(label1)
        
        # Region 2: Top-right corner (above diagonal, outside arcs)
        region2_pos = self.square.get_corner(UR) + DL * 0.3
        label2 = Text("2", font_size=24, color=YELLOW)
        label2.move_to(region2_pos)
        regions.append(label2)
        
        # Region 3: Bottom-left (below diagonal, inside quarter circle)
        region3_pos = self.square.get_corner(DL) + UR * 0.5
        label3 = Text("3", font_size=24, color=YELLOW)
        label3.move_to(region3_pos)
        regions.append(label3)
        
        # Region 4: Bottom-right lens (below diagonal, inside semicircle)
        region4_pos = self.square.get_corner(DR) + UL * 0.3 + LEFT * 0.2
        label4 = Text("4", font_size=24, color=YELLOW)
        label4.move_to(region4_pos)
        regions.append(label4)
        
        # Region 5: Bottom-right corner (below diagonal, outside both arcs)
        region5_pos = self.square.get_corner(DR) + UL * 0.2
        label5 = Text("5", font_size=24, color=YELLOW)
        label5.move_to(region5_pos)
        regions.append(label5)
        
        # Region 6: Middle area (if any) between arcs
        # Check if there's a region between quarter circle and semicircle
        region6_pos = ORIGIN + DOWN * 0.5 + LEFT * 0.5
        label6 = Text("6", font_size=24, color=YELLOW)
        label6.move_to(region6_pos)
        regions.append(label6)
        
        # Show all labels
        self.play(*[FadeIn(label) for label in regions])
        self.wait(2)
        
        # Add instruction text
        instruction = Text(
            "Which regions should be shaded blue? (A, B, C)",
            font_size=20,
            color=WHITE
        )
        instruction.move_to(UP * 3)
        self.play(FadeIn(instruction))
        
        # Based on the image:
        # Region A (top-left curved triangle) = Region 1
        # Region B (bottom-left under quarter circle) = Region 3  
        # Region C (bottom-right lens) = Region 4
        
        highlight_text = Text(
            "Expected: A=1, B=3, C=4",
            font_size=18,
            color=GREEN
        )
        highlight_text.move_to(DOWN * 3)
        self.play(FadeIn(highlight_text))