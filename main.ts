input.onButtonPressed(Button.A, function on_button_pressed_a() {
    basic.showIcon(IconNames.SmallDiamond)
    basic.showIcon(IconNames.Diamond)
    if (Math.randomBoolean()) {
        basic.showIcon(IconNames.Target)
        basic.showIcon(IconNames.Yes)
    } else {
        basic.showIcon(IconNames.Target)
        basic.showIcon(IconNames.No)
    }
    
})
