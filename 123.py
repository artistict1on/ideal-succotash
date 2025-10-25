import arcade
import arcade.gui
from random import randint

# Constants
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
SCREEN_TITLE = "The memory of Carcassonne"

'''
Правила:
1. Игрок переворачивает любые две карточки, стараясь найти пару. 

2. Если изображения совпали, то пара засчитывается.

3. Если изображения разные, карточки возвращаются на свои места. 
'''

'''
\nЦель игры -  собрать все карточки\nс одинаковыми картинками за\nминимальное количество ходов.\n\
Успех зависит от памяти\nигрока и его внимательности,\n а не от удачи.
'''

##def for_buttons(card_number_button, number):
##        if self.number_click == 1:
##            global value
##            global number_click
##            global card_sprite_v2
##            value = self.Ident[number]
##            card_sprite_v2 = card_number_button
##            self.number_click = 2
##        else:            
##            if value == self.Ident[number] and not(card_sprite_v2 is card_number_button):
##                self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
##                self.anchor.add(
##                    align_x = 1000,
##                    align_y = 1000,
##                    child = card_number_button)
##                self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
##                self.anchor.add(
##                    align_x = 1000,
##                    align_y = 1000,
##                    child = card_sprite_v2)
##                self.clear()
##                self.manager.draw()
##            else:
##                print('sdf')
##            self.number_click = 1
##                
##        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
##        self.anchor.add(
##            align_x = self.List_x_y[number][0] - 960,
##            align_y = self.List_x_y[number][1] - 509,
##            child = card_number_button)

class VolMenu(arcade.gui.UIMouseFilterMixin, arcade.gui.UIAnchorLayout):
    def __init__(self,):
        super().__init__()
        frame = self.add(arcade.gui.UIAnchorLayout(width = 300, height = 400, size_hint = None))
        frame.with_padding(all = 20)

        frame.with_background(
            texture = arcade.gui.NinePatchTexture(
                left =7,
                right = 7,
                bottom = 7,
                top = 7,
                texture = arcade.load_texture(
                    ":resources:gui_basic_assets/window/dark_blue_gray_panel.png"),
                
            )
        )

        lable = arcade.gui.UILabel(text =  "К сожалению, эта функция\n        пока недоступна.",
                                   multiline = True, font_size = 16)
        
        back_button = arcade.gui.UIFlatButton(text = "Назад", width = 250)
        back_button.on_click = self.on_click_back_button

        widget_layout = arcade.gui.UIBoxLayout(align = "left", space_between = 10)
        widget_layout.add(back_button)
        frame.add(child = widget_layout, anchor_x = "center_x", anchor_y = "top")
        frame.add(child = lable, anchor_x = "center_x", anchor_y = "center_y")
    def on_click_back_button(self, event):
        self.parent.remove(self)

class WinMenu(arcade.gui.UIMouseFilterMixin, arcade.gui.UIAnchorLayout):
    def __init__(self,):
        super().__init__()
        frame = self.add(arcade.gui.UIAnchorLayout(width = 300, height = 400, size_hint = None))
        frame.with_padding(all = 20)

        frame.with_background(
            texture = arcade.gui.NinePatchTexture(
                left =7,
                right = 7,
                bottom = 7,
                top = 7,
                texture = arcade.load_texture(
                    ":resources:gui_basic_assets/window/dark_blue_gray_panel.png"),
                
            )
        )

        lable = arcade.gui.UILabel(text =  "Правила:\n1. Игрок нажимает на любые\nдве карточки, стараясь найти\nпару.\n2. Если изображения совпали,\n то пара засчитывается.\n3. Если изображения разные,\nкарточки возвращаются на свои\nместа.",
                                   multiline = True, font_size = 16)
        
        back_button = arcade.gui.UIFlatButton(text = "Назад", width = 250)
        back_button.on_click = self.on_click_back_button

        widget_layout = arcade.gui.UIBoxLayout(align = "left", space_between = 10)
        widget_layout.add(back_button)
        frame.add(child = widget_layout, anchor_x = "center_x", anchor_y = "top")
        frame.add(child = lable, anchor_x = "center_x", anchor_y = "center_y")
    def on_click_back_button(self, event):
        self.parent.remove(self)

class MenuView(arcade.View):
    def __init__(self, game):
        super().__init__()
        self.manager = arcade.gui.UIManager()

        resume_button = arcade.gui.UIFlatButton(text = 'Вернуться', width = 150)
        start_new_game_button = arcade.gui.UIFlatButton(text = 'Новая игра', width = 150)
        volume_button = arcade.gui.UIFlatButton(text = 'Звук', width = 150)
        options_button = arcade.gui.UIFlatButton(text = 'Об игре', width = 150)
        
        exit_button = arcade.gui.UIFlatButton(text = 'Выход', width = 320)

        self.grid = arcade.gui.UIGridLayout(
            column_count = 2, row_count = 3, horizontal_spacing = 20, vertical_spacing = 20
            )

        self.grid.add(resume_button, column = 0, row = 0)
        self.grid.add(start_new_game_button, column = 1, row = 0)
        self.grid.add(volume_button, column = 0, row = 1)
        self.grid.add(options_button, column = 1, row = 1)
        self.grid.add(exit_button, column = 0, row = 2, column_span = 2)

        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())

        self.anchor.add(
            anchor_x = 'center_x',
            anchor_y = 'center_y',
            child = self.grid,
        )
        
        self.game = game

        @resume_button.event("on_click")
        def on_click_resume_button(event):
            self.window.show_view(self.game)

        @start_new_game_button.event("on_click")
        def on_click_start_new_game_button(event):
            game = GameView()
            game.setup()
            self.window.show_view(game)

        @exit_button.event("on_click")
        def on_click_exit_button(event):
            arcade.exit()

        @options_button.event("on_click")
        def on_click_options_button(event):
            options_menu = WinMenu()
            self.manager.add(options_menu, layer = 1)

        @volume_button.event("on_click")
        def on_click_volume_button(event):
            volume_menu = VolMenu()
            self.manager.add(volume_menu, layer = 1)

    def on_hide_view(self):
        self.manager.disable()

    def on_show_view(self):
        arcade.set_background_color([rgb - 50 for rgb in arcade.color.AIR_FORCE_BLUE])

        self.manager.enable()

    def on_draw(self):
        self.clear()

        self.manager.draw()


class GameView(arcade.View):
    def __init__(self):
        super().__init__()
        self.manager = arcade.gui.UIManager()
        
        switch_menu_button = arcade.gui.UITextureButton(x=0, y=0, texture=arcade.load_texture('menu.png'), scale = 0.25)
        @switch_menu_button.event("on_click")
        def on_click_switch_menu_button(event):
            menu_view = MenuView(self)
            self.window.show_view(menu_view)

        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = 895,
            align_y = 440,
            child = switch_menu_button)
        
        switch_reset_button = arcade.gui.UITextureButton(x=0, y=0, texture=arcade.load_texture('restart.png'), scale = 0.25)
        @switch_reset_button.event("on_click")
        def on_click_switch_reset_button(event):
            game = GameView()
            game.setup()
            self.window.show_view(game)

        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = 895,
            align_y = 370,
            child = switch_reset_button)

        

        self.cards_list = None

        self.number_click = 1
        global value
        value = None
        global score
        score = 0
        global count_of_buttons
        count_of_buttons = 0
        
        self.card_0_sprite = None
        self.card_1_sprite = None
        self.card_2_sprite = None
        self.card_3_sprite = None
        self.card_4_sprite = None
        self.card_5_sprite = None
        self.card_6_sprite = None
        self.card_7_sprite = None
        self.card_8_sprite = None
        self.card_9_sprite = None
        self.card_10_sprite = None
        self.card_11_sprite = None
        self.card_12_sprite = None
        self.card_13_sprite = None
        self.card_14_sprite = None
        self.card_15_sprite = None
        self.card_16_sprite = None
        self.card_17_sprite = None
        self.card_18_sprite = None
        self.card_19_sprite = None
        self.card_20_sprite = None
        self.card_21_sprite = None
        self.card_22_sprite = None
        self.card_23_sprite = None
        self.card_24_sprite = None
        self.card_25_sprite = None
        self.card_26_sprite = None
        self.card_27_sprite = None
        self.card_28_sprite = None
        self.card_29_sprite = None
       
        self.List_x_y = [(226, 80), (494, 80), (762, 80), (1030, 80), (1298, 80), (1566, 80),
                       (226, 278), (494, 278), (762, 278), (1030, 278), (1298, 278), (1566, 278),
                       (226, 476), (494, 476), (762, 476), (1030, 476), (1298, 476), (1566, 476),
                       (226, 674), (494, 674), (762, 674), (1030, 674), (1298, 674), (1566, 674),
                       (226, 872), (494, 872), (762, 872), (1030, 872), (1298, 872), (1566, 872)]
        self.List_title = ['0.png', '1.png', '2.png', '3.png', '4.png', '5.png',
                           '6.png','7.png', '8.png', '9.png', '10.png', '11.png',
                           '12.png', '13.png','14.png', '0.png', '1.png', '2.png',
                           '3.png', '4.png', '5.png', '6.png','7.png', '8.png',
                           '9.png', '10.png', '11.png','12.png', '13.png','14.png',]
        self.List_card = [self.card_0_sprite, self.card_1_sprite, self.card_2_sprite, self.card_3_sprite, self.card_4_sprite, self.card_5_sprite,
                          self.card_6_sprite, self.card_7_sprite, self.card_8_sprite, self.card_9_sprite, self.card_10_sprite, self.card_11_sprite,
                          self.card_12_sprite, self.card_13_sprite, self.card_14_sprite, self.card_15_sprite, self.card_16_sprite, self.card_17_sprite,
                          self.card_18_sprite, self.card_19_sprite, self.card_20_sprite, self.card_21_sprite, self.card_22_sprite, self.card_23_sprite,
                          self.card_24_sprite, self.card_25_sprite, self.card_26_sprite, self.card_27_sprite, self.card_28_sprite, self.card_29_sprite]
                
    def for_buttons(self, card_number_button, number, Ident, List_x_y):
        if self.number_click == 1:
            global value
            global number_click
            global card_sprite_v2
            value = Ident[number]
            card_sprite_v2 = card_number_button
            self.number_click = 2
        else:            
            if value == Ident[number] and not(card_sprite_v2 is card_number_button):
                self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                self.anchor.add(
                    align_x = 1000,
                    align_y = 1000,
                    child = card_number_button)
                self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                self.anchor.add(
                    align_x = 1000,
                    align_y = 1000,
                    child = card_sprite_v2)
                self.clear()
                self.manager.draw()
            self.number_click = 1                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = List_x_y[number][0] - 960,
            align_y = List_x_y[number][1] - 509,
            child = card_number_button)
        

    def on_hide_view(self):
        self.manager.disable()

    def on_show_view(self):
        arcade.set_background_color(arcade.color.AIR_FORCE_BLUE)
        self.manager.enable()


    def setup(self):
        self.back_list = arcade.SpriteList()
        self.doroga_list = arcade.SpriteList()
##        self.doroga_sprite = arcade.Sprite('doroga.png' , 2.5)
##        self.doroga_sprite.center_x = 32
##        self.doroga_sprite.center_y = 32
##        self.doroga_list.append(self.doroga_sprite) 
        
        count = 29
        self.Ident = []


        for i in range(0, 30):
            self.a = randint(0, count)
#            self.List_card[i] = arcade.Sprite(self.List_title[self.a] , 0.25)
            
#            xy = self.List_x_y[i]
#            self.List_card[i].center_x = xy[0]
#            self.List_card[i].center_y = xy[1]
#            self.cards_list.append(self.List_card[i])
            self.Ident.append(self.List_title[self.a])
            del self.List_title[self.a]
            count -= 1
                
        card_0_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[0]), scale = 0.25)
        @card_0_button.event("on_click")
        def on_click_card_0_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[0]
                card_sprite_v2 = card_0_button
                self.number_click = 2
            else:            
                if value == self.Ident[0] and not(card_sprite_v2 is card_0_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_0_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[0][0] - 960,
            align_y = self.List_x_y[0][1] - 509,
            child = card_0_button)

        card_1_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[1]), scale = 0.25)
        @card_1_button.event("on_click")
        def on_click_card_1_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[1]
                card_sprite_v2 = card_1_button
                self.number_click = 2
            else:            
                if value == self.Ident[1] and not(card_sprite_v2 is card_1_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_1_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[1][0] - 960,
            align_y = self.List_x_y[1][1] - 509,
            child = card_1_button)

        card_2_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[2]), scale = 0.25)
        @card_2_button.event("on_click")
        def on_click_card_2_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[2]
                card_sprite_v2 = card_2_button
                self.number_click = 2
            else:            
                if value == self.Ident[2] and not(card_sprite_v2 is card_2_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_2_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[2][0] - 960,
            align_y = self.List_x_y[2][1] - 509,
            child = card_2_button)

        card_3_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[3]), scale = 0.25)
        @card_3_button.event("on_click")
        def on_click_card_3_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[3]
                card_sprite_v2 = card_3_button
                self.number_click = 2
            else:            
                if value == self.Ident[3] and not(card_sprite_v2 is card_3_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_3_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[3][0] - 960,
            align_y = self.List_x_y[3][1] - 509,
            child = card_3_button)

        card_4_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[4]), scale = 0.25)
        @card_4_button.event("on_click")
        def on_click_card_4_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[4]
                card_sprite_v2 = card_4_button
                self.number_click = 2
            else:            
                if value == self.Ident[4] and not(card_sprite_v2 is card_4_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_4_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[4][0] - 960,
            align_y = self.List_x_y[4][1] - 509,
            child = card_4_button)
        
        card_5_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[5]), scale = 0.25)
        @card_5_button.event("on_click")
        def on_click_card_5_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[5]
                card_sprite_v2 = card_5_button
                self.number_click = 2
            else:            
                if value == self.Ident[5] and not(card_sprite_v2 is card_5_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_5_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[5][0] - 960,
            align_y = self.List_x_y[5][1] - 509,
            child = card_5_button)
        
        card_6_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[6]), scale = 0.25)
        @card_6_button.event("on_click")
        def on_click_card_6_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[6]
                card_sprite_v2 = card_6_button
                self.number_click = 2
            else:            
                if value == self.Ident[6] and not(card_sprite_v2 is card_6_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_6_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[6][0] - 960,
            align_y = self.List_x_y[6][1] - 509,
            child = card_6_button)

        card_7_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[7]), scale = 0.25)
        @card_7_button.event("on_click")
        def on_click_card_7_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[7]
                card_sprite_v2 = card_7_button
                self.number_click = 2
            else:            
                if value == self.Ident[7] and not(card_sprite_v2 is card_7_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_7_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[7][0] - 960,
            align_y = self.List_x_y[7][1] - 509,
            child = card_7_button)

        card_8_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[8]), scale = 0.25)
        @card_8_button.event("on_click")
        def on_click_card_8_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[8]
                card_sprite_v2 = card_8_button
                self.number_click = 2
            else:            
                if value == self.Ident[8] and not(card_sprite_v2 is card_8_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_8_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[8][0] - 960,
            align_y = self.List_x_y[8][1] - 509,
            child = card_8_button)

        card_9_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[9]), scale = 0.25)
        @card_9_button.event("on_click")
        def on_click_card_9_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[9]
                card_sprite_v2 = card_9_button
                self.number_click = 2
            else:            
                if value == self.Ident[9] and not(card_sprite_v2 is card_9_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_9_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[9][0] - 960,
            align_y = self.List_x_y[9][1] - 509,
            child = card_9_button)

        card_10_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[10]), scale = 0.25)
        @card_10_button.event("on_click")
        def on_click_card_10_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[10]
                card_sprite_v2 = card_10_button
                self.number_click = 2
            else:            
                if value == self.Ident[10] and not(card_sprite_v2 is card_10_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_10_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[10][0] - 960,
            align_y = self.List_x_y[10][1] - 509,
            child = card_10_button)

        card_11_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[11]), scale = 0.25)
        @card_11_button.event("on_click")
        def on_click_card_11_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[11]
                card_sprite_v2 = card_11_button
                self.number_click = 2
            else:            
                if value == self.Ident[11] and not(card_sprite_v2 is card_11_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_11_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[11][0] - 960,
            align_y = self.List_x_y[11][1] - 509,
            child = card_11_button)

        card_12_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[12]), scale = 0.25)
        @card_12_button.event("on_click")
        def on_click_card_12_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[12]
                card_sprite_v2 = card_12_button
                self.number_click = 2
            else:            
                if value == self.Ident[12] and not(card_sprite_v2 is card_12_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_12_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[12][0] - 960,
            align_y = self.List_x_y[12][1] - 509,
            child = card_12_button)

        card_13_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[13]), scale = 0.25)
        @card_13_button.event("on_click")
        def on_click_card_13_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[13]
                card_sprite_v2 = card_13_button
                self.number_click = 2
            else:            
                if value == self.Ident[13] and not(card_sprite_v2 is card_13_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_13_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[13][0] - 960,
            align_y = self.List_x_y[13][1] - 509,
            child = card_13_button)
        
        card_14_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[14]), scale = 0.25)
        @card_14_button.event("on_click")
        def on_click_card_14_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[14]
                card_sprite_v2 = card_14_button
                self.number_click = 2
            else:            
                if value == self.Ident[14] and not(card_sprite_v2 is card_14_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_14_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[14][0] - 960,
            align_y = self.List_x_y[14][1] - 509,
            child = card_14_button)

        card_15_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[15]), scale = 0.25)
        @card_15_button.event("on_click")
        def on_click_card_15_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[15]
                card_sprite_v2 = card_15_button
                self.number_click = 2
            else:            
                if value == self.Ident[15] and not(card_sprite_v2 is card_15_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_15_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[15][0] - 960,
            align_y = self.List_x_y[15][1] - 509,
            child = card_15_button)

        card_16_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[16]), scale = 0.25)
        @card_16_button.event("on_click")
        def on_click_card_16_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[16]
                card_sprite_v2 = card_16_button
                self.number_click = 2
            else:            
                if value == self.Ident[16] and not(card_sprite_v2 is card_16_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_16_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[16][0] - 960,
            align_y = self.List_x_y[16][1] - 509,
            child = card_16_button)

        card_17_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[17]), scale = 0.25)
        @card_17_button.event("on_click")
        def on_click_card_17_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[17]
                card_sprite_v2 = card_17_button
                self.number_click = 2
            else:            
                if value == self.Ident[17] and not(card_sprite_v2 is card_17_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_17_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[17][0] - 960,
            align_y = self.List_x_y[17][1] - 509,
            child = card_17_button)

        card_18_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[18]), scale = 0.25)
        @card_18_button.event("on_click")
        def on_click_card_18_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[18]
                card_sprite_v2 = card_18_button
                self.number_click = 2
            else:            
                if value == self.Ident[18] and not(card_sprite_v2 is card_18_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_18_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[18][0] - 960,
            align_y = self.List_x_y[18][1] - 509,
            child = card_18_button)

        card_19_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[19]), scale = 0.25)
        @card_19_button.event("on_click")
        def on_click_card_19_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[19]
                card_sprite_v2 = card_19_button
                self.number_click = 2
            else:            
                if value == self.Ident[19] and not(card_sprite_v2 is card_19_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_19_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[19][0] - 960,
            align_y = self.List_x_y[19][1] - 509,
            child = card_19_button)

        card_20_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[20]), scale = 0.25)
        @card_20_button.event("on_click")
        def on_click_card_20_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[20]
                card_sprite_v2 = card_20_button
                self.number_click = 2
            else:            
                if value == self.Ident[20] and not(card_sprite_v2 is card_20_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_20_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[20][0] - 960,
            align_y = self.List_x_y[20][1] - 509,
            child = card_20_button)

        card_21_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[21]), scale = 0.25)
        @card_21_button.event("on_click")
        def on_click_card_21_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[21]
                card_sprite_v2 = card_21_button
                self.number_click = 2
            else:            
                if value == self.Ident[21] and not(card_sprite_v2 is card_21_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_21_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[21][0] - 960,
            align_y = self.List_x_y[21][1] - 509,
            child = card_21_button)

        card_22_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[22]), scale = 0.25)
        @card_22_button.event("on_click")
        def on_click_card_22_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[22]
                card_sprite_v2 = card_22_button
                self.number_click = 2
            else:            
                if value == self.Ident[22] and not(card_sprite_v2 is card_22_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_22_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[22][0] - 960,
            align_y = self.List_x_y[22][1] - 509,
            child = card_22_button)

        card_23_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[23]), scale = 0.25)
        @card_23_button.event("on_click")
        def on_click_card_23_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[23]
                card_sprite_v2 = card_23_button
                self.number_click = 2
            else:            
                if value == self.Ident[23] and not(card_sprite_v2 is card_23_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_23_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[23][0] - 960,
            align_y = self.List_x_y[23][1] - 509,
            child = card_23_button)

        card_24_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[24]), scale = 0.25)
        @card_24_button.event("on_click")
        def on_click_card_24_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[24]
                card_sprite_v2 = card_24_button
                self.number_click = 2
            else:            
                if value == self.Ident[24] and not(card_sprite_v2 is card_24_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_24_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[24][0] - 960,
            align_y = self.List_x_y[24][1] - 509,
            child = card_24_button)

        card_25_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[25]), scale = 0.25)
        @card_25_button.event("on_click")
        def on_click_card_25_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[25]
                card_sprite_v2 = card_25_button
                self.number_click = 2
            else:            
                if value == self.Ident[25] and not(card_sprite_v2 is card_25_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_25_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[25][0] - 960,
            align_y = self.List_x_y[25][1] - 509,
            child = card_25_button)

        card_26_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[26]), scale = 0.25)
        @card_26_button.event("on_click")
        def on_click_card_26_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[26]
                card_sprite_v2 = card_26_button
                self.number_click = 2
            else:            
                if value == self.Ident[26] and not(card_sprite_v2 is card_26_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_26_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[26][0] - 960,
            align_y = self.List_x_y[26][1] - 509,
            child = card_26_button)

        card_27_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[27]), scale = 0.25)
        @card_27_button.event("on_click")
        def on_click_card_27_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[27]
                card_sprite_v2 = card_27_button
                self.number_click = 2
            else:            
                if value == self.Ident[27] and not(card_sprite_v2 is card_27_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_27_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[27][0] - 960,
            align_y = self.List_x_y[27][1] - 509,
            child = card_27_button)

        card_28_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[28]), scale = 0.25)
        @card_28_button.event("on_click")
        def on_click_card_28_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[28]
                card_sprite_v2 = card_28_button
                self.number_click = 2
            else:            
                if value == self.Ident[28] and not(card_sprite_v2 is card_28_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_28_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[28][0] - 960,
            align_y = self.List_x_y[28][1] - 509,
            child = card_28_button)

        card_29_button = arcade.gui.UITextureButton(x = 0, y = 0, texture = arcade.load_texture('21.png'), texture_pressed = arcade.load_texture(self.Ident[29]), scale = 0.25)
        @card_29_button.event("on_click")
        def on_click_card_29_button(event):
            if self.number_click == 1:
                global value
                global number_click
                global card_sprite_v2
                value = self.Ident[29]
                card_sprite_v2 = card_29_button
                self.number_click = 2
            else:            
                if value == self.Ident[29] and not(card_sprite_v2 is card_29_button):
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_29_button)
                    self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
                    self.anchor.add(
                        align_x = 1000,
                        align_y = 1000,
                        child = card_sprite_v2)
                    self.clear()
                    self.manager.draw()
                    global count_of_buttons
                    count_of_buttons += 1
                global score
                score += 1
                self.number_click = 1
                
        self.anchor = self.manager.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            align_x = self.List_x_y[29][0] - 960,
            align_y = self.List_x_y[29][1] - 509,
            child = card_29_button)

    def reset(self):
        pass

    def on_draw(self):
        self.clear()
        self.back_list.draw()
        self.manager.draw()

        
##        self.house1 = arcade.Sprite('house1.png' , 2)
##        self.house1.center_x =64
##        self.house1.center_y = 192
##        self.back_list.append(self.house1)
##        self.house2 = arcade.Sprite('house2.png' , 2)
##        self.house2.center_x = 225
##        self.house2.center_y = 192
##        self.back_list.append(self.house2)
##        self.house3 = arcade.Sprite('house3.png' , 2)
##        self.house3.center_x = 386
##        self.house3.center_y = 192
##        self.back_list.append(self.house3)
##
##        
##        self.house1 = arcade.Sprite('house1.png' , 2)
##        self.house1.center_x = 1856
##        self.house1.center_y = 672
##        self.back_list.append(self.house1)
##        self.house2 = arcade.Sprite('house2.png' , 2)
##        self.house2.center_x = 1695
##        self.house2.center_y = 672
##        self.back_list.append(self.house2)
##        self.house3 = arcade.Sprite('house3.png' , 2)
##        self.house3.center_x = 1534
##        self.house3.center_y = 672
##        self.back_list.append(self.house3)
##        
##        for i in range(30):
##            self.doroga_sprite = arcade.Sprite('doroga.png' , 2.5)
##            self.doroga_sprite.center_x = 32 + i * 64
##            self.doroga_sprite.center_y = 32
##            self.doroga_list.append(self.doroga_sprite)
##
##        for i in range(30):
##            self.doroga_sprite = arcade.Sprite('doroga.png' , 2.5)
##            self.doroga_sprite.center_x = 32 + i * 64
##            self.doroga_sprite.center_y = 512
##            self.doroga_list.append(self.doroga_sprite)

        
        if count_of_buttons == 15:
            arcade.draw_rect_filled(arcade.rect.XYWH(960, 540, 400, 500), (75, 168, 159))
            arcade.draw_rect_outline(arcade.rect.XYWH(960, 540, 400, 500), (106, 144, 168), border_width = 10)
##            fra = arcade.gui.UIAnchorLayout(width = 300, height = 400, size_hint = None)
##            fra.with_padding(all = 20)
##            fra.with_background(
##                texture = arcade.gui.NinePatchTexture(
##                    left =7,
##                    right = 7,
##                    bottom = 7,
##                    top = 7,
##                    texture = arcade.load_texture(
##                        ":resources:gui_basic_assets/window/dark_blue_gray_panel.png"),))
            arcade.draw_text(text = f'Поздравляю,\nваш результат:\n\n\nКоличество ходов: {score}', x = 860, y = 700, color = arcade.color.ALMOND, font_size = 25, multiline = True, width = 250)
        else:
            arcade.draw_rect_filled(arcade.rect.XYWH(1800, 0, 240, 200), (106, 144, 168))
            arcade.draw_text(text = f'Количество ходов:\n{score}', x = 1700, y = 60, color = arcade.color.BLACK, font_size = 20, multiline = True, width = 220)


    def on_update(self, delta_time):
        #логика
        pass

    def on_mouse_press(self):
        pass

    def on_mouse_release(self):
        pass
def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, resizable = True)
    game = GameView()
    game.setup()
    window.show_view(game)
    arcade.run()

if __name__ == "__main__":
    main()
