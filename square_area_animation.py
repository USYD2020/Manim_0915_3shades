from manim import *
import numpy as np


class SquareAreaAnimation(Scene):
    def construct(self):
        # Set background to black
        self.camera.background_color = BLACK
        
        # Phase 1: Initial Setup
        self.create_initial_setup()
        
        # Phase 2: Introduction
        self.show_square_text()
        
        # Phase 3: Arc Construction
        self.draw_quarter_circles()
        
        # Phase 4: Area Highlighting
        self.highlight_areas()
        
        # Phase 5: Visual Proof
        self.visual_proof()
        
        # Phase 6: Conclusion
        self.show_conclusion()

    def create_initial_setup(self):
        """Create the initial square with diagonal line and right angle marker"""
        # Create square with side length 4 (scaled for better display)
        self.square = Square(side_length=4, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        
        # Diagonal line from top-left to bottom-right
        diagonal_start = self.square.get_corner(UL)
        diagonal_end = self.square.get_corner(DR)
        self.diagonal = Line(diagonal_start, diagonal_end, stroke_color=WHITE, stroke_width=2)
        
        # Right angle marker at the diagonal
        right_angle_size = 0.3
        corner_point = diagonal_start + RIGHT * right_angle_size + DOWN * right_angle_size
        right_angle_lines = VGroup(
            Line(diagonal_start + RIGHT * right_angle_size, corner_point),
            Line(corner_point, diagonal_start + DOWN * right_angle_size)
        ).set_stroke(WHITE, 2)
        
        # Animate creation
        self.play(Create(self.square))
        self.wait(0.5)
        self.play(Create(self.diagonal))
        self.wait(0.5)
        self.play(Create(right_angle_lines))
        self.wait(1)
        
        # Remove diagonal and right angle marker for next phase
        self.play(FadeOut(self.diagonal), FadeOut(right_angle_lines))

    def show_square_text(self):
        """Show the Chinese text '正方形' (Square)"""
        square_text = Text("正方形", font_size=48, color=WHITE)
        square_text.move_to(ORIGIN)
        
        self.play(FadeIn(square_text))
        self.wait(2)
        self.play(FadeOut(square_text))
        self.wait(0.5)

    def draw_quarter_circles(self):
        """Draw the quarter circle arcs"""
        # Quarter circle from bottom-left corner
        bottom_left = self.square.get_corner(DL)
        arc1 = Arc(
            radius=2,  # Half the square side length
            start_angle=0,
            angle=PI/2,
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(bottom_left)
        
        # Quarter circle from top-right corner  
        top_right = self.square.get_corner(UR)
        arc2 = Arc(
            radius=2,
            start_angle=PI,
            angle=PI/2,
            stroke_color=WHITE,
            stroke_width=3
        ).move_arc_center_to(top_right)
        
        # Yellow dot at center
        center_dot = Dot(ORIGIN, color=YELLOW, radius=0.08)
        
        # Animate arcs
        self.play(Create(arc1))
        self.wait(0.5)
        self.play(Create(arc2))
        self.wait(0.5)
        self.play(FadeIn(center_dot))
        self.wait(1)
        
        # Store for later use
        self.arc1 = arc1
        self.arc2 = arc2
        self.center_dot = center_dot

    def highlight_areas(self):
        """Highlight the blue areas and add labels"""
        # Create the lens-shaped regions
        # Region 1: top-left lens
        region1_points = []
        for t in np.linspace(0, PI/2, 50):
            # Points on arc1
            x1 = self.square.get_corner(DL)[0] + 2 * np.cos(t)
            y1 = self.square.get_corner(DL)[1] + 2 * np.sin(t)
            region1_points.append([x1, y1, 0])
        
        for t in np.linspace(PI/2, 0, 50):
            # Points on arc2
            x2 = self.square.get_corner(UR)[0] + 2 * np.cos(t + PI)
            y2 = self.square.get_corner(UR)[1] + 2 * np.sin(t + PI)
            region1_points.append([x2, y2, 0])
        
        # Create blue regions using approximation with polygons
        # Top-left and bottom-right lens shapes
        blue_region1 = Polygon(
            *[self.square.get_corner(UL), 
              self.square.get_corner(UL) + RIGHT * 1.4,
              ORIGIN + LEFT * 0.4 + UP * 0.4,
              self.square.get_corner(UL) + DOWN * 1.4,
              self.square.get_corner(UL)],
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        blue_region2 = Polygon(
            *[self.square.get_corner(DR), 
              self.square.get_corner(DR) + LEFT * 1.4,
              ORIGIN + RIGHT * 0.4 + DOWN * 0.4,
              self.square.get_corner(DR) + UP * 1.4,
              self.square.get_corner(DR)],
            fill_color=BLUE,
            fill_opacity=0.7,
            stroke_width=0
        )
        
        # Add dimension labels
        bottom_label = Text("10", font_size=36, color=WHITE)
        bottom_label.next_to(self.square, DOWN, buff=0.3)
        
        right_label = Text("10", font_size=36, color=WHITE)
        right_label.next_to(self.square, RIGHT, buff=0.3)
        
        # Question text
        question_text = Text("面积(⚠️)= ?", font_size=32, color=WHITE)
        question_text.move_to(DOWN * 3)
        
        # Animate highlighting
        self.play(FadeIn(blue_region1), FadeIn(blue_region2))
        self.wait(0.5)
        self.play(FadeIn(bottom_label), FadeIn(right_label))
        self.wait(0.5)
        self.play(FadeIn(question_text))
        self.wait(2)
        
        # Store for later use
        self.blue_regions = VGroup(blue_region1, blue_region2)
        self.labels = VGroup(bottom_label, right_label)
        self.question_text = question_text

    def visual_proof(self):
        """Show the visual proof with attention text and diagonal lines"""
        # Attention text
        attention_text = Text("注意看的眼睛👀", font_size=32, color=WHITE)
        attention_text.move_to(UP * 3)
        
        self.play(FadeIn(attention_text))
        self.wait(1)
        
        # Add dashed diagonal lines
        diag1 = DashedLine(
            self.square.get_corner(UL), 
            self.square.get_corner(DR), 
            stroke_color=WHITE, 
            stroke_width=2
        )
        diag2 = DashedLine(
            self.square.get_corner(UR), 
            self.square.get_corner(DL), 
            stroke_color=WHITE, 
            stroke_width=2
        )
        
        self.play(Create(diag1), Create(diag2))
        self.wait(1)
        
        # Show transformation hint
        hint_text = Text("拼接图形，中藏玄机了有有呢", font_size=28, color=WHITE)
        hint_text.move_to(UP * 2.5)
        
        self.play(Transform(attention_text, hint_text))
        self.wait(2)
        
        # Remove attention text but keep other elements
        self.play(FadeOut(attention_text))

    def show_conclusion(self):
        """Show the final conclusion message"""
        # Clear most elements except the main diagram
        self.play(
            FadeOut(self.question_text),
            FadeOut(self.labels)
        )
        self.wait(1)
        
        # Final message
        final_message = VGroup(
            Text("关注我", font_size=36, color=WHITE),
            Text("❤️", font_size=40, color=RED),
            Text("每天进步一点点", font_size=32, color=WHITE)
        ).arrange(DOWN, buff=0.3)
        final_message.move_to(ORIGIN)
        
        # Fade everything and show final message
        self.play(
            FadeOut(self.square),
            FadeOut(self.arc1),
            FadeOut(self.arc2),
            FadeOut(self.center_dot),
            FadeOut(self.blue_regions)
        )
        
        self.play(FadeIn(final_message))
        self.wait(3)
        
        self.play(FadeOut(final_message))
        self.wait(1)