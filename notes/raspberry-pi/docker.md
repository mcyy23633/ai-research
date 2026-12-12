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
{ "insecure-registries" : [ "123.192.211.135:80" ] }
# 安裝完畢後，再試試看 docker pull 是否成功
🍓 docker pull registry.gitlab.com
🍓 docker pull 123.192.211.135:80/tensorflow_arm:1.0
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
