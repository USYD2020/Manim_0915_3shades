from manim import *
import numpy as np


class SquareAreaFinal(Scene):
    def construct(self):
        # Set background to black
        self.camera.background_color = BLACK
        
        # Execute the complete animation sequence
        self.setup_basic_geometry()
        self.show_square_text()
        self.create_initial_shading()
        self.add_dotted_diagonal()
        self.perform_transformation_sequence()
        self.show_final_triangle()
        self.show_conclusion()

    def setup_basic_geometry(self):
        """Create square, quarter circle from bottom-left, semicircle from top-right"""
        # Create 10x10 square (scaled to 4 units for display)
        self.square = Square(side_length=4, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        
        # Quarter circle with center at bottom-left corner
        bottom_left = self.square.get_corner(DL)
        self.quarter_circle = Arc(
            radius=2,  # Half side length for proper scaling
            start_angle=0,
            angle=PI/2,
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(bottom_left)
        
        # Semicircle with center at top-right corner
        top_right = self.square.get_corner(UR)
        self.semicircle = Arc(
            radius=2,
            start_angle=PI,
            angle=PI,
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(top_right)
        
        # Solid diagonal from top-left to bottom-right
        self.main_diagonal = Line(
            self.square.get_corner(UL), 
            self.square.get_corner(DR), 
            stroke_color=WHITE, 
            stroke_width=3
        )
        
        # Animate creation
        self.play(Create(self.square))
        self.wait(0.5)
        self.play(Create(self.quarter_circle))
        self.wait(0.5)
        self.play(Create(self.semicircle))
        self.wait(0.5)
        self.play(Create(self.main_diagonal))
        self.wait(1)

    def show_square_text(self):
        """Show the Chinese text '正方形' (Square)"""
        square_text = Text("正方形", font_size=48, color=WHITE)
        square_text.move_to(ORIGIN)
        
        self.play(FadeIn(square_text))
        self.wait(2)
        self.play(FadeOut(square_text))
        self.wait(0.5)

    def create_initial_shading(self):
        """Create the three blue regions as shown in Image 1"""
        # Add dimension labels first
        bottom_label = Text("10", font_size=36, color=WHITE)
        bottom_label.next_to(self.square, DOWN, buff=0.3)
        
        right_label = Text("10", font_size=36, color=WHITE)
        right_label.next_to(self.square, RIGHT, buff=0.3)
        
        self.play(FadeIn(bottom_label), FadeIn(right_label))
        self.wait(0.5)
        
        # Create the three blue regions with precise geometry
        # Region 1: Top-left region (bounded by square edges and semicircle from top-right)
        region1_vertices = []
        # Add vertices for the curved region between square edge and semicircle
        for t in np.linspace(0, PI/2, 30):
            x = self.square.get_corner(UR)[0] + 2 * np.cos(t + PI)
            y = self.square.get_corner(UR)[1] + 2 * np.sin(t + PI)
            # Only include points inside the square
            if x >= self.square.get_corner(UL)[0] and y <= self.square.get_corner(UR)[1]:
                region1_vertices.append([x, y, 0])
        
        # Add square corner vertices to close the shape
        region1_vertices.extend([
            self.square.get_corner(UL),
            self.square.get_corner(UR),
            [self.square.get_corner(UR)[0], self.square.get_center()[1], 0]  # Mid point
        ])
        
        self.blue_region1 = Polygon(
            *region1_vertices,
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        # Region 2: Bottom-left region (bounded by square edges and quarter circle)
        region2_vertices = []
        for t in np.linspace(0, PI/2, 30):
            x = self.square.get_corner(DL)[0] + 2 * np.cos(t)
            y = self.square.get_corner(DL)[1] + 2 * np.sin(t)
            if x <= self.square.get_corner(DR)[0] and y >= self.square.get_corner(DL)[1]:
                region2_vertices.append([x, y, 0])
        
        region2_vertices.extend([
            self.square.get_corner(DL),
            [self.square.get_center()[0], self.square.get_corner(DL)[1], 0],  # Mid point
            self.square.get_center()
        ])
        
        self.blue_region2 = Polygon(
            *region2_vertices,
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        # Region 3: Bottom-right lens shape (intersection of both arcs)
        # This is the lens-shaped region between the two arcs
        lens_vertices = []
        # Arc from quarter circle
        for t in np.linspace(PI/4, PI/2, 15):
            x = self.square.get_corner(DL)[0] + 2 * np.cos(t)
            y = self.square.get_corner(DL)[1] + 2 * np.sin(t)
            lens_vertices.append([x, y, 0])
        
        # Arc from semicircle
        for t in np.linspace(5*PI/4, 3*PI/2, 15):
            x = self.square.get_corner(UR)[0] + 2 * np.cos(t)
            y = self.square.get_corner(UR)[1] + 2 * np.sin(t)
            lens_vertices.append([x, y, 0])
        
        self.blue_region3 = Polygon(
            *lens_vertices,
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        # Animate the shading
        self.play(
            FadeIn(self.blue_region1),
            FadeIn(self.blue_region2),
            FadeIn(self.blue_region3)
        )
        self.wait(1)
        
        # Add question
        question_text = Text("面积(?)= ?", font_size=32, color=WHITE)
        question_text.move_to(DOWN * 3)
        self.play(FadeIn(question_text))
        self.wait(2)
        
        # Store for later use
        self.labels = VGroup(bottom_label, right_label)
        self.question_text = question_text

    def add_dotted_diagonal(self):
        """Add the dotted diagonal from top-right to bottom-left (Image 2)"""
        attention_text = Text("注意看的眼睛👀", font_size=32, color=WHITE)
        attention_text.move_to(UP * 3)
        
        self.play(FadeIn(attention_text))
        self.wait(1)
        
        # Add dotted diagonal
        self.dotted_diagonal = DashedLine(
            self.square.get_corner(UR),
            self.square.get_corner(DL),
            stroke_color=WHITE,
            stroke_width=2
        )
        
        self.play(Create(self.dotted_diagonal))
        self.wait(1)
        
        self.attention_text = attention_text

    def perform_transformation_sequence(self):
        """Perform the exact transformation sequence from Images 3-4"""
        # Step 1: Turn bottom-right lens region white (Image 3)
        white_region3 = self.blue_region3.copy().set_fill(WHITE, opacity=0.8)
        self.play(Transform(self.blue_region3, white_region3))
        self.wait(1)
        
        # Step 2: Rotate the white region 180° around center
        center_dot = Dot(self.square.get_center(), color=YELLOW, radius=0.08)
        self.play(FadeIn(center_dot))
        
        # Perform 180° rotation around center
        rotated_region = white_region3.copy().rotate(PI, about_point=self.square.get_center())
        self.play(
            Transform(white_region3, rotated_region),
            run_time=2
        )
        self.wait(1)
        
        # Step 3: Color it back to blue and show combination (Image 4)
        blue_rotated = rotated_region.copy().set_fill(BLUE, opacity=0.7)
        self.play(Transform(rotated_region, blue_rotated))
        self.wait(0.5)
        
        # Step 4: Blink the two combined regions together
        combined_regions = VGroup(self.blue_region1, blue_rotated)
        for _ in range(3):
            self.play(combined_regions.animate.set_fill(opacity=0.3), run_time=0.3)
            self.play(combined_regions.animate.set_fill(opacity=0.8), run_time=0.3)
        
        self.wait(1)
        
        # Store the rotated region
        self.blue_region3_rotated = blue_rotated
        self.center_dot = center_dot

    def show_final_triangle(self):
        """Show the final triangle formation (Image 5)"""
        # Create a triangle that represents 1/4 of the square
        triangle_vertices = [
            self.square.get_corner(UL),
            self.square.get_corner(UR),
            self.square.get_corner(DL)
        ]
        
        final_triangle = Polygon(
            *triangle_vertices,
            fill_color=BLUE,
            fill_opacity=0.8,
            stroke_color=WHITE,
            stroke_width=2
        )
        
        # Transform all three regions into the triangle
        self.play(
            Transform(self.blue_region1, final_triangle.copy()),
            Transform(self.blue_region2, final_triangle.copy()),
            Transform(self.blue_region3_rotated, final_triangle.copy()),
            run_time=2
        )
        self.wait(1)
        
        # Blink the final triangle to emphasize the area
        triangle_group = VGroup(self.blue_region1, self.blue_region2, self.blue_region3_rotated)
        for _ in range(4):
            self.play(triangle_group.animate.set_fill(opacity=0.3), run_time=0.4)
            self.play(triangle_group.animate.set_fill(opacity=0.9), run_time=0.4)
        
        # Show area calculation
        explanation_text = Text("拼展思维，中藏玄机了有有呢", font_size=28, color=WHITE)
        explanation_text.move_to(UP * 2.5)
        
        self.play(Transform(self.attention_text, explanation_text))
        self.wait(1)
        
        area_calculation = Text("面积 = 1/4 × 10² = 25", font_size=32, color=WHITE)
        area_calculation.move_to(DOWN * 2.5)
        
        self.play(Transform(self.question_text, area_calculation))
        self.wait(3)

    def show_conclusion(self):
        """Show the final conclusion message"""
        # Clear all elements
        elements_to_clear = [
            self.square, self.quarter_circle, self.semicircle, 
            self.main_diagonal, self.dotted_diagonal,
            self.blue_region1, self.blue_region2, self.blue_region3_rotated,
            self.labels, self.attention_text, self.question_text,
            self.center_dot
        ]
        
        self.play(*[FadeOut(elem) for elem in elements_to_clear])
        
        # Final message
        final_message = VGroup(
            Text("关注我", font_size=36, color=WHITE),
            Text("❤️", font_size=40, color=RED),
            Text("每天进步一点点", font_size=32, color=WHITE)
        ).arrange(DOWN, buff=0.3)
        final_message.move_to(ORIGIN)
        
        self.play(FadeIn(final_message))
        self.wait(3)
        
        self.play(FadeOut(final_message))
        self.wait(1)