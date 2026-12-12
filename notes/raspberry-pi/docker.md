# Docker

樹莓派上安裝 Docker、設定 daemon、私有 registry、移除。

## docker

連結：https://get.docker.com/

```
# 剛燒錄好系統時，底下可以不用做
# 移除 舊的版本、非官方的版本：🍓 sudo apt remove  docker.io containerd runc
# 剛燒錄好系統時，底下可以不用做
# 更新 及 套件升級：🍓 sudo apt-get update && sudo apt upgrade
# 安裝 docker：
🍓 sudo apt-get update && ( curl -sSL https://get.docker.com/ | sh )
# ===================================================
# 安裝好之後，檢查 docker 、containerd 服務（daemon 精靈、守護神）：
🍓 systemctl status docker
🍓 systemctl status containerd
🍓 sudo systemctl restart docker
# 確認Docker版本:
🍓 docker -v
# 檢查 docker daemon 是否成功執行:
🍓 sudo docker ps -a
# 將自己加到 docker 群組：
🍓 sudo usermod -aG docker $USER
# 啟動 docker 容器：
🍓 sudo docker run hello-world
# 啟動 docker：
🍓 sudo systemctl start docker
🍓 sudo systemctl enable docker
# 最後重開機一次：
🍓 sudo reboot
# 再重新登入 rpi
```

## docker-install

連結：https://get.docker.com/

安裝步驟與上面 docker 相同，另加 daemon.json、私有 registry、錯誤排除與移除：

```
# 新增 "daemmon.json" 檔案：
🍓 sudo nano /etc/docker/daemon.json
{ "insecure-registries" : [ "[已遮蔽]" ] }
# 安裝完畢後，再試試看 docker pull 是否成功
🍓 docker pull registry.gitlab.com
🍓 docker pull [已遮蔽]/tensorflow_arm:1.0
# 錯誤：
"Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?"
# 使用者：
🍓 cat /etc/passwd
# 改使用者密碼：
🍓 passwd
# 移除 Docker：
🍓 sudo apt purge docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin docker-ce-rootless-extras
🍓 sudo rm -rf /var/lib/docker
🍓 sudo rm -rf /var/lib/containerd
```

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["移除舊版 Docker"] --> B["更新套件"]
    B --> C["安裝 Docker"]
    C --> D["檢查 Docker 服務"]
    D --> E{"daemon 正常運作"}
    E -->|否| F["重新啟動 Docker 服務"]
    F --> D
    E -->|是| G["確認 Docker 版本"]
    G --> H["加入 docker 群組"]
    H --> I["執行 hello-world 測試"]
    I --> J["設定開機自動啟動"]
    J --> K["重開機並重新登入"]
    K --> L{"需要私有 registry"}
    L -->|是| M["撰寫 daemon 設定檔"]
    M --> N["測試 docker pull"]
    L -->|否| O["完成"]
    N --> O
    P["移除 Docker"] --> Q["清除容器與映像資料"]
```

```mermaid
mindmap
  root((Docker))
    安裝
      移除舊版套件
      更新套件清單
      官方安裝指令碼
    驗證
      systemctl 狀態
      docker 版本
      docker ps
      hello-world 測試
    設定
      daemon 設定檔
      私有 registry
      docker pull 測試
    管理
      加入 docker 群組
      開機自動啟動
      重開機
    移除
      apt purge 套件
      刪除資料目錄
```

```mermaid
timeline
    title Docker 安裝與設定順序
    section 開發順序
      階段一 : 移除舊版並更新套件
      階段二 : 安裝 Docker
      階段三 : 檢查 daemon 與版本
      階段四 : 設定 daemon 與私有 registry
      階段五 : 測試容器與開機自啟
      階段六 : 需要時移除 Docker
```
