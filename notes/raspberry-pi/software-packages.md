# 軟體套件清單

Raspberry Pi 可安裝的軟體套件清單，按用途分類。

## 摘要

本筆記為 Raspberry Pi 可安裝的軟體套件清單，按用途分類：程式語言與開發工具、伺服器、Python 與 GPIO 程式庫、工具類、網路、3D、視訊音訊、音樂、影片、影像、文件、辦公室、deb 套件管理與 Pi 專屬工具，共 25 則 Keep 筆記。

## 關鍵字

軟體套件、apt、Python、RPi.GPIO、伺服器、樹莓派

## 背景

本筆記為 Google Keep 標籤 [硬體]linux-Raspberry Pi 的樹莓派學習筆記之一（2017–2024 年，94 則中的一部分），按主題整理後收錄於 ai-research notes/raspberry-pi/。清單逐項載明套件名稱與用途說明，安裝方式見 setup-basics.md 的 apt 指令一節。

## 雜項、小玩意兒：

cowsay，產生牛的ASCII文字圖案與對話框。
fortune-mod，能亂數給出名言錦句（格言、諷刺、謎題、玩笑），指令fortune。
fortunes，含有更多名言錦句的套件，fortune是fortune cookie（幸運餅乾）的意思。
fortunes-off， 含有令人不快的冒犯性名言錦句。
fortune-zh，含有唐詩三百首與其他，指令fortune-zh。
cmatrix，秀出類似駭客任務的數據流動畫面。
libaa-bin，AAlib是一套ASCII Art程式庫；指令aafire可秀出動態火焰。
bb，ASCII Art動畫展示。
xplanet，產生行星的影像。
xmms2tray，音樂播放器XMMS2的通知列圖示。
gkrellm，系統監控。
conky，系統監控，可於桌面背景秀出資訊。
tuxeyes，眼睛。
x11-apps，X的應用程式。

## 遊戲：

minecraft-pi，Raspberry Pi可免費使用的Minecraft。
ltris，俄羅斯方塊。
pacman，小精靈。
njam，類似小精靈。
xgalaga，射擊遊戲，類似Galaga大蜜蜂與Galaxian小蜜蜂。
pinball，彈珠台。
supertux，企鵝，類似瑪莉歐的橫向捲軸過關遊戲。
sudoku，數獨。
gnome-klotski，華容道。
gpe-othello，黑白棋。
gnuchess，西洋棋，文字介面。
fruit，西洋棋，文字介面。
stockfish，西洋棋，文字介面。
scid，棋譜資料庫，圖形介面。
xboard eboard knights，西洋棋，圖形介面。
gmchess，中國象棋。
mah-jong，麻將。
oolite，太空貿易模擬遊戲。
freedink，RPG遊戲。
wesnoth，回合制策略遊戲。
widelands，即時策略遊戲。
openttd，模擬經營遊戲。
glob2，即時策略遊戲。
freeciv-client-sdl或freeciv-client-gtk，文明帝國類回合制策略遊戲。
freeciv-server，文明帝國類回合制策略遊戲伺服器。
bsdgames，文字介面遊戲包。
ninvaders，太空侵略者，文字介面。
moria，地下城探險。
angband，地下城探險。
crawl，地下城探險。
nethack-console，地下城探險。
scummvm，模擬器，執行LucasArts的冒險遊戲。
beneath-a-steel-sky，scummvm遊戲。
flight-of-the-amazon-queen，scummvm遊戲。
fceu，紅白機模擬器。
stella，Atari 2600模擬器。
frotz，文字冒險遊戲直譯器。
gargoyle-free，文字冒險遊戲直譯器。
kildclient，MUD客戶端。
tintin++，MUD客戶端。
scanmem，記憶體掃描工具。
gameconqueror ，scanmen的GUI介面。

## X Window：

xorg，X.Org的X視窗系統；應另安裝桌面環境。
lxde，桌面環境LXDE。

## 伺服器：

openssh-server，提供SSH伺服器（sshd）。
openssh-client，提供SSH客戶端指令，如ssh、scp、sftp、ssh-keygen等。
ssh，後設套件，依賴於openssh-server與openssh-client。
openssl，OpenSSL的SSL與TLS的實作。
libssl-dev，OpenSSL的開發所需檔案，含程式庫、標頭檔、文件等。
tightvncserver，VNC伺服器。
xrdp，XRDP遠端桌面伺服器。
apache2，Apache伺服器。
php5，PHP語言。
mysql-server，MySQL伺服器。
mysql-client，MySQL客戶端。
php5-mysql，讓PHP能存取MySQL。
phpmyadmin，MySQL網頁管理介面。
wordpress，部落格。
uwsgi，Python網頁程式伺服器。
samba，Windows檔案分享伺服器。
samba-common-bin，Samba的客戶端指令smbclient等。
cups，列印伺服器。

## Python：

python python3，Python版本2與3。
python-dev python3-dev，開發所需檔案，標頭檔、靜態程式庫、等等。
python-serial python-serial，Python程式庫，存取序列埠介面。
python-setuptools python3-setuptools，Python套件管理工具。
python-pip python3-pip，Python套件管理工具。
python-rpi.gpio python3-rpi.gpio，RPi.GPIO程式庫。
python-gpiozero python3-gpiozero，GPIO Zero程式庫。
python-smbus python3-smbus，Python程式庫，存取I2C介面。
python-spidev python3-spidev，Python程式庫，存取SPI介面。
python-imaging python3-imaging，Python影像處理程式庫PIL。
python-sense-hat python3-sense-hat，Sense HAT程式庫。

## 原始碼版本控管：

git，分散式版本控管系統，相關套件有git-man（man說明文件）、git-daemon-run與git-daemon-sysvinit（服務）、git-doc（文件）、git-gui與gitk（圖形化介面）、等等。
git-core，已改名為git。
mercurial，Mercurial分散式版本控管系統。
cvs，CVS版本控管系統。
subversion，Subversion版本控管系統，常簡稱為svn 。

## 程式語言、軟體開發：

oracle-java7-jdk oracle-java8-jdk，Oracle Java。
gcc，GNU C compiler。
g++，GNU C++ compiler。
binutils，組譯器、連結器、目的檔處理工具、等等。
llvm，Low-Level Virtual Machine。
clang，LLVM的C語言家族編譯器前端。
make，GNU Make。
flex，lexical analyzer產生器，類似lex。
bison，parser產生器，類似yacc。
elfutils，ELF格式的工具。
dwarves，DWARF格式除錯資訊的工具。
build-essential，建置Debian套件的所需工具。
libncurses5-dev，ncurses程式庫。
libncursesw5-dev，ncurses程式庫，wide character版。
libpcre3，Perl 5相容正規表達式函式庫，執行時期檔案。
libpcre3-dev，Perl 5相容正規表達式函式庫，開發所需檔案。
zlib1g，壓縮演算法zlib程式庫，執行時期檔案。
zlib1g-dev，壓縮演算法zlib程式庫，開發所需檔案。
bluej，Java IDE。
greenfoot，Java IDE。
geany，輕量型IDE。
scratch，積木式程式語言。
nodered，IBM的Node-RED，視覺編輯器，開發物聯網應用軟體。

## 數學：

octave，GNU Octave數值運算語言，類似MATLAB。
wolfram-engine，Mathematica與Wolfram Language，pi可免費使用。

## 工具類-壓縮：

zip unzip，壓縮／解壓縮zip格式。
bzip2，壓縮／解壓縮bz2格式。
gzip，壓縮／解壓縮gz格式，指令gzip、gunzip。
xz-utils，壓縮／解壓縮xz格式，指令xz、unxz、xzcat、xzgrep等。也能處理較舊的LZMA格式。

## 工具類-終端機：

tmux，終端機多工器，可開出多個終端機介面，分割視窗。
screen，tmux的前輩，可連接序列埠。
minicom，序列通訊工具，文字選單型介面。
synergy，在多台電腦間透過網路共用鍵盤滑鼠。

## 工具類-網路：

wpasupplicant，WPA與WPA2認證客戶端。
wireless-tools，無線網路介面的工具。
wicd-curses，網路介面管理工具，文字選單型介面。
wicd，網路介面管理工具。
wavemon，無線網卡監控工具，訊號強度、封包統計、裝置設定、網路組態。
dnsutils，網域名稱工具，指令dig、nslookup。
nmap，網路掃描探測工具。
mtr，結合ping與traceroute，指令mtr。
fping，一次可ping一堆主機。
netselect，找出最傳輸最快的伺服器，通常會根據ping與traceroute的結果。
wget，經由HTTP(S)與FTP協定從網站抓取檔案，可遞迴抓取。
curl，抓檔工具，支援多種協定。
wireshark，網路封包擷取與分析。

## 工具類-系統：

cpufrequtils，CPU時脈，指令cpufreq-info。
usbutils，USB工具，指令lsusb。
file，猜測判斷找出檔案的格式。

## 字型：

ttf-wqy-microhei，中文字型，文泉驛微米黑WenQuanYi Micro Hei。
ttf-wqy-zenhei，中文字型，文泉驛正黑WenQuanYi Zen Hei。
xfonts-wqy，中文字型，文泉驛點陣宋體WenQuanYi Bitmap Song CJK font。
fonts-arphic-uming，舊名ttf-arphic-uming，中文字型，結合文鼎PL細上海宋與文鼎PL簡報宋，並再擴充。
fonts-arphic-ukai，舊名ttf-arphic-ukai，中文字型，結合文鼎PL中楷與文鼎PL簡中楷，並再擴充。

## 輸入法：

scim scim-tables-zh scim-chewing scim-pinyin，中文輸入法引擎、對照表、注音輸入法、拼音輸入法。
fonts-inconsolata ttf-anonymous-pro ttf-dejavu ttf-bitstream-vera ，好看、清楚的等寬字型，終端機與程式撰寫時必備。

## 編輯器：

nano，文字編輯器，取代Pico。
joe，Joe's Own Editor，文字編輯器。
alpine-pico，文字編輯器Pico，原本是email客戶端pine的編輯器。
jove，Jonathan's Own Version of Emacs，文字編輯器。
vim，Vi IMproved，文字編輯器，功能強大。
emacs，文字編輯器，功能強大。
zile，文字編輯器，也是開發工具箱，含輕量型Emacs引擎Zemacs。

## 網路：

epiphany-browser，為Raspberry Pi最佳化過的瀏覽器。
chromium-browser，瀏覽器Chrome。
rpi-chromium-mods ，rpi的修改。
dillo，一款基本的瀏覽器。
gnash：GNU Gnash，Flash影片播放器。
browser-plugin-gnash，外掛，與gnash一同提供chromium-browser播放YouTube的能力。
iceweasel，瀏覽器Firefox。
midori，瀏覽器。
netsurf，瀏覽器。
qupzilla，瀏覽器。
luakit，瀏覽器，基於WebKit。
links，文字模式的瀏覽器。
w3m，文字模式的瀏覽器，也可在圖形模式下提供圖片。
elinks，文字模式的瀏覽器。
lynx，文字模式的瀏覽器。
alpine，mail客戶端。
pcmanx，BBS瀏覽器。

## 3D：

blender，3D繪圖及渲染軟體。

## 視訊、音訊：

ffmpeg，視訊音訊的編碼解碼、錄製、轉換、串流。過渡套件，應改用libav-tools。
libav-tools，視訊音訊的編碼解碼、錄製、轉換、串流。
icecast2，串流媒體伺服器。streaming media server
motion，視訊監控，可偵測動作變化。

## 音樂：

lxmusic，音樂播放器，介面較簡單輕巧，LXDE圖形介面，底下是xmms2。
xmms2，音樂播放器，主從架構，也有命令列模式的指令。
xmms2-plugin-all，xmms2的所有外掛（附加元件）。
moc，音樂播放，文字選單型介面；注意，其執行檔名是mocp。
alsa-utils，ALSA的工具，指令alsamixer、amixer、aplay、arecord、等等。
audacity，音訊編輯軟體。
lilypond，樂譜。
sonic-pi，寫程式創作音樂，pi專屬。

## 影片：

omxplayer，媒體播放，文字介面，特別為Raspberry Pi打造，運用GPU硬體加速，可供XBMC使用。
mplayer，影片播放，文字介面。
smplayer，mplayer的圖形介面。
vlc，媒體播放器。
mediainfo，解析媒體檔案，文字介面。
mediainfo-gui，mediainfo的圖形介面。

## 影像：

gimp，影像處理軟體，媲美PhotoShop。
inkscape，向量繪圖軟體。
shutter，抓圖軟體。
scrot，抓圖軟體，在文字介面下指令。
xscreensaver，螢幕保護程式與鎖住螢幕。
imagemagick，編輯、轉換、存取各種格式的圖檔，有命令列指令與圖形介面。
fbi，frame buffer image檢視工具，在主控台下顯示圖檔。
fim，以fbi為基礎增強許多功能，可看圖、也可轉成ASCII形式輸出。

## 文件：

evince，文件閱覽器，支援PDF、PostScript、DVI、XPS、DjVu等，本為GNOME而設計。

okular，文件閱覽器，支援PDF、PostScript、DVI、XPS、DjVu、CHM、EPUB等，本為KDE而設計，取代kpdf、KGhostView等軟體。

xpdf，文件閱覽器，支援PDF、PostScript、EPS、XPS、DjVu、DVI等格式，介面老舊。

## 辦公室：

libreoffice，辦公室軟體LibreOffice（OpenOffice.org），文書處理、試算表、投影片、資料庫、向量繪圖、數學方程式。openoffice.org已被libreoffice取代。

abiword，AbiWord文書處理軟體。

gnumeric，Gnumeric試算表軟體。

scribus，頁面排版設計軟體，類似Adobe InDesign。

連結：http://openoffice.org

## deb套件管理：

dpkg，Debian套件管理系統的基礎，指令「dpkg --get-selections」可列出所有已安裝套件。

apt，較高階的指令，如apt-get、apt-cache等。

aptitude，文字介面選單模式。

synaptic，圖形介面，。

## Raspberry Pi專屬：

raspi-config，初始設定工具。

rpi-update，韌體更新工具。

raspberrypi-ui-mods raspberrypi-net-mods，使用介面與相關元件的改進。

pi-package，套件管理，圖形介面，修改自Gnome Package。

python-sense-emu python3-sense-emu python-sense-emu-doc sense-emu-tools，Sense HAT模擬器。

## 結果

本筆記為清單性質，逐項載明套件名稱與用途說明，未記錄安裝或使用結果；部分套件在原文中註明已改名或被取代（如 git-core 已改名為 git、ffmpeg 為過渡套件應改用 libav-tools、openoffice.org 已被 libreoffice 取代）。

## 小結

本筆記可作為依用途挑選樹莓派軟體套件的分類參考，實際安裝以 apt 套件管理為準。

## 參考資料

- http://openoffice.org（見「辦公室」一節；檔內唯一連結）

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["確認使用需求"] --> B["依用途分類挑選套件"]
    B --> C["更新套件清單"]
    C --> D["安裝套件"]
    D --> E{"安裝成功"}
    E -->|否| F["更新升級後重試"]
    F --> D
    E -->|是| G{"套件類別"}
    G -->|開發| H["編譯器與版本控管"]
    G -->|伺服器| I["SSH 與網頁伺服器"]
    G -->|影音| J["播放器與影像處理"]
    G -->|遊戲| K["遊戲與模擬器"]
    G -->|系統| L["監控與網路工具"]
    H --> M["開始使用"]
    I --> M
    J --> M
    K --> M
    L --> M
```

```mermaid
mindmap
  root((軟體套件清單))
    雜項小玩意
      cowsay
      fortune
      cmatrix
    遊戲
      minecraft-pi
      模擬器
      西洋棋
    伺服器
      openssh
      apache2
      mysql
      samba
    Python
      python3
      RPi.GPIO
      gpiozero
    開發工具
      gcc 與 git
      Java
      Node-RED
    工具類
      壓縮工具
      終端機多工
      網路工具
    影音影像
      ffmpeg
      vlc
      gimp
    辦公室
      libreoffice
    Pi 專屬
      raspi-config
      rpi-update
```

```mermaid
timeline
    title 軟體套件整理順序
    section 整理順序
      階段一 : 基礎工具與編輯器
      階段二 : Python 與開發環境
      階段三 : 伺服器套件
      階段四 : 影音與影像軟體
      階段五 : 遊戲與娛樂
      階段六 : Pi 專屬工具
```
