# GPIO 與周邊

GPIO 操作、馬達控制、LCD、紅外線、4G 模組、Arduino 相關。

## 摘要

本筆記收錄樹莓派 GPIO 與周邊裝置的內容：sysfs 的 GPIO 操作、L298N 馬達控制、I2C LCD、紅外線遙控、SIM7600G-H 4G 與 GNSS 模組，以及 Arduino 開發工具鏈，共 7 則 Keep 筆記。

## 關鍵字

GPIO、sysfs、L298N、PWM、I2C、LCD、SIM7600G-H、紅外線、Arduino

## 背景

本筆記為 Google Keep 標籤 [硬體]linux-Raspberry Pi 的樹莓派學習筆記之一（2017–2024 年，94 則中的一部分），按主題整理後收錄於 ai-research notes/raspberry-pi/。周邊裝置依介面分為 GPIO、I2C、序列埠與 4G 模組等類型，各節分別記錄接線、設定與測試步驟。

## GPIO

```
🍓 ll /sys/class/gpio
🍓 echo 4 > /sys/class/gpio/export
🍓 ll /sys/class/gpio
🍓 ll /sys/class/gpio/gpio4
🍓 ll /sys/class/gpio/gpio4/*
🍓 ll -d /sys/class/gpio/gpio4/*
🍓 cat /sys/class/gpio/gpio4/direction
🍓 cat /sys/class/gpio/gpio4/value
🍓 echo out > /sys/class/gpio/gpio4/direction
🍓 echo 1 > /sys/class/gpio/gpio4/value
🍓 echo 0 > /sys/class/gpio/gpio4/value
🍓 echo 4 > /sys/class/gpio/unexport
🍓 ll /sys/class/gpio
```

## SIM7600G-H, 全球通, GNSS定位, M.2版

連結：https://youtu.be/ABnwz-IYzqA?si=xcf1VWkgwUSlEErN

Waveshare SIM7600G-H 4G HAT for Raspberry Pi - Unlock Mobile Connectivity and GPS! - www.youtube.com；SIM7600G-H 4G HAT (B) - Waveshare Wiki - www.waveshare.net

## Arduino相關：

arduino，Arduino軟體開發環境，包括圖形介面下的整合式編輯器、編譯建置工具、燒錄工具、範例程式碼、程式庫。
arduino-mk，makefile可在命令列模式下進行開發。
gcc-avr，AVR微控制器的GCC編譯器。
binutils-avr，AVR微控制器的二進位檔與目的檔處理工具。
avr-libc，AVR微控制器的C語言標準函式庫與標頭檔。
avrdude，AVR微控制器的燒錄工具。
gdb-avr，AVR微控制器的GDB除錯器。
fritzing，電路設計繪製軟體。

## 紅外線控制

連結：

- https://blog.robodock.net/shi-yong-raspberry-pi-zhi-zuo-hong-wai-xian-yao-kong-qi/

  使用 Raspberry Pi 製作紅外線遙控器 - blog.robodock.net

- https://s761111.gitbook.io/raspi-sensor/shu-mei-pai-yu-gong-wai-xian

  樹莓派與紅外線遙控器 | 樹莓派與傳感器 - s761111.gitbook.io

## L298N馬達控制板接線與控制程式

連結：

- http://163.22.166.134/arduino/model/l298n.html
- https://swf.com.tw/?p=564

  L298N馬達控制板接線與控制程式補充 - 超圖解系列圖書 - swf.com.tw

```cpp
// 接收序列埠值的變數
char cmd;
// 設定啟動或停止馬達的參數
// 一開始先設定成「停止」
boolean run = false;
// 左馬達控制設定
const byte LEFT1 = 10;
const byte LEFT2 = 9;
const byte LEFT_PWM = 5;
// 右馬達控制設定
const byte RIGHT1 = 7;
const byte RIGHT2 = 8;
const byte RIGHT_PWM = 6;

void setup() {
  Serial.begin(9600);
  pinMode(LEFT1, OUTPUT);
  pinMode(LEFT2, OUTPUT);
  pinMode(LEFT_PWM, OUTPUT);
  pinMode(RIGHT1, OUTPUT);
  pinMode(RIGHT2, OUTPUT);
  pinMode(RIGHT_PWM, OUTPUT);
}

void loop() {
  if (Serial.available()) {
    cmd = Serial.read();
    if (cmd == 's') {
      run = false;
    } else if (cmd == 'g') {
      run = true;
    }
  }
  if (run) {
    digitalWrite(LEFT1, HIGH);
    digitalWrite(LEFT2, LOW);
    analogWrite(LEFT_PWM, 150);
    digitalWrite(RIGHT1, HIGH);
    digitalWrite(RIGHT2, LOW);
    analogWrite(RIGHT_PWM, 150);
  } else {
    digitalWrite(LEFT1, LOW);
    digitalWrite(LEFT2, LOW);
    analogWrite(LEFT_PWM, 0);
    digitalWrite(RIGHT1, LOW);
    digitalWrite(RIGHT2, LOW);
    analogWrite(RIGHT_PWM, 0);
  }
}
```

## 無標題（the-diy-life）

連結：https://www.the-diy-life.com/diy-raspberry-pi-4-desktop-case-with-oled-stats-display/?fbclid=IwAR1gWu8XtggtDWrRfzrjlMvvS8D6xDbqs58zB7ux6Ze2Kyd0Ev6SCD-lgQ

DIY Raspberry Pi 4 Desktop Case With OLED Stats Display - The DIY Life - www.the-diy-life.com

## 樹梅派+LCD

我們使用 Raspberry Pi 來驅動 16×2 LCD 螢幕。這個專案很容易建立，但是它需要焊接許多跳線並佔用大量 GPIO 端口，這些端口對 Pi 來說是寶貴的資源。

為了節省 GPIO 連接埠資源，在這個專案中，我們將 Pi 與支援 I2C 的 LCD 螢幕連接，該螢幕只有 4 個引腳，如下所示。注意：為了確保專案正常運作，您應該使用帶有新安裝的 Raspbian 作業系統的 MicroSD 卡。

第 1 步：電路連接圖：

步驟 2：使用 raspi-config 實用程式啟用 i2c 在終端機中，鍵入下列命令：

```
sudo raspi-config
```

選擇進階選項 -> I2C -> 啟用 I2C -> 完成 點選完成按鈕後，Pi 將重新啟動

重新啟動 Pi 後，我們需要修改模組的設定檔。在終端機中鍵入以下命令：

```
sudo nano /etc/modules
```

在文件末尾，添加以下兩行：

```
i2c-bcm2708
i2c-dev
```

使用 Ctrl-X，Y，然後按 Enter 儲存檔案

安裝 i2c 工具：

```
sudo apt-get install i2c-tools
```

步驟 3：使用 i2c 工具確定 I2C LCD 的位址 在終端機中，鍵入以下命令：

```
i2cdetect -y 1
```

你應該看到以下輸出：

```
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:          -- -- -- -- -- -- -- -- -- -- -- -- --
10: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
20: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
30: -- -- -- -- -- -- -- -- -- -- -- -- 27 -- -- --
40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
50: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
60: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
70: --
```

如上圖所示，LCD 的位址為 0x27，您的地址可能不同。

步驟 4：下載 LCD 驅動程式 在終端機中，鍵入以下命令：

```
sudo wget http://osoyoo.com/driver/i2clcda.py
sudo wget http://osoyoo.com/driver/i2clcdb.py
wget http://osoyoo.com/driver/i2clcdb.py
```

步驟 5：測試顯示器：

```
sudo python i2clcda.py
```

你應該看到 LCD 上顯示「Hello Word, I an Location」

```
sudo python i2clcdb.py
```

你應該看到 LCD 顯示「Osoyoo.com」

步驟 6：建立你自己的程式

...

連結：https://osoyoo.com/2016/06/01/drive-i2c-lcd-screen-with-raspberry-pi/

Drive i2c LCD Screen with Raspberry Pi - osoyoo.com

## 結果

GPIO 以 gpio4 的匯出、方向設定與數值讀寫為例；I2C LCD 偵測到位址 0x27，測試程式顯示「Hello Word, I an Location」與「Osoyoo.com」（筆記原文）；L298N 以序列埠指令 s/g 啟停左右馬達、PWM 150 驅動。未記錄量測數據。

## 小結

本筆記涵蓋樹莓派常見周邊的接線、設定與測試流程，可作為 GPIO、馬達、顯示與通訊模組實作的參考。

## 參考資料

- Waveshare SIM7600G-H 4G HAT for Raspberry Pi（影片）：https://youtu.be/ABnwz-IYzqA?si=xcf1VWkgwUSlEErN（見「SIM7600G-H」一節）
- 使用 Raspberry Pi 製作紅外線遙控器：https://blog.robodock.net/shi-yong-raspberry-pi-zhi-zuo-hong-wai-xian-yao-kong-qi/（見「紅外線控制」一節）
- 樹莓派與紅外線遙控器：https://s761111.gitbook.io/raspi-sensor/shu-mei-pai-yu-gong-wai-xian（見「紅外線控制」一節）
- L298N 馬達控制板接線與控制程式：http://163.22.166.134/arduino/model/l298n.html（見「L298N馬達控制板接線與控制程式」一節）
- L298N 馬達控制板接線與控制程式補充：https://swf.com.tw/?p=564（見「L298N馬達控制板接線與控制程式」一節）
- DIY Raspberry Pi 4 Desktop Case With OLED Stats Display：https://www.the-diy-life.com/diy-raspberry-pi-4-desktop-case-with-oled-stats-display/?fbclid=IwAR1gWu8XtggtDWrRfzrjlMvvS8D6xDbqs58zB7ux6Ze2Kyd0Ev6SCD-lgQ（見「無標題（the-diy-life）」一節）
- Drive i2c LCD Screen with Raspberry Pi：https://osoyoo.com/2016/06/01/drive-i2c-lcd-screen-with-raspberry-pi/（見「樹梅派+LCD」一節；驅動程式網址見該節內文）

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["選擇周邊裝置"] --> B{"裝置類型"}
    B -->|GPIO| C["匯出 GPIO 腳位"]
    C --> D["設定輸入或輸出方向"]
    D --> E["寫入或讀取值"]
    E --> F["解除匯出腳位"]
    B -->|I2C LCD| G["啟用 I2C"]
    G --> H["偵測 LCD 位址"]
    H --> I["下載 LCD 驅動程式"]
    I --> J["測試顯示畫面"]
    B -->|馬達| K["L298N 接線"]
    K --> L["序列埠傳送指令"]
    L --> M["左右馬達 PWM 轉動"]
    B -->|4G 模組| N["安裝 SIM7600G-H"]
    N --> O["行動連網與 GNSS 定位"]
    B -->|紅外線| P["製作紅外線遙控器"]
```

```mermaid
mindmap
  root((GPIO 與周邊))
    GPIO 操作
      sysfs 匯出腳位
      方向設定
      數值讀寫
    馬達控制
      L298N 控制板
      左右馬達
      PWM 速度
      序列埠指令
    顯示裝置
      I2C LCD 16x2
      OLED 狀態顯示
    通訊模組
      SIM7600G-H 4G
      GNSS 定位
    紅外線
      紅外線遙控器
    Arduino 工具鏈
      Arduino IDE
      avrdude 燒錄
      fritzing 電路圖
```

```mermaid
timeline
    title GPIO 與周邊學習順序
    section 學習順序
      階段一 : GPIO 基本讀寫操作
      階段二 : I2C LCD 連接與測試
      階段三 : L298N 馬達控制
      階段四 : 4G 模組與紅外線遙控
      階段五 : Arduino 開發環境
```
