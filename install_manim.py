from manim import *


class CubeAnimation(Scene):
    def construct(self):
        # 创建一个更大的立方体，初始完全透明
        cube = Cube(side_length=3, fill_opacity=0, stroke_width=2)

        # 调整视角，使G面（现在是正面）朝向观察者，R面在右侧，B面在顶部可见
        # 首先向左旋转45度，使观察角度更符合要求
        cube.rotate(PI/4, axis=UP)
        # 再向下俯视一点，使顶面更清晰可见
        cube.rotate(-PI/6, axis=RIGHT)

        # 定义每个面的颜色和对应字母，按照新的显示顺序排列
        # W和G的位置互换：W现在在背面，G在正面，但显示顺序保持不变
        face_info = [
            {'letter': 'B', 'position': 'top', 'color': BLUE_C},
            {'letter': 'R', 'position': 'right', 'color': RED_C},
            {'letter': 'W', 'position': 'back', 'color': WHITE},    # W改为背面
            {'letter': 'G', 'position': 'front', 'color': GREEN_C},  # G改为正面
            {'letter': 'P', 'position': 'bottom', 'color': PURPLE_C},
            {'letter': 'A', 'position': 'left', 'color': GREY_C}
        ]

        # 设置背景颜色为白色
        self.camera.background_color = WHITE

        # 显示初始透明立方体
        self.play(Create(cube))
        self.wait(0.5)

        # 创建6个方块代表立方体的6个面
        side_length = 3

        # 创建立方体的6个面
        right_face = Square(side_length=side_length, fill_opacity=0)
        right_face.move_to(cube.get_center() + RIGHT * side_length/2)
        right_face.rotate(PI/2, axis=UP)

        left_face = Square(side_length=side_length, fill_opacity=0)
        left_face.move_to(cube.get_center() + LEFT * side_length/2)
        left_face.rotate(PI/2, axis=UP)

        front_face = Square(side_length=side_length, fill_opacity=0)
        front_face.move_to(cube.get_center() + OUT * side_length/2)

        back_face = Square(side_length=side_length, fill_opacity=0)
        back_face.move_to(cube.get_center() + IN * side_length/2)

        top_face = Square(side_length=side_length, fill_opacity=0)
        top_face.move_to(cube.get_center() + UP * side_length/2)
        top_face.rotate(PI/2, axis=RIGHT)

        bottom_face = Square(side_length=side_length, fill_opacity=0)
        bottom_face.move_to(cube.get_center() + DOWN * side_length/2)
        bottom_face.rotate(PI/2, axis=RIGHT)

        # 将面添加到立方体的旋转视角中
        all_faces = VGroup(right_face, left_face, front_face,
                           back_face, top_face, bottom_face)
        # 调整所有面的视角，与立方体一致
        all_faces.rotate(PI/4, axis=UP)  # 向左旋转45度
        all_faces.rotate(-PI/6, axis=RIGHT)  # 向下俯视

        # 创建映射字典，将位置名称与对应的面对象关联
        face_objects = {
            'right': right_face,
            'left': left_face,
            'front': front_face,
            'back': back_face,
            'top': top_face,
            'bottom': bottom_face
        }

        # 为每个面创建字母文本，并在显示字母时改变面的颜色
        cube_with_letters = VGroup(cube)

        for info in face_info:
            letter = info['letter']
            position = info['position']
            color = info['color']
            face = face_objects[position]

            # 创建字母
            text = Text(letter, font_size=50, color=BLACK)
            text.move_to(face.get_center())

            # 创建更淡的颜色 - 直接使用interpolate_color代替color_gradient
            lighter_color = interpolate_color(color, WHITE, 0.7)

            # 创建一个有颜色的方块代表立方体的面
            colored_face = face.copy()
            colored_face.set_fill(lighter_color, opacity=0.8)
            colored_face.set_stroke(width=1, color=GREY)

            # 将字母添加到立方体组中
            letter_group = VGroup(colored_face, text)
            cube_with_letters.add(letter_group)

            # 直接显示当前面和字母，不添加额外的透视效果
            self.play(
                FadeIn(colored_face),
                FadeIn(text)
            )
            self.wait(0.5)

        # 完整展示动画：水平旋转立方体并回到初始状态
        self.play(
            Rotate(cube_with_letters, angle=2*PI, axis=UP, rate_func=linear),
            run_time=4
        )
        self.wait(1)
