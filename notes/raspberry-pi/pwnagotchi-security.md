# Pwnagotchi 與安全工具

Pwnagotchi 設定、Tor 匿名代理、相關工具連結。

## 摘要

本筆記收錄以樹莓派進行安全研究的工具與設定：Pwnagotchi 設定檔、Tor 匿名代理架設，以及 P4wnP1、Flipper Zero 等工具連結，共 6 則 Keep 筆記。

## 關鍵字

Pwnagotchi、Tor、洋蔥網路、iptables、P4wnP1、Flipper Zero、Kali Linux

## 背景

本筆記為 Google Keep 標籤 [硬體]linux-Raspberry Pi 的樹莓派學習筆記之一（2017–2024 年，94 則中的一部分），按主題整理後收錄於 ai-research notes/raspberry-pi/。內容分為 Pwnagotchi 設定、Tor 代理架設與其他安全工具三部分，Tor 一節記錄完整的架設與驗證步驟。

## config.toml

```toml
main.name = "Location"
main.lang = "en"
main.whitelist = [
  "MeshNet"
]
main.plugins.grid.enabled = true
main.plugins.grid.report = true
main.plugins.grid.exclude = [
  "MeshNet"
]
ui.display.enabled  = true
ui.display.type = "waveshare_3"
ui.display.color = "black"
ui.display.enabled = true
ui.web.enabled = true
ui.web.username = "[已遮蔽]"
ui.web.password = "[已遮蔽]"
ai.enabled = true
ai.voice = "女性"
```

## 無標題（Pwnagotchi-new-guerilla-guide）

連結：https://github.com/Xyl0se/Pwnagotchi-new-guerilla-guide

GitHub - Xyl0se/Pwnagotchi-new-guerilla-guide: Updated version of panoptyks 2022 guerilla guide - github.com

## 如何讓樹莓派變成駭客工具

連結：

- https://www.youtube.com/watch?v=cF4qeIpufm4
- https://github.com/RoganDawes/P4wnP1_aloa
- https://github.com/NightRang3r/P4wnP1-A.L.O.A.-Payloads/tree/master/RAW%20HID%20Attacks/Backdoor
- https://www.ruten.com.tw/item/show?21736060377091#qa&p=1
- https://github.com/theb4rt/pizomniatool
- https://www.youtube.com/watch?v=km81ph7pZz8
- https://www.youtube.com/watch?v=VJVso7q-pE0
- https://www.youtube.com/watch?v=puOkriFPVtQ
- https://www.tindie.com/products/binary-6/flipper-zero-raspberry-pi-backpack-kit/
- https://cnx-software.cn/2021/11/15/raspberry-pi-zero-2-w-mini-review/

## Tor 安裝與設定

連結：https://www.ipchicken.com/；https://blog.gtwang.org/iot/raspberry-pi-tor-router-onion-pi-proxy/

樹莓派 Raspberry Pi 架設 Tor 匿名洋蔥網路代理伺服器 - G. T. Wang - blog.gtwang.org

在架設好 WiFi AP 之後，接著安裝 tor 套件：

```
sudo apt-get install tor
```

然後修改 /etc/tor/torrc 設定檔，加入以下設定：

```
Log notice file /var/log/tor/notices.log
VirtualAddrNetwork 10.192.0.0/10
TransPort 10.0.0.1:9040
DNSPort 10.0.0.1:5353
AutomapHostsOnResolve 1
```

接著重新啟動 tor：

```
sudo /etc/init.d/tor restart
```

然後設定 iptables，讓所有來自 eth0 的封包都透過 tor 傳送出去：

```
iptables -t nat -A PREROUTING -i eth0 -p tcp --dport 22 -j REDIRECT --to-ports 22
iptables -t nat -A PREROUTING -i eth0 -p udp --dport 53 -j REDIRECT --to-ports 53
iptables -t nat -A PREROUTING -i eth0 -p tcp --syn -j REDIRECT --to-ports 9040
```

若沒有問題，可以將 iptables 的設定儲存下來：

首先我用一般的 IP 分享器測試，設定好 proxy 之後，可以連上網際網路，但是我用 ipchicken 查詢我的 IP 位址，發現我的 IP 位址是原本的，而不是 tor 的。原因是我在設定 iptables 的時候，eth0 是連接 IP 分享器的，而我將 eth0 的封包都導向 tor，但是我連接 IP 分享器的時候，我的 IP 位址是 192.168.1.101，而 tor 的 IP 位址是 10.192.0.0/10，所以我的 IP 位址是 192.168.1.101，而不是 tor 的。

如果你的路由器沒有支援 NAT，可以在樹莓派中安裝 iptables-persistent 套件，這樣就可以將 iptables 的設定儲存下來，開機後會自動載入。
首先在樹莓派中安裝 iptables-persistent 套件：

```
sudo apt-get install iptables-persistent
```

然後將 /etc/iptables/rules.v4 和 /etc/iptables/rules.v6 的內容刪除，然後將 iptables 的設定儲存下來：
最後可以測試看看，是否可以連上網際網路，並且 IP 位址是否已經變成 tor 的 IP 位址。

## 無標題（YouTube ENaW9UG56GM）

連結：https://www.youtube.com/watch?v=ENaW9UG56GM

How to run Kali Linux GUI on Windows: WSL - www.youtube.com

## 無標題（YouTube dZwbb42pdtg）

連結：https://www.youtube.com/watch?v=dZwbb42pdtg&t=107s

3 Levels of WiFi Hacking - www.youtube.com

## 結果

Tor 架設後以 ipchicken 查詢 IP 驗證，筆記記錄一次驗證未通過的情形（IP 仍為原本位址）並說明原因為 iptables 導流的介面設定；Pwnagotchi 設定檔載明名稱 Location、Waveshare 顯示器、grid 外掛與 AI 語音。未記錄滲透測試結果。

## 小結

本筆記彙整 Pwnagotchi、Tor 與相關安全工具的設定與連結，可作為設定參考；Tor 一節的驗證經驗顯示導流設定需與實際連線介面一致。

## 參考資料

- Pwnagotchi-new-guerilla-guide：https://github.com/Xyl0se/Pwnagotchi-new-guerilla-guide（見「無標題（Pwnagotchi-new-guerilla-guide）」一節）
- P4wnP1_aloa：https://github.com/RoganDawes/P4wnP1_aloa（見「如何讓樹莓派變成駭客工具」一節）
- P4wnP1-A.L.O.A.-Payloads，RAW HID Attacks，Backdoor：https://github.com/NightRang3r/P4wnP1-A.L.O.A.-Payloads/tree/master/RAW%20HID%20Attacks/Backdoor（見同節）
- pizomniatool：https://github.com/theb4rt/pizomniatool（見同節）
- Flipper Zero Raspberry Pi Backpack Kit（Tindie）：https://www.tindie.com/products/binary-6/flipper-zero-raspberry-pi-backpack-kit/（見同節）
- Raspberry Pi Zero 2 W mini review（CNX Software）：https://cnx-software.cn/2021/11/15/raspberry-pi-zero-2-w-mini-review/（見同節）
- 樹莓派 Raspberry Pi 架設 Tor 匿名洋蔥網路代理伺服器：https://blog.gtwang.org/iot/raspberry-pi-tor-router-onion-pi-proxy/（見「Tor 安裝與設定」一節）
- IP 查詢（ipchicken）：https://www.ipchicken.com/（見同節）
- 影片連結（見「如何讓樹莓派變成駭客工具」一節）：https://www.youtube.com/watch?v=cF4qeIpufm4、https://www.youtube.com/watch?v=km81ph7pZz8、https://www.youtube.com/watch?v=VJVso7q-pE0、https://www.youtube.com/watch?v=puOkriFPVtQ
- How to run Kali Linux GUI on Windows: WSL：https://www.youtube.com/watch?v=ENaW9UG56GM（見「無標題（YouTube ENaW9UG56GM）」一節）
- 3 Levels of WiFi Hacking：https://www.youtube.com/watch?v=dZwbb42pdtg&t=107s（見「無標題（YouTube dZwbb42pdtg）」一節）
- 露天拍賣商品連結見「如何讓樹莓派變成駭客工具」一節內文：https://www.ruten.com.tw/item/show?21736060377091#qa&p=1

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["選擇安全工具方向"] --> B{"工具類型"}
    B -->|Pwnagotchi| C["撰寫 config 設定檔"]
    C --> D["設定顯示器與 AI"]
    D --> E["啟用 grid 外掛"]
    B -->|Tor 代理| F["安裝 tor 套件"]
    F --> G["修改 torrc 設定檔"]
    G --> H["設定 iptables 導流"]
    H --> I["重新啟動 tor"]
    I --> J["查詢 IP 驗證匿名"]
    J --> K{"IP 已變成 Tor 位址"}
    K -->|否| L["檢查 iptables 設定"]
    L --> H
    K -->|是| M["儲存 iptables 設定"]
    M --> N["安裝 iptables-persistent"]
    B -->|其他工具| O["研究 P4wnP1 與 Flipper Zero"]
    E --> P["完成設定"]
    N --> P
    O --> P
```

```mermaid
mindmap
  root((Pwnagotchi 與安全工具))
    Pwnagotchi 設定
      config 設定檔
      Waveshare 顯示器
      AI 語音
      grid 外掛
    Tor 匿名代理
      tor 套件
      torrc 設定
      iptables 導流
      IP 驗證
    持久化設定
      iptables-persistent
      開機自動載入
    駭客工具
      P4wnP1
      Flipper Zero
      Kali Linux
    學習資源
      WiFi Hacking
      Guerilla 指南
```

```mermaid
timeline
    title Pwnagotchi 與安全工具研究順序
    section 研究順序
      階段一 : Pwnagotchi 設定檔
      階段二 : 安裝 Tor 套件
      階段三 : 設定 torrc 與 iptables
      階段四 : 驗證 IP 與儲存設定
      階段五 : 進階工具研究
```
