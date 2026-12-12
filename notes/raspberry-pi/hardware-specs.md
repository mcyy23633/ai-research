# 硬體規格與版本

Raspberry Pi 各型號規格、版本比較、RP2040 Pico、Cluster HAT。

## 摘要

本筆記收錄 Raspberry Pi 各型號規格與版本比較：Pi 4、Pi 3B+ 的處理器與記憶體等規格、RP2040 Pico 的雙核 MicroPython 實作，以及 Cluster HAT 叢集教學連結，共 7 則 Keep 筆記；「resbperry pi5」與「樹梅派版本比較」兩節在原文中無內文。

## 關鍵字

Raspberry Pi 4、Raspberry Pi 3B+、BCM2711、BCM2837B0、RP2040、Pico、Cluster HAT

## 背景

本筆記為 Google Keep 標籤 [硬體]linux-Raspberry Pi 的樹莓派學習筆記之一（2017–2024 年，94 則中的一部分），按主題整理後收錄於 ai-research notes/raspberry-pi/。選型時需比較處理器、記憶體、介面與用途，本筆記整理各型號規格作為選型依據。

## 無標題（ClusterHat Tutorial）

連結：https://medium.com/@dhuck/the-missing-clusterhat-tutorial-45ad2241d738

The Missing ClusterHat Tutorial - medium.com

## Raspberry Pi 4 規格：

處理器： Broadcom BCM2711, Quad core Cortex-A72 (ARM v8) 64-bit SoC @ 1.5GHz （比上代提升了約三倍性能）
記憶體： 1GB/2GB/4GB/8GB LPDDR4-2400 SDRAM
乙太網路： Gigabit Ethernet
無線網路： 2.4GHz 及 5GHz IEEE 802.11ac ，藍牙 5.0 ， BLE
USB： 兩個 USB 3.0 及兩個 USB 2.0 x 2
顯示接口： micro-HDMI x 2 （最高支援 4k 輸出）
其他接口： 雙通道 CSI 鏡頭接口、雙通道 DSI 屏幕接口、 4 針音頻及合成視頻接口
硬件解碼： H.265 （4kp60 解碼、 H264 （1080p60 解碼、 1080p30 解碼）
儲存： Micro SD
電源： 5V ，透過 USB-C 接頭或 GPIO 針頭

連結：https://www.waveshare.net/wiki/AlphaBot2

## 樹莓派3B +規格

CPU：Broadcom BCM2837B0四核A53（ARMv8）64位@ 1.4GHz
GPU：Broadcom Videocore-IV
內存：1GB LPDDR2 SDRAM
網絡：千兆乙太網（通過USB2.0通道，最大吞吐量 300Mbps），2.4GHz和5GHz 雙頻Wi-Fi，支持802.11b / g / n / ac
藍牙：藍牙4.2，低功耗藍牙（BLE）
存儲：Micro-SD
GPIO：40引腳GPIO雙排插針
USB：4個USB2.0接口
視頻輸出：HDMI、DSI顯示接口、CSI攝像頭接口、複合視頻
音頻輸出：3.5mm音頻接口
供電：5V/2.5A DC 通過micro USB或GPIO接口
尺寸：85x56x17mm

## 樹莓派腳位

## RP2040 PICO

連結：

- https://alankrantas.medium.com/%E6%96%BC-raspberry-pi-pico-%E5%AF%A6%E4%BD%9C%E9%9B%99%E6%A0%B8%E5%B9%B3%E8%A1%8C%E9%81%8B%E7%AE%97-%E8%B6%85%E9%A0%BB%E8%87%B3-270-mhz-%E7%9A%84-%E5%BA%B7%E5%A8%81%E7%94%9F%E5%91%BD%E9%81%8A%E6%88%B2-%E4%BD%BF%E7%94%A8-micropython-225293fff32e

  於 Raspberry Pi Pico 實作雙核平行運算、超頻至 270 MHz 的「康威生命遊戲」— — 使用 MicroPython - alankrantas.medium.com

- https://ide.mblock.cc/

  mBlock Block-Based IDE - Coding for Beginners - ide.mblock.cc

## resbperry pi5

## 樹梅派版本比較

## 結果

Pi 4 為 BCM2711 四核 Cortex-A72 1.5GHz、記憶體 1GB／2GB／4GB／8GB、雙 micro-HDMI；Pi 3B+ 為 BCM2837B0 四核 A53 1.4GHz、1GB 記憶體、40 針腳 GPIO；Pico 筆記記載雙核平行運算、超頻至 270 MHz 的康威生命遊戲（MicroPython）。未記錄實測效能數據；「resbperry pi5」與「樹梅派版本比較」兩節無內文可供整理。

## 小結

本筆記提供 Pi 3B+、Pi 4 與 RP2040 Pico 的規格對照，可作為依效能與用途選型的參考；Pi 5 與版本比較兩節尚無內容。

## 參考資料

- The Missing ClusterHat Tutorial：https://medium.com/@dhuck/the-missing-clusterhat-tutorial-45ad2241d738（見「無標題（ClusterHat Tutorial）」一節）
- AlphaBot2（Waveshare Wiki）：https://www.waveshare.net/wiki/AlphaBot2（見「Raspberry Pi 4 規格」一節）
- 於 Raspberry Pi Pico 實作雙核平行運算、超頻至 270 MHz 的「康威生命遊戲」— — 使用 MicroPython：https://alankrantas.medium.com/%E6%96%BC-raspberry-pi-pico-%E5%AF%A6%E4%BD%9C%E9%9B%99%E6%A0%B8%E5%B9%B3%E8%A1%8C%E9%81%8B%E7%AE%97-%E8%B6%85%E9%A0%BB%E8%87%B3-270-mhz-%E7%9A%84-%E5%BA%B7%E5%A8%81%E7%94%9F%E5%91%BD%E9%81%8A%E6%88%B2-%E4%BD%BF%E7%94%A8-micropython-225293fff32e（見「RP2040 PICO」一節）
- mBlock Block-Based IDE：https://ide.mblock.cc/（見「RP2040 PICO」一節）

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["確認使用需求"] --> B["比較各型號規格"]
    B --> C{"需要高效能"}
    C -->|是| D["選擇 Raspberry Pi 4"]
    C -->|否| E{"需要低功耗微控制器"}
    E -->|是| F["選擇 RP2040 Pico"]
    E -->|否| G["選擇 Raspberry Pi 3B+"]
    D --> H["確認記憶體與介面"]
    G --> H
    F --> I["MicroPython 雙核開發"]
    H --> J{"需要叢集運算"}
    J -->|是| K["搭配 Cluster HAT"]
    J -->|否| L["直接使用單板"]
    I --> L
    K --> M["完成選型"]
    L --> M
```

```mermaid
mindmap
  root((硬體規格與版本))
    Raspberry Pi 4
      BCM2711 四核處理器
      1GB 至 8GB 記憶體
      USB-C 供電
      雙 micro-HDMI
    Raspberry Pi 3B+
      BCM2837B0 四核處理器
      1GB 記憶體
      雙頻 Wi-Fi
      40 針腳 GPIO
    RP2040 Pico
      雙核平行運算
      MicroPython
      超頻至 270MHz
    Cluster HAT
      叢集教學
    版本比較
      各型號規格對照
```

```mermaid
timeline
    title 硬體規格研究順序
    section 研究順序
      階段一 : 整理 Pi 3B+ 規格
      階段二 : 整理 Pi 4 規格
      階段三 : 研究 RP2040 Pico
      階段四 : 研究 Cluster HAT 叢集
      階段五 : 各版本比較與選型
```
