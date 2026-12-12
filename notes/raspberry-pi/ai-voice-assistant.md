# AI 語音助理

用樹莓派做語音助理：OpenAI 語音對話程式、Google 助理硬體與音頻設定。

## 摘要

本筆記收錄在樹莓派上製作 AI 語音助理的內容：OpenAI 語音對話程式「小龍」（speech_recognition 語音辨識、pyttsx3 語音合成、text-davinci-003 產生回覆），以及 Google 助理 SDK 的硬體、網路與音頻設定，共 6 則 Keep 筆記。

## 關鍵字

語音助理、OpenAI、speech_recognition、pyttsx3、Google Assistant SDK、Raspberry Pi 3B、音頻設定

## 背景

本筆記為 Google Keep 標籤 [硬體]linux-Raspberry Pi 的樹莓派學習筆記之一（2017–2024 年，94 則中的一部分），按主題整理後收錄於 ai-research notes/raspberry-pi/。語音助理的流程為麥克風收音、語音辨識為文字、對話模型產生回覆、語音播出；本筆記同時收錄 Google 助理 SDK 官方文件的硬體與音頻設定步驟。

## AI測試2

```python
import os
import openai
from dotenv import load_dotenv
import time
import speech_recognition as sr
import pyttsx3
import numpy as np
from playsound import playsound
load_dotenv()
openai.api_key = '[已遮蔽]'  # 设置您的 OpenAI API 密钥
engine = pyttsx3.init()
voice = engine.getProperty('voices')[0]
engine.setProperty('voice', voice.id)
engine.setProperty('rate', 140)
name = "小龍"
greetings = ["你好！", "你好啊！", "你好，我是小龍！", "你好，很高興見到你！"]
def listen_and_respond():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("請說話...")
        audio = r.listen(source)
        try:
            text = r.recognize_google(audio, language='zh-TW')
            print("您說：", text)
            if "你好" in text or "你好啊" in text:
                response = np.random.choice(greetings)
                engine.say(response)
                engine.runAndWait()
            else:
                response = openai.Completion.create(
                    engine="text-davinci-003",
                    prompt=text,
                    max_tokens=50
                )
                print("小龍：", response.choices[0].text)
                engine.say(response.choices[0].text)
                engine.runAndWait()
        except sr.UnknownValueError:
            print("抱歉，我無法理解您的語音。")
            engine.say("抱歉，我無法理解您的語音。")
            engine.runAndWait()
        except sr.RequestError:
            print("抱歉，語音識別服務出現了問題。")
            engine.say("抱歉，語音識別服務出現了問題。")
            engine.runAndWait()
while True:
    listen_and_respond()
    time.sleep(1)
    engine.stop()
```

## AI測試1

程式碼與 AI測試2 相同（API 金鑰已遮蔽）。

## 自然語言+語意分析

程式碼與 AI測試2 相同（API 金鑰已遮蔽）。

## GPT

連結：https://www.hwlibre.com/zh-TW/chatgpt-%E5%92%8C-raspberry-pi-%E4%BD%BF%E7%94%A8-ai-%E6%A7%8B%E5%BB%BA%E5%80%8B%E4%BA%BA%E8%AA%9E%E9%9F%B3%E5%8A%A9%E6%89%8B/

ChatGPT 和 Raspberry Pi，AI 語音助手 - www.hwlibre.com

## 設置硬件和網絡訪問

連結：https://developers.google.com/assistant/sdk/guides/library/python/embed/setup

Set Up Hardware and Network Access | Google Assistant SDK for devices | Google Developers - developers.google.com

在開始之前，您需要以下組件：Raspberry Pi 3型號B和電源（請參閱推薦的套件）
注意：要使用Raspberry Pi Zero（或Zero W），請改用Google智能助理服務 。USB麥克風（請參閱推薦）
揚聲器，最好是USB（請參閱推薦的USB 或3.5mm插孔）預先安裝了NOOBS的SD卡。NOOBS是一款操作系統安裝程序，默認情況下包含Raspbian並簡化操作系統設置。
注意：您也可以下載Raspbian並 自己將其寫入 SD卡。您可能還需要USB鍵盤，USB鼠標和帶有HDMI線纜的顯示器。這些簡化了初始硬件設置（並且需要安裝NOOBS）。
您現在將設置硬件並配置網絡訪問權限。

第1步：連接硬件
以下步驟顯示如何連接組件並配置網絡訪問權限。
連接組件並啟動設備：
使用以太網電纜連接Raspberry Pi的以太網端口和路由器的以太網端口。或者將Raspberry Pi連接到鍵盤，鼠標和顯示器（如果您選擇自己設置網絡訪問權限）。
將揚聲器連接到3.5 mm音頻插孔或USB端口。
將USB麥克風連接到其中一個USB端口。
將SD卡插入Raspberry Pi。
將電源插入Raspberry Pi。
確保紅色LED亮起，表明Raspberry Pi通電。

步驟2：配置網絡訪問權限
要配置Raspberry Pi的網絡訪問權限，請使用與同一網絡上的另一台計算機上的Web瀏覽器相同的網絡連接。
如果您選擇使用以太網電纜連接，則無需執行以下步驟。對於無線連接：
如果您的Raspberry Pi尚未啟動，請啟動它。
按 CTRL + ALT + T 打開終端。
使用以下命令打開網絡配置：

```
sudo raspi-config
```

轉到網絡選項。
選擇Wi-Fi。
輸入網絡SSID和密碼。
請確保使用2.4GHz Wi-Fi網絡。將Raspberry Pi設置為使用2.4GHz Wi-Fi網絡。
如果您使用以太網電纜連接，請跳過此步驟。

使用SSH訪問Raspberry Pi：

```
$ ssh pi @ raspberry-pi-ip-address
```

請注意，您需要將raspberry-pi-ip-address替換為Raspberry Pi的IP地址。找到Raspberry Pi的IP地址，方法是將Raspberry Pi連接到鍵盤，鼠標和顯示器並使用終端，或者在路由器的管理頁面中查找。
例如，如果您的Raspberry Pi的IP地址是192.168.1.101，請輸入：

```
$ ssh pi@192.168.1.101
```

密碼：[已遮蔽]
在Raspbian上，pi用戶的默認密碼是[已遮蔽]。您應該立即更改此密碼。
請記住，Raspbian的默認密碼是[已遮蔽]。

第3步：啟用SSH
使用以下命令啟用SSH：

```
sudo raspi-config
```

轉到Interfacing Options。
選擇SSH。
選擇Yes。
選擇Ok。
您現在可以使用SSH訪問Raspberry Pi。

## 配置和測試音頻

連結：https://developers.google.com/assistant/sdk/guides/library/python/embed/audio

Configure and Test the Audio | Google Assistant SDK for devices | Google Developers - developers.google.com

在運行示例之前，您必須在Raspberry Pi上配置音頻系統。找到您的錄音和播放設備。在捕獲硬件設備列表中找到USB麥克風。記下卡號和設備號。

```
arecord -l
```

在播放硬件設備列表中找到您的揚聲器。記下卡號和設備號。請注意，3.5mm插孔通常標有Analog或bcm2835 ALSA（不bcm2835 IEC958/HDMI）。

```
aplay -l
```

.asoundrc在主目錄（/home/pi）中創建一個名為的新文件。確保麥克風和揚聲器具有正確的從屬定義; 使用配置以下，但更換\<card number>和\<device number>與號碼，你在上一步驟中記下。為兩者pcm.mic 和兩者做這個pcm.speaker。

```
pcm.!default {
 type asym
 capture.pcm "mic"
 playback.pcm "speaker"
}
pcm.mic {
 type plug
 slave {
 pcm "hw:<card number>,<device number>"
 }
}
pcm.speaker {
 type plug
 slave {
 pcm "hw:<card number>,<device number>"
 }
}
```

確認錄製和播放工作正常：調整播放音量。alsamixer中 按向上箭頭鍵將播放音量設置為70左右。播放測試聲音（這將是一個人說話）。完成後按Ctrl + C。如果在運行時聽不到任何聲音，請檢查揚聲器連接。

```
揚聲器測試-t wav
```

錄製短片音頻片段。

```
arecord --format = S16_LE --duration = 5 --rate = 16000 --file-type = raw out.raw
```

通過重播來檢查錄音。如果您沒有聽到任何聲音，則可能需要檢查錄音音量alsamixer。

```
aplay --format = S16_LE --rate = 16000 out.raw
```

如果錄製和播放正在工作，那麼您已完成配置音頻。如果不是，請檢查麥克風和揚聲器是否正確連接。如果這不是問題，那麼嘗試使用不同的麥克風或揚聲器。請注意，如果您同時連接了HDMI監視器和3.5毫米插孔揚聲器，則可以播放任何一種音頻。運行以下命令：

```
sudo raspi-config
```

轉至高級選項>音頻並選擇所需的輸出設備。

https://developers.google.com/assistant/sdk/guides/library/python/embed/audio

## 結果

筆記記錄程式的循環流程（聆聽→辨識→聽到「你好」時打招呼回應，否則送交 OpenAI 產生回覆→語音播出），以及音頻設定的測試步驟（arecord 錄音、aplay 重播、alsamixer 調整音量）。未記錄實際辨識準確率、回應延遲或測試結果。

## 小結

本筆記可作為在樹莓派上搭建語音助理的硬體、音頻與程式參考；程式中的 API 金鑰已遮蔽，所用模型 text-davinci-003 為筆記原文所載。

## 參考資料

- ChatGPT 和 Raspberry Pi，AI 語音助手：https://www.hwlibre.com/zh-TW/chatgpt-%E5%92%8C-raspberry-pi-%E4%BD%BF%E7%94%A8-ai-%E6%A7%8B%E5%BB%BA%E5%80%8B%E4%BA%BA%E8%AA%9E%E9%9F%B3%E5%8A%A9%E6%89%8B/（見「GPT」一節）
- Set Up Hardware and Network Access，Google Assistant SDK for devices：https://developers.google.com/assistant/sdk/guides/library/python/embed/setup（見「設置硬件和網絡訪問」一節）
- Configure and Test the Audio，Google Assistant SDK for devices：https://developers.google.com/assistant/sdk/guides/library/python/embed/audio（見「配置和測試音頻」一節）

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["準備硬體"] --> B["連接硬體"]
    B --> C["設定網路"]
    C --> D["啟用 SSH"]
    D --> E["設定音訊"]
    E --> F["測試錄音與播放"]
    F --> G{"錄音播放正常"}
    G -->|否| H["檢查麥克風與揚聲器連接"]
    H --> E
    G -->|是| I["撰寫語音助理程式"]
    I --> J["麥克風聆聽語音"]
    J --> K["語音辨識為文字"]
    K --> L{"聽到你好"}
    L -->|是| M["語音打招呼回應"]
    L -->|否| N["送交 OpenAI 產生回覆"]
    N --> O["語音播出回覆"]
    M --> J
    O --> J
```

```mermaid
mindmap
  root((AI 語音助理))
    硬體準備
      樹莓派 3B
      USB 麥克風
      揚聲器
      SD 卡與電源
    網路設定
      乙太網路
      Wi-Fi 2.4GHz
      SSH 遠端連線
    音訊設定
      arecord 錄音裝置
      aplay 播放裝置
      asoundrc 設定
      alsamixer 音量
    語音程式
      speech_recognition
      pyttsx3 語音合成
      OpenAI 對話
      小龍助理
    參考連結
      ChatGPT 教學
      Google 助理 SDK
```

```mermaid
timeline
    title AI 語音助理開發順序
    section 開發順序
      階段一 : 連接硬體與設定網路
      階段二 : 啟用 SSH 遠端存取
      階段三 : 設定音訊與測試錄放音
      階段四 : 撰寫語音辨識與對話程式
      階段五 : 循環聆聽與語音回應
```
