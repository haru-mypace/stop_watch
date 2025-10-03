# stopwatch_2
# 
import tkinter
import time

INTERVAL = 10 		# 時間更新間隔[ten_millisec]
start_time = 0 		# 計測開始時刻
start_flag = False 	# 時間計測中フラグ
after_id = 0 		# afterメソッドのID

def update_time(): 	# 時間の更新
	global after_id
	global start_time

	after_id = root.after(INTERVAL, update_time) 	# 時間更新をINTERVAL後に実行
	now_time = time.time() 			# 現在時刻を取得
	count_s = now_time - start_time	# 現在時刻と計測開始時刻の差より計測時間を計算

	if count_s >= 60:
		count_m = count_s//60
		count_s = count_s - (60 * count_m)
	else:
		count_m = 0

	if count_m >= 60:
		count_h = count_m//60
		count_m = count_m - (60 * count_h)
	else:
		count_h = 0
		label.config(text='{0:.0f}:{1:.0f}:{2:.2f}'.format(count_h,count_m,count_s))

def start(): 	# スタート処理
	global after_id
	global start_flag, start_time

	if not start_flag: 		# 計測中でなければ時間計測開始
		start_flag = True 	# 計測中フラグをON
		start_time = time.time() 	# 計測開始時刻を取得
		after_id = root.after(INTERVAL, update_time) 	# 時間更新をINTERVAL後に実行

def stop(): 	# ストップ処理
	global after_id
	global start_flag

	if start_flag: 	# 計測中の場合は計測処理を停止
		root.after_cancel(after_id) 	# 時間更新をキャンセル
		start_flag = False 	# 計測中フラグをOFF

def reset():
	global after_id
	global start_flag, start_time

	if start_flag: 	# 計測中の場合は計測処理を停止
		pass
	if not start_flag:
		start_time = 0
		after_id = 0
		label.config(text='{0}:{1}:{2:.2f}'.format(0,0,0.00))

root = tkinter.Tk()
root.title("stopwatch")
root.geometry("300x250")

label = tkinter.Label(root, text="0:0:0.00", width=10, font=("", 50, "bold"))
label.pack(padx=10, pady=10)

start_button = tkinter.Button(root, text="START", width=10, command=start)
start_button.pack(pady=5)

stop_button = tkinter.Button(root, text="STOP", width=10, command=stop)
stop_button.pack(pady=5)

reset_button = tkinter.Button(root, text="RESET", width=10, command=reset)
reset_button.pack(pady=5)

root.mainloop()
