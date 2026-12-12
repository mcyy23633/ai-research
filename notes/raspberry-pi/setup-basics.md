# 系統安裝與設定

樹莓派燒錄系統之後的基本設定：SD 卡、VNC、root 權限、中文化、開機自動執行、防火牆、密碼重設。

## 摘要

本筆記收錄樹莓派燒錄系統之後的基本設定：SD 卡、VNC 與 SSH、root 權限、中文化與繁體輸入法、apt 套件管理、開機自動執行、防火牆與忘記密碼重設，共 22 則 Keep 筆記。

## 關鍵字

Raspberry Pi、Raspbian、SD 卡、VNC、SSH、root、中文化、開機自動執行、防火牆

## 背景

本筆記為 Google Keep 標籤 [硬體]linux-Raspberry Pi 的樹莓派學習筆記之一（2017–2024 年，94 則中的一部分），按主題整理後收錄於 ai-research notes/raspberry-pi/。內容從燒錄系統後的首次開機設定開始，涵蓋遠端連線、中文環境、權限管理與故障排除。

## 命令終端駭入如所蹤跡

指令前 有個"空白"

## 藍芽原廠密碼

通常都是[已遮蔽]
尤其是arduino模組的

## 安裝大容量的SD卡 樹莓派

- [ ] 系統必須是FAT32
- [ ] 如果不是
- [ ] 請拿硬碟整理工具轉換

## SD卡寫入限制法/解除法

連結：https://www.reneelab.net/remove-memory-card-write-protection.html

## 解析度調整固定

全文為 URL 編碼字串：

```
4%E6%9C%AA%E6%8E%A5%E8%9E%A2%E5%B9%95%E6%99%82vnc%E8%A7%A3%E6%9E%90%E5%BA%A6%E7%84%A1%E6%B3%95%E8%AE%8A%E6%9B%B4%E5%95%8F%E9%A1%8C-bd01837ad6b2
```

解碼後：「4未接螢幕時vnc解析度無法變更問題-bd01837ad6b2」，是一篇 Medium 文章網址的片段。

連結：如何解決樹莓派Pi 4未接螢幕時VNC解析度無法變更問題 - medium.com

## 創 新python文件與使用

1.在命令列上打 nano test.py ，完成後按下ENTER
nano 是一支linux上的文書編輯器，簡單操作就可以建立一份文件，ex:C、shell script、python等等
剛剛的指令就是開啟nano編輯器並創建一份名為 test 的python檔案
接下來我們要使用這份python文件列印出 "HELLOW WORLD TODAY IS　2016-04-21" 的字樣，所以我們必須使用python的程式語言
再編輯器裡面輸入 print("HELLOW WORLD TODAY IS 2016-04-21")
接下來我們必須儲存檔案才能執行列印的動作
儲存檔案方式：按下鍵盤上的Ctrl+O(英文)，會出現提示是否要存成檔名為 test.py 的文件
如果出現提示，直接按下ENTER即可
接著按下Ctrl+X離開nano編輯器
最後我們要來執行這份python文件
執行python文件方式：
1.在命令列上打 python test.py ，完成後按下ENTER
2.若執行成功，會出現執行的結果

連結：Python Hellow world程式範例 · raspberry pi study - k0917158893.gitbooks.io

## 查詢容量

```
$ df -h
```

## 樹莓派VNC

連結：https://kanchengzxdfgcv.blogspot.com/2017/11/raspberry-pi-3-ssh-vnc.html

樹莓派 Raspberry Pi 3 設定 SSH & VNC

## 樹梅派執行python3+openCV

```
source ~/.profile
workon cv
$ python
>>> import cv2
>>> cv2.__version__
```

## sudo錯誤

- [ ] https://codertw.com/%E7%A8%8B%E5%BC%8F%E8%AA%9E%E8%A8%80/414216/

連結：Raspberry Pi: 系統安裝及配置(SSH、ROOT賬號、擴張可用空間、軟體源、IP) - codertw.com

## 超級用戶模式

```
shell sudo su

sudo su
```

## Raspberry Pi USB Camera

```
[安裝fswebcam]
下載安裝fswebcam軟體：
$ sudo apt-get install fswebcam

拍照存成 test.jpg
$ fswebcam test.jpg

拍成的照片，畫質不佳，如果要改變畫質，可以在同目錄下建立conf 檔：
$ vi .fswebcam.conf
設定檔內容如下：
device /dev/video0
input 0
loop 15
skip 20
background
resolution 640x480
set brightness=60%
set contrast=13%
top-banner
font /usr/share/fonts/truetype/msttcorefonts/arial.ttf
title "EvilEye cam-O-tron"
timestamp "%d-%m-%Y %H:%M:%S (%Z)"
jpeg 95
save /home/pi/fswebcam/viewcam.jpg

執行fswebcam結果如下：
```

連結：http://elinux.org/RPi_USB_Webcams

文中另有一組位址：http://192.168.0.107:8081（樹莓派上開啟瀏覽器查看的位址）

## 安裝指令

底下列出的都是Raspbain的套件名，安裝指令是：

```
$ sudo apt-get install 套件名
```

安裝前或許需要先更新套件資料，更新套件資料的指令是：

```
$ sudo apt-get update
```

甚至還要更新升級先前已安裝的套件，升級套件的指令是：

```
$ sudo apt-get upgrade
```

或

```
$ sudo apt-get dist-upgrade
```

查看軟體使用的是：

```
$ dpkg -L 套件名
```

安裝時可參考：https://tw.answers.yahoo.com/question/index?qid=20130912000015KK00403

如果不想花時間一一輸入安裝指令，可以將要安裝的套件名寫在文字檔中，例如在文件夾 /home/pi 底下寫一個名為 install.list 的檔案，內容為：

```
apache2
libreoffice
vim
…..
```

然後使用指令一次安裝全部：

```
$ sudo apt-get install $(cat install.list)
```

移除套件：

```
$ sudo apt-get remove 套件名
```

移除套件與設定檔：

```
$ sudo apt-get purge 套件名
```

或

```
$ sudo apt-get remove --purge 套件名
```

清除已下載的安裝套件：

```
$ sudo apt-get clean
```

只移除舊的、已經下載但不再需要的套件：

```
$ sudo apt-get autoclean
```

移除不再需要的相依套件：

```
$ sudo apt-get autoremove
```

移除設定檔：

```
$ sudo dpkg -P 套件名
```

## Rasipbian（樹莓派）啟用root權限的方法

啟用root
raspbian默認用戶名為pi、密碼為[已遮蔽]（若使用raspi-config修改過密碼，則為修改後的密碼）
默認情況下，root用戶並未啟用，且沒有密碼
當需要root權限時，需要使用sudo執行
若要啟動root賬號，可以使用pi賬戶進行登陸，執行命令

```
sudo passwd root
```

之後設定root密碼

```
sudo passwd --unlock root
```

root賬戶的登陸
若要使用root賬號登錄，必須將root賬戶設置為自動登陸，或者在命令提示符下輸入root賬戶的密碼

```
su root
```

或者

```
sudo su
```

切換root用戶
root賬戶的退出

```
exit
```

或者

```
sudo su pi
```

切換到pi賬戶

## 特殊需求

- [] 默認用戶是pi 密碼為[已遮蔽]
- []
- [] https://www.youtube.com/watch?v=XNVuVBhrVHc

連結：VMware Kali Linux Installation by Lawrence Chong-Tiger - www.youtube.com

## 樹莓派Raspberry Pi 設置中文化系統、繁體輸入法 (速成倉頡、注音 等等)

※安裝前的準備※
確保Pi已連線到網絡 (WiFi / Lan)
確保Pi有良好的散熱 (安裝中文套件時會佔用大量CPU約20分鍾)
※打開 LX終端機 並輸入指令※

```
sudo raspi-config
```

※選擇 4 Localisation Options→Change Locale※
進入選單後，點選空白鍵 選取 zh_TW.Big5、zh_TW.EUC-TW、zh_TW.UTF-8
接著設定預設語言 zh_TW.UTF-8
(操作時使用方向鍵、空白鍵及Tab鍵移動,確定後按Enter)
完成後按Finish。
※開始安裝中文化介面及繁體輸入法※

```
sudo apt-get update
sudo apt-get install fonts-wqy-zenhei
sudo apt-get install ibus ibus-chewing
sudo apt-get install scim scim-tables-zh scim-chewing
```

安裝完成，輸入法設定在Start Menu→偏好設定→SCIM Input Method。

## 基本

- [] https://sites.google.com/site/raspberrypidiy/home/new
- [] pi 密碼為[已遮蔽]

連結：新手必看 - 硬派Pi製作 - sites.google.com

## 樹莓派影像檔

連結：https://downloads.raspberrypi.org/NOOBS_latest

## 基本準備材料

- [] SD 卡
- [] 電源轉接器
- [] HDMI 顯示器
- [] USB滑鼠，鍵盤
- [] 網路線
- [] 主機外殼

## 開機自動執行檔案

連結：https://youyouyou.pixnet.net/blog/post/121502206-%E6%A8%B9%E8%8E%93%E6%B4%BE%E8%87%AA%E5%8B%95%E5%9F%B7%E8%A1%8CPytho%E7%A8%8B%E5%BC%8F%E7%A2%BC

樹莓派自動執行Pytho程式碼 - 夜市小霸王:: 痞客邦

## 樹梅派網路-防火牆

連結：https://dic.vbird.tw/iot_pi/unit03.php

第 03 章 - 樹莓派的網路與防火牆系統 - dic.vbird.tw

## 忘記樹莓派密碼

樹莓派忘記密碼了？ 四步驟重設密碼，收藏之以供不時之需~

第1步：取出SD卡 將樹莓派關機，移除sd卡，插入到你的電腦。

第2步：編輯 cmdline.txt 在PC上開啟SD卡根目錄，啟動部分是可見的，並包含一個名為「cmdline.txt」的檔案。 在編輯器中編輯這個文本，並將下文插入到已有文本的最後 init=/bin/sh

舉個例子，如果原文是這樣的：

```
dwc_otg.lpm_enable=0 console=ttyAMA0,115200 kgdboc=ttyAMA0,115200 console=tty1 root=/dev/mmcblk0p2 rootfstype=ext4 elevator=deadline rootwait
```

那麼編輯後應該是這樣的：

```
dwc_otg.lpm_enable=0 console=ttyAMA0,115200 kgdboc=ttyAMA0,115200 console=tty1 root=/dev/mmcblk0p2 rootfstype=ext4 elevator=deadline rootwait init=/bin/sh
```

第3步：啟動樹莓派 把SD卡插回去，啟動你的樹莓派，在看到命令列提示後，輸入以下命令：

```
mount -o remount, rw /
passwd pi
```

（此時會提示輸入新密碼，畫面顯示：）

```
Enter new UNIX password:
Retype new UNIX password:
passwd: password updated successfully
```

第4步：將系統恢復原狀 執行以下命令：

```
sync
exec /sbin/init
```

最後一步是將系統恢復原狀 在你成功更改密碼後，請不要忘記將其改回原狀。方法非常簡單，在第2步修改的cmdline.txt文件中，刪除你新增的「init=/bin/sh」這部分，然後儲存檔案，再將SD卡插回樹莓派上重新開機。完成這些步驟後你應該可以透過新密碼登錄樹莓派了~

轉自樹莓派實驗室：http://shumeipai.nxez.com/2017/12/12/forgot-the-password-of-raspberry-pi.html

## 結果

筆記記錄忘記密碼的四步驟重設流程（取出 SD 卡、編輯 cmdline.txt 加入 init=/bin/sh、以 passwd pi 重設、還原 cmdline.txt），以及 VNC 解析度、sudo 錯誤等故障排除要點；另記錄以 nano 建立並執行 Python 檔案、fswebcam 拍照與 apt 套件管理的常用指令。未記錄安裝耗時或量測數據。

## 小結

本筆記涵蓋樹莓派從燒錄系統到日常使用的基本設定與故障排除，可作為首次設定與問題排查的操作參考。

## 參考資料

- SD 卡寫入保護解除：https://www.reneelab.net/remove-memory-card-write-protection.html（見「SD卡寫入限制法/解除法」一節）
- 樹莓派 Raspberry Pi 3 設定 SSH & VNC：https://kanchengzxdfgcv.blogspot.com/2017/11/raspberry-pi-3-ssh-vnc.html（見「樹莓派VNC」一節）
- Raspberry Pi: 系統安裝及配置（SSH、ROOT賬號、擴張可用空間、軟體源、IP）：https://codertw.com/%E7%A8%8B%E5%BC%8F%E8%AA%9E%E8%A8%80/414216/（見「sudo錯誤」一節）
- RPi USB Webcams：http://elinux.org/RPi_USB_Webcams（見「Raspberry Pi USB Camera」一節）
- apt 安裝問題（Yahoo 奇摩知識+）：https://tw.answers.yahoo.com/question/index?qid=20130912000015KK00403（見「安裝指令」一節）
- VMware Kali Linux Installation（影片）：https://www.youtube.com/watch?v=XNVuVBhrVHc（見「特殊需求」一節）
- 新手必看 - 硬派Pi製作：https://sites.google.com/site/raspberrypidiy/home/new（見「基本」一節）
- NOOBS 映像檔下載：https://downloads.raspberrypi.org/NOOBS_latest（見「樹莓派影像檔」一節）
- 樹莓派自動執行 Python 程式碼：https://youyouyou.pixnet.net/blog/post/121502206-%E6%A8%B9%E8%8E%93%E6%B4%BE%E8%87%AA%E5%8B%95%E5%9F%B7%E8%A1%8CPytho%E7%A8%8B%E5%BC%8F%E7%A2%BC（見「開機自動執行檔案」一節）
- 第 03 章 - 樹莓派的網路與防火牆系統：https://dic.vbird.tw/iot_pi/unit03.php（見「樹梅派網路-防火牆」一節）
- 忘記樹莓派密碼（轉自樹莓派實驗室）：http://shumeipai.nxez.com/2017/12/12/forgot-the-password-of-raspberry-pi.html（見「忘記樹莓派密碼」一節）
- 另有兩處檔內僅載明標題未載完整連結：Medium 文章「如何解決樹莓派Pi 4未接螢幕時VNC解析度無法變更問題」（見「解析度調整固定」一節）、「Python Hellow world程式範例 · raspberry pi study」（k0917158893.gitbooks.io，見「創 新python文件與使用」一節）

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["準備材料"] --> B["燒錄系統映像"]
    B --> C["SD 卡格式確認"]
    C --> D["開機基本設定"]
    D --> E["設定 VNC 與 SSH"]
    E --> F["中文化與輸入法"]
    F --> G["啟用 root 權限"]
    G --> H["安裝軟體套件"]
    H --> I["設定開機自動執行"]
    I --> J{"遇到問題"}
    J -->|忘記密碼| K["編輯 cmdline 重設密碼"]
    J -->|解析度無法變更| L["調整 VNC 解析度設定"]
    J -->|sudo 錯誤| M["檢查權限設定"]
    J -->|無問題| N["完成設定"]
    K --> N
    L --> N
    M --> N
```

```mermaid
mindmap
  root((系統安裝與設定))
    準備材料
      SD 卡
      電源轉接器
      HDMI 顯示器
      鍵盤滑鼠
      網路線
    系統設定
      SD 卡格式
      VNC 遠端桌面
      SSH 連線
      中文化介面
      繁體輸入法
    權限管理
      root 啟用
      密碼重設
      sudo 使用
    軟體安裝
      apt 套件管理
      Python 與 OpenCV
      USB Camera
    開機自動執行
      自動執行程式
    故障排除
      忘記密碼
      解析度問題
      防火牆
```

```mermaid
timeline
    title 系統安裝與設定順序
    section 設定順序
      階段一 : 準備材料與燒錄系統
      階段二 : 基本設定與遠端連線
      階段三 : 中文化與繁體輸入法
      階段四 : 軟體套件安裝
      階段五 : 開機自動執行
      階段六 : 故障排除與防火牆
```
