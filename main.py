def on_button_pressed_a():
    basic.show_icon(IconNames.SMALL_DIAMOND)
    basic.show_icon(IconNames.DIAMOND)
    if Math.random_boolean():
        basic.show_icon(IconNames.TARGET)
        basic.show_icon(IconNames.YES)
    else:
        basic.show_icon(IconNames.TARGET)
        basic.show_icon(IconNames.NO)
input.on_button_pressed(Button.A, on_button_pressed_a)
