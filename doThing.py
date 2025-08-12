import time
import requestChat

from wxauto import WeChat



wx = WeChat()

# 指定监听目标
listen_list = [
    '波场必赢'
]

# 然后调用AddListenChat方法添加监听对象，其中可选参数savepic为是否保存新消息图片
for i in listen_list:
    wx.AddListenChat(who=i, savepic=False)

# 持续监听消息，并且收到消息后回复“收到”
wait = 1  # 设置1秒查看一次是否有新消息
while True:
    msgs = wx.GetListenMessage()
    for chat in msgs:
        who = chat.who  # 获取聊天窗口名（人或群名）
        one_msgs = msgs.get(chat)  # 获取消息内容
        # 回复收到
        for msg in one_msgs:
            msgtype = msg.type  # 获取消息类型
            content = msg.content  # 获取消息内容，字符串类型的消息内容
            print(f'【{who}】：{content}')
            # ===================================================
            # 处理消息逻辑（如果有）
            if "查询仓位变化+" in content:
               split_text = content.split('+', 1)
               flag = split_text[0]
               addr = split_text[1]
               resultMsg = requestChat.getResult(addr)
               print("====================")
               chat.SendMsg(str(resultMsg))  # 回复相应消息
    time.sleep(wait)

