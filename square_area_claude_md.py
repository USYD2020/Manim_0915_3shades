from manim import *
import numpy as np


class SquareAreaClaudeMD(Scene):
    def construct(self):
        # Set background to black as shown in the image
        self.camera.background_color = BLACK
        
        # Follow CLAUDE.md steps exactly
        self.step1_create_square()
        self.step2_add_diagonal()
        self.step3_draw_arcs()
        self.step4_and_5_shade_regions()
        self.step6_add_rotation_reference()
        
        # Stop here for confirmation before proceeding
        self.wait(5)

    def step1_create_square(self):
        """Step 1: Create 10x10 square, show '正方形' text, add labels"""
        # 1. Draw a 10×10 square centered on screen
        self.square = Square(
            side_length=4,  # Scaled: 10 units = 4 display units
            stroke_color=WHITE, 
            stroke_width=3, 
            fill_opacity=0
        )
        
        self.play(Create(self.square))
        self.wait(0.5)
        
        # 2. Display text "正方形" above the square
        square_text = Text("正方形", font_size=48, color=WHITE)
        square_text.move_to(UP * 3)
        
        self.play(FadeIn(square_text))
        self.wait(2)
        self.play(FadeOut(square_text))
        
        # 3. Label bottom edge "10" and right edge "10"
        bottom_label = Text("10", font_size=36, color=WHITE)
        bottom_label.next_to(self.square, DOWN, buff=0.3)
        
        right_label = Text("10", font_size=36, color=WHITE)
        right_label.next_to(self.square, RIGHT, buff=0.3)
        
        self.play(FadeIn(bottom_label), FadeIn(right_label))
        self.wait(0.5)
        
        self.labels = VGroup(bottom_label, right_label)

    def step2_add_diagonal(self):
        """Step 2: Draw solid diagonal from top-left to bottom-right"""
        self.diagonal = Line(
            self.square.get_corner(UL),
            self.square.get_corner(DR),
            stroke_color=WHITE,
            stroke_width=2
        )
        
        self.play(Create(self.diagonal))
        self.wait(0.5)

    def step3_draw_arcs(self):
        """Step 3: Draw circular arcs with correct centers and radii"""
        # 1. Draw quarter circle arc: center at bottom-right corner, radius 10
        bottom_right = self.square.get_corner(DR)
        
        self.quarter_circle = Arc(
            radius=4,  # Radius 10 scaled to 4
            start_angle=PI/2,  # 90 degrees
            angle=PI/2,  # Sweep 90 degrees to 180
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(bottom_right)
        
        # 2. Draw semicircle arc: center at bottom midpoint, radius 5
        bottom_midpoint = np.array([
            (self.square.get_corner(DL)[0] + self.square.get_corner(DR)[0]) / 2,
            self.square.get_corner(DL)[1],
            0
        ])
        self.semicircle = Arc(
            radius=2,  # Radius 5 scaled to 2
            start_angle=0,
            angle=PI,  # Full semicircle
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(bottom_midpoint)
        
        # Animate arc creation
        self.play(Create(self.quarter_circle))
        self.wait(0.5)
        self.play(Create(self.semicircle))
        self.wait(1)

    def step4_and_5_shade_regions(self):
        """Steps 4-5: Identify and shade three target regions correctly"""
        # Based on the reference image and region test:
        # Region A: Top-left curved triangle (Region 1 in test)
        # Region B: Bottom-left under quarter circle (Region 3 in test)
        # Region C: Bottom-right lens (Region 4 in test)
        
        square_size = 2  # Half of 4 (scaled square side)
        
        # Region A: Top-left area between quarter circle arc and diagonal
        # This is the curved triangular region in the top-left
        region_a_points = []
        
        # Start from top-left corner
        region_a_points.append(self.square.get_corner(UL))
        
        # Trace along the quarter circle arc (from top toward left)
        # Quarter circle centered at bottom-right with radius 4
        for t in np.linspace(3*PI/4, PI, 20):
            x = square_size + 4 * np.cos(t)
            y = -square_size + 4 * np.sin(t)
            if x >= -square_size and x <= 0 and y >= 0 and y <= square_size:
                # Check if point is above diagonal (y > -x)
                if y >= -x:
                    region_a_points.append([x, y, 0])
        
        # Close along the diagonal
        region_a_points.append([0, 0, 0])  # Center point where diagonal crosses
        
        self.region_a = Polygon(
            *region_a_points,
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        # Region B: Bottom-left area bounded by quarter circle and diagonal
        region_b_points = []
        
        # Trace quarter circle arc in bottom-left quadrant
        for t in np.linspace(PI, PI/2, 30):
            x = square_size + 4 * np.cos(t)
            y = -square_size + 4 * np.sin(t)
            if x >= -square_size and x <= 0 and y >= -square_size and y <= 0:
                # Below diagonal (y <= -x)
                if y <= -x:
                    region_b_points.append([x, y, 0])
        
        # Add corner points
        region_b_points.append(self.square.get_corner(DL))
        
        self.region_b = Polygon(
            *region_b_points,
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        # Region C: Bottom-right lens between diagonal and semicircle
        region_c_points = []
        
        # Trace semicircle arc from right side
        for t in np.linspace(0, PI/3, 20):
            x = 0 + 2 * np.cos(t)
            y = -square_size + 2 * np.sin(t)
            if x >= 0 and x <= square_size and y >= -square_size:
                # Below diagonal
                if y <= -x:
                    region_c_points.append([x, y, 0])
        
        # Trace along diagonal
        for x_val in np.linspace(1, 0, 10):
            y_val = -x_val
            if y_val >= -square_size:
                region_c_points.append([x_val, y_val, 0])
        
        # Close back to semicircle base
        region_c_points.append([0, -square_size, 0])
        
        self.region_c = Polygon(
            *region_c_points,
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        # Step 5: Initial Color Display
        # 1. Color all three regions (A, B, C) blue simultaneously
        self.play(
            FadeIn(self.region_a),
            FadeIn(self.region_b),
            FadeIn(self.region_c),
            run_time=1.5
        )
        
        # 2. Display question with updated Chinese text
        question_text = Text("阴影面积 = ?", font_size=32, color=WHITE)
        question_text.move_to(DOWN * 3)
        
        self.play(FadeIn(question_text))
        
        # 3. Pause 1 second for viewer contemplation
        self.wait(1)
        
        self.question_text = question_text

    def step6_add_rotation_reference(self):
        """Step 6: Add rotation reference point and dotted diagonal (NO attention text)"""
        # 1. Draw dotted diagonal from top-right to bottom-left
        self.dotted_diagonal = DashedLine(
            self.square.get_corner(UR),
            self.square.get_corner(DL),
            stroke_color=WHITE,
            stroke_width=2
        )
        
        self.play(Create(self.dotted_diagonal))
        self.wait(0.5)
        
        # 2. Two diagonals divide square into 4 triangular sections (already visible)
        
        # 3. Add small yellow dot at square's CENTER as rotation center
        square_center = self.square.get_center()
        self.yellow_dot = Dot(square_center, color=YELLOW, radius=0.1)
        
        self.play(FadeIn(self.yellow_dot))
        self.wait(2)
        
        # NO attention text per user request