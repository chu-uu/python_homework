import tkinter as tk
from tkinter import messagebox

class TicTacToeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("井字棋游戏")
        self.root.geometry("300x360")
        # 棋盘状态 0空 X玩家1 O玩家2
        self.board = [""] * 9
        self.current_player = "X"
        self.buttons = []
        self.create_ui()
        # 获胜线路
        self.win_lines = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]

    # 创建棋盘按钮UI
    def create_ui(self):
        for idx in range(9):
            btn = tk.Button(
                self.root,
                text="",
                font=("Arial", 30),
                width=4, height=2,
                command=lambda i=idx: self.click_cell(i)
            )
            btn.grid(row=idx//3, column=idx%3)
            self.buttons.append(btn)
        # 重置按钮
        reset_btn = tk.Button(self.root, text="重新开局", command=self.reset_game)
        reset_btn.grid(row=3, column=0, columnspan=3, pady=10)

    # 格子点击事件
    def click_cell(self, idx):
        if self.board[idx] != "":
            return
        # 落子
        self.board[idx] = self.current_player
        self.buttons[idx].config(text=self.current_player)
        # 判断胜负
        if self.check_win():
            messagebox.showinfo("游戏结束", f"玩家 {self.current_player} 获胜！")
            self.disable_all()
            return
        # 判断平局
        if all(x != "" for x in self.board):
            messagebox.showinfo("游戏结束", "平局！")
            return
        # 切换玩家
        self.current_player = "O" if self.current_player == "X" else "X"

    # 判断胜利
    def check_win(self):
        for a,b,c in self.win_lines:
            if self.board[a] == self.board[b] == self.board[c] and self.board[a] != "":
                return True
        return False

    # 禁用所有按钮
    def disable_all(self):
        for btn in self.buttons:
            btn.config(state="disabled")

    # 重置游戏
    def reset_game(self):
        self.board = [""] * 9
        self.current_player = "X"
        for btn in self.buttons:
            btn.config(text="", state="normal")


if __name__ == "__main__":
    win = tk.Tk()
    game = TicTacToeGame(win)
    win.mainloop()