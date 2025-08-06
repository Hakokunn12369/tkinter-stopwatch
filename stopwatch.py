import tkinter as tk
import time


class Stop_watch:
    def __init__(self, app):
        self.app = app
        self.app.title("STOPWATCH")
        self.app.geometry("500x400")

        #計測確認
        self.running = False

        #スタート時間
        self.start_time = 0

        self.cal_time = 0

        self.label = tk.Label(app, text="0.00", width=10, font=("Helvetica", 72))
        self.label.grid(row=0, column=0, columnspan=4, pady=30)

        #スタートボタン表示
        self.start_button = tk.Button(app, text="スタート", command=self.start, font=("Helvetica", 18))
        self.start_button.grid(row=1, column=0, padx=5, pady=5)

        #ストップボタン表示
        self.stop_button = tk.Button(app, text="ストップ", command=self.stop, font=("Helvetica", 18))
        self.stop_button.grid(row=1, column=1, padx=5, pady=5)

        #リセットボタン表示
        self.reset_button = tk.Button(app, text="リセット", command=self.reset, font=("Helvetica", 18))
        self.reset_button.grid(row=1, column=3, padx=5, pady=5)

        #ラップボタン表示
        self.lap_button = tk.Button(app,text="ラップ", command=self.lap, font=("Helvetica", 18))
        self.lap_button.grid(row=1, column=2, padx=5, pady=5)

        #ラップタイムンのテキスト表示
        self.lap_text = tk.Text(self.app, height=10, width=40, font=("Helvetica", 14)) 
        self.lap_text.grid(row=2, column=0, columnspan=4, pady=20)

        self.lap_count = 0

        self.before_lap = 0 

        #カウンタ変数
        self.i = 10

    #時間更新
    def new_time(self):
        if self.running:

            self.after_time = self.app.after(self.i, self.new_time)

            #現在の時間
            self.now_time = time.time()

            #計測時間
            self.cal_time = self.now_time - self.start_time

            self.cal_times = '{:.2f}'.format(self.cal_time)

            #計測時間の表示
            self.label.config(text=self.cal_times)


    #スタートボタン処理
    def start(self):
        if not self.running:

            self.running = True

            #スタート時の時間の取得
            self.start_time = time.time() - self.cal_time

            #10msごとに画面を更新
            self.after_time = self.app.after(self.i, self.new_time)


    #ストップボタン処理
    def stop(self):
        if self.running:

            self.app.after_cancel(self.after_time)

            self.running = False


    #ラップボタン処理
    def lap(self):
        if self.running:
            self.lap_count += 1

            now_lap = self.cal_time - self.before_lap

            self.before_lap = self.cal_time

            lap_time = '{:.2f}'.format(now_lap)
            lap_Text = f"{self.lap_count}:  {lap_time}\n"


            self.lap_text.insert(tk.END, lap_Text)
            self.lap_text.see(tk.END)


    # リセットボタン処理
    def reset(self):
        if not self.running:
            self.cal_time = 0
            self.start_time = 0
            self.lap_count = 0
            self.before_lap = 0

            self.label.config(text="0.00")

            #ラップ表示エリアのリセット
            self.lap_text.delete(1.0, tk.END)





app = tk.Tk()
Stop_Watch1 = Stop_watch(app)
app.mainloop()
   