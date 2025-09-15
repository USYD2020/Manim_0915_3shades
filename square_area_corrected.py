from manim import *
import numpy as np


class SquareAreaCorrected(Scene):
    def construct(self):
        # Set background to black
        self.camera.background_color = BLACK
        
        # Phase 1-11: Complete animation sequence
        self.create_initial_square()
        self.draw_first_diagonal()
        self.show_square_text()
        self.draw_quarter_circle()
        self.draw_semicircle()
        self.complete_diagonal()
        self.add_labels_and_shading()
        self.add_second_diagonal()
        self.transformation_sequence()
        self.final_triangle_formation()
        self.show_conclusion()

    def create_initial_square(self):
        """Phase 1: Create the initial 10x10 square"""
        self.square = Square(side_length=4, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        self.play(Create(self.square))
        self.wait(0.5)

    def draw_first_diagonal(self):
        """Phase 2: Draw diagonal from top-left to bottom-right"""
        diagonal_start = self.square.get_corner(UL)
        diagonal_end = self.square.get_corner(DR)
        self.first_diagonal = Line(diagonal_start, diagonal_end, stroke_color=WHITE, stroke_width=2)
        
        self.play(Create(self.first_diagonal))
        self.wait(1)

    def show_square_text(self):
        """Phase 3: Show Chinese text '正方形' (Square)"""
        square_text = Text("正方形", font_size=48, color=WHITE)
        square_text.move_to(ORIGIN)
        
        self.play(FadeIn(square_text))
        self.wait(2)
        self.play(FadeOut(square_text))
        self.wait(0.5)

    def draw_quarter_circle(self):
        """Phase 4: Draw quarter circle from bottom-left corner"""
        bottom_left = self.square.get_corner(DL)
        
        # Quarter circle arc from bottom-left corner (0 to π/2)
        self.quarter_arc = Arc(
            radius=2,  # Half the square side length for 10x10 square
            start_angle=0,
            angle=PI/2,
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(bottom_left)
        
        self.play(Create(self.quarter_arc))
        self.wait(0.5)
        
        # Add yellow dot at bottom-right corner
        self.yellow_dot = Dot(self.square.get_corner(DR), color=YELLOW, radius=0.08)
        self.play(FadeIn(self.yellow_dot))
        self.wait(1)

    def draw_semicircle(self):
        """Phase 5: Draw semicircle from top-right corner"""
        top_right = self.square.get_corner(UR)
        
        # Semicircle from top-right corner (π to 2π, but we want the left half)
        self.semicircle = Arc(
            radius=2,
            start_angle=PI,
            angle=PI,  # Full semicircle
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(top_right)
        
        self.play(Create(self.semicircle))
        self.wait(1)

    def complete_diagonal(self):
        """Phase 6: Complete the diagonal (already drawn, so just emphasize)"""
        # The diagonal is already there, just emphasize it
        self.play(self.first_diagonal.animate.set_stroke(width=4))
        self.wait(0.5)
        self.play(self.first_diagonal.animate.set_stroke(width=2))

    def add_labels_and_shading(self):
        """Phase 7: Add dimension labels and shade the three regions"""
        # Add dimension labels
        bottom_label = Text("10", font_size=36, color=WHITE)
        bottom_label.next_to(self.square, DOWN, buff=0.3)
        
        right_label = Text("10", font_size=36, color=WHITE)
        right_label.next_to(self.square, RIGHT, buff=0.3)
        
        self.play(FadeIn(bottom_label), FadeIn(right_label))
        self.wait(0.5)
        
        # Create the three blue regions
        # Region 1: Top-left triangular segment
        region1_points = [
            self.square.get_corner(UL),
            self.square.get_corner(UL) + RIGHT * 2,
            self.square.get_corner(UL) + DOWN * 2,
            self.square.get_corner(UL)
        ]
        
        # Region 2: Bottom-right triangular segment  
        region2_points = [
            self.square.get_corner(DR),
            self.square.get_corner(DR) + LEFT * 2,
            self.square.get_corner(DR) + UP * 2,
            self.square.get_corner(DR)
        ]
        
        # Region 3: Lens shape in the middle (approximation)
        region3_points = [
            ORIGIN + LEFT * 0.5 + UP * 0.5,
            ORIGIN + RIGHT * 0.5 + UP * 0.5,
            ORIGIN + RIGHT * 0.5 + DOWN * 0.5,
            ORIGIN + LEFT * 0.5 + DOWN * 0.5
        ]
        
        self.blue_region1 = Polygon(*region1_points, fill_color=BLUE, fill_opacity=0.7, stroke_width=0)
        self.blue_region2 = Polygon(*region2_points, fill_color=BLUE, fill_opacity=0.7, stroke_width=0)
        self.blue_region3 = Polygon(*region3_points, fill_color=BLUE, fill_opacity=0.7, stroke_width=0)
        
        self.play(
            FadeIn(self.blue_region1),
            FadeIn(self.blue_region2),
            FadeIn(self.blue_region3)
        )
        self.wait(0.5)
        
        # Question text
        question_text = Text("面积(?)= ?", font_size=32, color=WHITE)
        question_text.move_to(DOWN * 3)
        self.play(FadeIn(question_text))
        self.wait(2)
        
        # Store for later use
        self.labels = VGroup(bottom_label, right_label)
        self.question_text = question_text

    def add_second_diagonal(self):
        """Phase 8: Add attention text and dotted diagonal"""
        # Attention text
        attention_text = Text("注意看的眼睛👀", font_size=32, color=WHITE)
        attention_text.move_to(UP * 3)
        
        self.play(FadeIn(attention_text))
        self.wait(1)
        
        # Add dashed diagonal from top-right to bottom-left
        diagonal2_start = self.square.get_corner(UR)
        diagonal2_end = self.square.get_corner(DL)
        self.second_diagonal = DashedLine(
            diagonal2_start, 
            diagonal2_end, 
            stroke_color=WHITE, 
            stroke_width=2
        )
        
        self.play(Create(self.second_diagonal))
        self.wait(1)
        
        self.attention_text = attention_text

    def transformation_sequence(self):
        """Phase 9: Show transformation sequence with color changes and rotation"""
        # Color bottom-right region white/lighter
        white_region = self.blue_region3.copy().set_fill(WHITE, opacity=0.8)
        
        self.play(Transform(self.blue_region3, white_region))
        self.wait(0.5)
        
        # Move/rotate this region to show combination
        # Simulate rotation by moving to another position
        moved_region = white_region.copy().shift(LEFT * 1 + UP * 1)
        self.play(Transform(white_region, moved_region))
        self.wait(0.5)
        
        # Color it back to blue
        blue_again = moved_region.copy().set_fill(BLUE, opacity=0.7)
        self.play(Transform(moved_region, blue_again))
        self.wait(1)
        
        # Show that regions combine
        hint_text = Text("拼展思维，中藏玄机孩子有有呢", font_size=28, color=WHITE)
        hint_text.move_to(UP * 2.5)
        
        self.play(Transform(self.attention_text, hint_text))
        self.wait(2)

    def final_triangle_formation(self):
        """Phase 10: Show final triangle formation and blinking"""
        # Create a triangle representing 1/4 of the square
        triangle_points = [
            self.square.get_corner(UL),
            self.square.get_corner(UR),
            self.square.get_corner(DL)
        ]
        
        final_triangle = Polygon(
            *triangle_points,
            fill_color=BLUE,
            fill_opacity=0.8,
            stroke_color=WHITE,
            stroke_width=2
        )
        
        # Transform all blue regions into the triangle
        self.play(
            Transform(self.blue_region1, final_triangle.copy().shift(LEFT * 2)),
            Transform(self.blue_region2, final_triangle.copy().shift(RIGHT * 2)),
            Transform(self.blue_region3, final_triangle)
        )
        self.wait(1)
        
        # Combine all into one triangle
        combined_triangle = final_triangle.copy().move_to(ORIGIN + RIGHT * 3)
        self.play(
            Transform(self.blue_region1, combined_triangle),
            Transform(self.blue_region2, combined_triangle),
            Transform(self.blue_region3, combined_triangle)
        )
        self.wait(0.5)
        
        # Blinking effect to emphasize the area
        for _ in range(3):
            self.play(combined_triangle.animate.set_fill(opacity=0.3), run_time=0.3)
            self.play(combined_triangle.animate.set_fill(opacity=0.8), run_time=0.3)
        
        # Show area calculation
        area_text = Text("面积 = 1/4 × 10² = 25", font_size=32, color=WHITE)
        area_text.move_to(DOWN * 2.5)
        self.play(Transform(self.question_text, area_text))
        self.wait(2)

    def show_conclusion(self):
        """Phase 11: Show final conclusion message"""
        # Clear most elements
        self.play(
            FadeOut(self.square),
            FadeOut(self.quarter_arc),
            FadeOut(self.semicircle),
            FadeOut(self.first_diagonal),
            FadeOut(self.second_diagonal),
            FadeOut(self.yellow_dot),
            FadeOut(self.labels),
            FadeOut(self.attention_text),
            FadeOut(self.blue_region1),
            FadeOut(self.blue_region2),
            FadeOut(self.blue_region3),
            FadeOut(self.question_text)
        )
        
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