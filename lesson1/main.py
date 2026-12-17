import math
from dataclasses import field

import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.TEAL_700
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class CalculatorApp(ft.Container):
    def init(self):
        self.reset()
        self.width = 350
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        self.result = ft.Text(value="0", color=ft.Colors.WHITE, size=20)

        self.scientific_buttons = ft.Column(
            visible=False,
            controls=[
                ft.Row(
                    controls=[
                        ExtraActionButton(content="sin°", on_click=self.button_clicked),
                        ExtraActionButton(content="cos°", on_click=self.button_clicked),
                        ExtraActionButton(content="√", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="x²", on_click=self.button_clicked),
                        ExtraActionButton(content="log₁₀", on_click=self.button_clicked),
                    ]
                ),
            ],
        )
        self.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[self.result],
                    alignment=ft.MainAxisAlignment.END,
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(
                            content="科学計算", on_click=self.toggle_scientific
                        )
                    ]
                ),
                self.scientific_buttons,
                ft.Row(
                    controls=[
                        ExtraActionButton(content="AC", on_click=self.button_clicked),
                        ExtraActionButton(content="+/-", on_click=self.button_clicked),
                        ExtraActionButton(content="%", on_click=self.button_clicked),
                        ActionButton(content="/", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="7", on_click=self.button_clicked),
                        DigitButton(content="8", on_click=self.button_clicked),
                        DigitButton(content="9", on_click=self.button_clicked),
                        ActionButton(content="*", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="4", on_click=self.button_clicked),
                        DigitButton(content="5", on_click=self.button_clicked),
                        DigitButton(content="6", on_click=self.button_clicked),
                        ActionButton(content="-", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="1", on_click=self.button_clicked),
                        DigitButton(content="2", on_click=self.button_clicked),
                        DigitButton(content="3", on_click=self.button_clicked),
                        ActionButton(content="+", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(
                            content="0", expand=2, on_click=self.button_clicked
                        ),
                        DigitButton(content=".", on_click=self.button_clicked),
                        ActionButton(content="=", on_click=self.button_clicked),
                    ]
                ),
            ]
        )

    def toggle_scientific(self, e):
        self.scientific_buttons.visible = not self.scientific_buttons.visible
        self.update()

    def button_clicked(self, e):
        data = e.control.content
        if self.result.value == "Error" or data == "AC":
            self.result.value = "0"
            self.reset()

        elif data in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "."):
            if self.result.value == "0" or self.new_operand:
                self.result.value = "0." if data == "." else data
                self.new_operand = False
            elif data != "." or "." not in self.result.value:
                self.result.value = self.result.value + data

        elif data in ("sin°", "cos°", "√", "x²", "log₁₀"):
            self.result.value = self.calculate_scientific(float(self.result.value), data)
            self.new_operand = True

        elif data in ("+", "-", "*", "/"):
            answer = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.result.value = str(answer)
            self.operator = data
            if self.result.value == "Error":
                self.operand1 = 0
            else:
                self.operand1 = float(self.result.value)
            self.new_operand = True

        elif data == "=":
            answer = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.result.value = str(answer)
            self.reset()

        elif data == "%":
            self.result.value = str(float(self.result.value) / 100)
            self.reset()

        elif data in ("+/-"):
            if float(self.result.value) > 0:
                self.result.value = "-" + str(self.result.value)

            elif float(self.result.value) < 0:
                self.result.value = str(
                    self.format_number(abs(float(self.result.value)))
                )

        self.update()

    def calculate_scientific(self, number, button):
        try:
            if button == "sin°":
                answer = round(math.sin(math.radians(number)), 12)
            elif button == "cos°":
                answer = round(math.cos(math.radians(number)), 12)
            elif button == "√":
                answer = math.sqrt(number)
            elif button == "x²":
                answer = number ** 2
            elif button == "log₁₀":
                answer = math.log10(number)
        except (ValueError, OverflowError):
            return "Error"

        if not math.isfinite(answer):
            return "Error"
        if answer == 0:
            return "0"
        return f"{answer:.12g}"

    def format_number(self, num):
        if num % 1 == 0:
            return int(num)
        else:
            return num

    def calculate(self, operand1, operand2, operator):
        if operator == "+":
            return self.format_number(operand1 + operand2)

        elif operator == "-":
            return self.format_number(operand1 - operand2)

        elif operator == "*":
            return self.format_number(operand1 * operand2)

        elif operator == "/":
            if operand2 == 0:
                return "Error"
            else:
                return self.format_number(operand1 / operand2)

    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.new_operand = True


def main(page: ft.Page):
    page.title = "電卓"
    calc = CalculatorApp()

    page.add(calc)


if __name__ == "__main__":
    ft.run(main)
