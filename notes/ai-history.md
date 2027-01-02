# AI 的進化史

AI 不是突然出現的，而是經過好幾波熱潮和低谷，才走到現在的樣子。這篇把每一階段寫詳細一點，重點是：當時為什麼紅、後來為什麼卡住、又靠什麼突破。

## 摘要

本篇以六個時期梳理 AI 從 1950 年至今的發展：1. 1950–1956 起點（圖靈測試、達特茅斯會議、感知器）；2. 1960–1980 第一次熱潮與第一次寒冬（ELIZA、SHRDLU、專家系統）；3. 1986–2011 神經網路慢慢回來（反向傳播、CNN、ImageNet、深藍、Watson）；4. 2012–2016 深度學習爆發（AlexNet、GAN、ResNet、AlphaGo）；5. 2017–2022 語言模型時代（Transformer、BERT、GPT-3、ChatGPT）；6. 2023–現在多模態、Agent 與邊緣 AI（GPT-4、LLaMA、RAG、Agent、Thor 邊緣 AI、人形機器人量產）。每段結構相同：故事 → 圖片和描述 → 範例程式碼 → 數學函式 → 學術論文參考；文末一句話總結為：AI 的進化是「算力、資料、演算法」三個條件輪流到位，每到位一次就往前跳一大步。

## 關鍵字

AI 進化史、圖靈測試、感知器、專家系統、反向傳播、卷積神經網路、深度學習、Transformer、大語言模型、RAG、AI Agent、邊緣 AI、VLA、人形機器人

## 背景

本篇為 ai-research 的 AI 發展史筆記，目的在於把 AI 每一階段「當時為什麼紅、後來為什麼卡住、又靠什麼突破」寫清楚，而不只是列出事件與年份。內容涵蓋 1950 年圖靈測試至 2026 年 12 月的人形機器人量產；其中 2025–2026 年新進展的日期與事實以各廠商公告與報導為準（見第六期「學術論文參考」）。本篇另有 60 秒影片版，六個時期各 10 秒，中文旁白，見「影片版」一節。

## 本篇內容

| 時期 | 主題 | 一句話 |
| --- | --- | --- |
| 1. 1950–1956 | 起點 | 圖靈測試、達特茅斯會議、感知器，AI 正式成為一個研究領域 |
| 2. 1960–1980 | 第一次熱潮與第一次寒冬 | ELIZA、SHRDLU、專家系統，樂觀之後是經費縮水 |
| 3. 1986–2011 | 神經網路慢慢回來 | 反向傳播、CNN、ImageNet、深藍、Watson |
| 4. 2012–2016 | 深度學習爆發 | AlexNet、GAN、ResNet、AlphaGo |
| 5. 2017–2022 | 語言模型時代 | Transformer、BERT、GPT-3、ChatGPT |
| 6. 2023–現在 | 多模態、Agent 與邊緣 AI | GPT-4、LLaMA、RAG、Agent、Thor 邊緣 AI、人形機器人量產 |

每一段的結構都一樣：故事 → 圖片和描述 → 範例程式碼 → 數學函式 → 學術論文參考。

## 影片版


https://github.com/user-attachments/assets/15c039d8-47cb-41f6-a0e1-6163db2a0948


這篇筆記有 60 秒的影片版，六個時期各 10 秒，中文旁白：[觀看 AI 進化史影片](../videos/ai-history-video.mp4)

## 1. 1950–1956：起點

![1950–1956：AI 的起點](images/01-1950s.webp)

*圖 1 說明：泛黃的 1950 年代研究室，一整面牆都是裝著磁帶捲軸和真空管的大型電腦。一位穿著當時服裝的研究者坐在書桌前沉思，桌上攤著畫滿網路節點的筆記，牆上貼著一個大大的問號，象徵圖靈測試提出的核心問題：機器能不能思考？*

### 圖靈測試（1950）

圖靈（Alan Turing）在 1950 年的論文〈Computing Machinery and Intelligence〉提出一個問題：機器能不能思考？他把問題換成一個可以測試的形式，也就是後來的圖靈測試：如果一個人在文字對話中，分不出對方是人還是機器，就可以說機器通過了測試。

這件事的重要性不在於答案，而在於它把「智慧」變成一個可以討論、可以測試的工程問題，而不是純哲學問題。

### 達特茅斯會議（1956）

1956 年夏天，約翰・麥卡錫（John McCarthy）、馬文・明斯基（Marvin Minsky）、克勞德・夏農（Claude Shannon）等人在美國達特茅斯學院開會，正式提出「人工智慧」（Artificial Intelligence）這個詞。

當時的共識很樂觀：智慧的每一個面向，理論上都可以用程式描述出來，二十年內應該可以做出來。這個樂觀，後來被現實狠狠打臉，但也開啟了 AI 作為一個正式研究領域的時代。

### 早期成果

- **1956 年**：Logic Theorist，紐厄爾（Allen Newell）和司馬賀（Herbert Simon）做的程式，可以證明數學定理，被視為第一個 AI 程式。
- **1957 年**：感知器（Perceptron），羅森布拉特（Frank Rosenblatt）提出的單層神經網路，可以學會簡單的分類，是神經網路的起點。
- **1958 年**：LISP 語言出現，成為早期 AI 研究的主要工具。

當時的 AI 主要靠手寫規則和邏輯推理，在棋盤遊戲、定理證明這種規則清楚的問題上表現不錯。

### 範例程式碼：簡單的規則對話

1950 年代的思路：用關鍵字規則回話，這是 ELIZA 的雛形，程式沒有真正理解意思，只是照規則回應。

```python
def reply(text):
    if "你好" in text:
        return "你好，你今天好嗎？"
    if "名字" in text:
        return "我是早期的對話程式，我沒有真正理解你的意思。"
    return "可以再說清楚一點嗎？"

print(reply("你好"))
print(reply("你的名字是？"))
```

### 數學函式

這個時期還沒有深度學習的數學，核心是感知器的線性分類：

$$ y = \begin{cases} 1 & \mathbf{w} \cdot \mathbf{x} + b > 0 \\ 0 & \text{否則} \end{cases} $$

其中 $\mathbf{w}$ 是權重，$\mathbf{x}$ 是輸入，$b$ 是偏置。圖靈測試本身沒有公式，它是一個用對話來判斷智慧的實驗設計。

### 學術論文參考

- Turing, A. M. (1950). Computing Machinery and Intelligence. *Mind*, 59(236), 433–460.
- McCarthy, J., Minsky, M. L., Rochester, N., & Shannon, C. E. (1955). A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence.
- Rosenblatt, F. (1958). The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain. *Psychological Review*, 65(6), 386–408.

## 2. 1960–1980：第一次熱潮與第一次寒冬

![1960–1980：第一次熱潮與第一次寒冬](images/02-1960-1980.webp)

*圖 2 說明：冷色調的 1970 年代主機房，兩排大型主機櫃上亮著紅黃綠的指示燈。一位研究者坐在桌前，低頭在大幅紙上畫流程圖，桌邊還疊著一堆文件。畫面安靜又帶點冷清，對應專家系統時代的氣氛：機器很大、規則很多，但進展開始放慢，AI 寒冬正在來臨。*

### 早期樂觀

1960 年代，很多人相信機器翻譯很快就能取代人工翻譯，電腦很快就能理解人類語言。

- **1966 年**：ELIZA，魏澤鮑姆（Joseph Weizenbaum）做的聊天程式，用簡單的句型轉換就能讓人覺得它在「傾聽」，是最早讓一般人感受到對話 AI 的例子。
- **1968–1970 年**：SHRDLU，溫諾格拉德（Terry Winograd）的程式，可以在一個積木世界裡理解指令、回答問題，展示了語言和推理結合的可能。

### 為什麼卡住

問題是，現實世界沒有積木世界那麼乾淨。機器翻譯遇到一詞多義、文化背景就出錯；常識推理需要的知識量大到寫不完；當時的電腦算力也遠遠不夠。

- **1969 年**：明斯基和派普特（Seymour Papert）的書指出感知器的限制，神經網路研究大幅降溫。
- **1973 年**：英國的萊特希爾報告（Lighthill Report）批評 AI 研究成果不如預期，英國大幅削減經費。
- **1970 年代**：第一次 AI 寒冬，美國的經費也跟著縮水，很多研究者轉行或改做別的題目。

### 專家系統（1980 年代）

寒冬之後，AI 靠專家系統回來了一次。做法是把某個領域專家的知識寫成一條條規則，讓程式在那個窄領域裡做判斷。

- **MYCIN**：1970 年代史丹佛做的醫療診斷系統，可以幫忙判斷細菌感染和建議抗生素。
- **XCON**：1980 年 DEC 公司用的系統，幫客戶配置電腦訂單，省下大量人力。

專家系統在特定場景真的有用，但缺點也很明顯：規則要人工一條條寫，維護成本高，遇到規則沒寫到的情況就完全不會處理，也學不到新東西。1980 年代末，專用硬體 Lisp 機器被通用電腦打敗，經費又縮水，進入第二次寒冬。

### 範例程式碼：專家系統的 if-then 規則

專家系統的核心就是人工寫好的規則，症狀對上規則就給出結論，對不上就無法判斷。

```python
def diagnose(symptoms):
    if "發燒" in symptoms and "咳嗽" in symptoms:
        return "可能是流感，建議多休息"
    if "發燒" in symptoms and "喉嚨痛" in symptoms:
        return "可能是感冒，建議看醫生"
    return "症狀不在規則裡，無法判斷"

print(diagnose(["發燒", "咳嗽"]))
```

### 數學函式

專家系統靠邏輯規則和機率推理，常用的是貝氏定理：

$$ P(A|B) = \frac{P(B|A)P(A)}{P(B)} $$

規則本身可以寫成命題邏輯，例如 $p \land q \rightarrow r$，意思是「如果 p 且 q 成立，則推論 r」。MYCIN 還用了確定性因子（Certainty Factor）來表示一條規則有多可信，範圍在 -1 到 1 之間。

### 學術論文參考

- Weizenbaum, J. (1966). ELIZA — A Computer Program for the Study of Natural Language Communication Between Man and Machine. *Communications of the ACM*, 9(1), 36–45.
- Winograd, T. (1972). *Understanding Natural Language*. Academic Press.（SHRDLU）
- Shortliffe, E. H. (1976). *Computer-Based Medical Consultations: MYCIN*. Elsevier.
- Buchanan, B. G., & Shortliffe, E. H. (1984). *Rule-Based Expert Systems: The MYCIN Experiments of the Stanford Heuristic Programming Project*. Addison-Wesley.
- Lighthill, J. (1973). Artificial Intelligence: A General Survey. *Science Research Council, UK*.（萊特希爾報告）

## 3. 1986–2011：神經網路慢慢回來

![1986–2011：神經網路慢慢回來](images/03-1986-2011.webp)

*圖 3 說明：1990 年代的辦公室，一台 CRT 螢幕顯示著西洋棋棋盤，桌上也擺著一副真的西洋棋。一位戴眼鏡的研究者托著下巴思考，身後浮現發著藍光的神經網路節點圖。棋盤代表深藍擊敗人類棋王的標誌性事件，藍色網路則代表反向傳播和神經網路的回歸。*

### 關鍵突破

- **1986 年**：反向傳播（Backpropagation）普及，魯梅爾哈特（David Rumelhart）、辛頓（Geoffrey Hinton）等人讓多層神經網路可以有效訓練，解決了感知器時代學不會複雜問題的困境。
- **1989 年、1998 年**：勒昆（Yann LeCun）提出卷積神經網路（CNN），1998 年的 LeNet-5 可以辨識手寫數字，後來成為影像辨識的基礎。
- **1990 年代**：支援向量機（SVM）、隨機森林等機器學習方法成熟，在很多實務問題上比手寫規則更準。

### 算力和資料開始到位

這段時間 AI 沒有大爆發，但有兩個條件在默默累積：

1. **算力**：GPU 從遊戲顯示卡變成可以拿來做通用運算的工具。
2. **資料**：網際網路普及，圖片、文字資料量暴增。2009 年，李飛飛團隊建立 ImageNet，收錄超過 1400 萬張標註圖片，成為後來深度學習的訓練場。

### 標誌性事件

- **1997 年**：IBM 深藍（Deep Blue）擊敗西洋棋世界冠軍卡斯帕羅夫，第一次有電腦在正式比賽擊敗人類棋王。
- **2011 年**：IBM Watson 在益智問答節目 Jeopardy! 獲勝，要在幾秒內理解自然語言問題、從大量資料找答案，展示了語言理解的進步。

### 範例程式碼：感知器

最簡單的神經網路，用幾行程式學會 AND 邏輯，權重會在每次答錯時自己調整。

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 0, 0, 1])  # AND
w = np.zeros(2)
b = 0

for _ in range(10):
    for xi, yi in zip(X, y):
        pred = 1 if np.dot(w, xi) + b > 0 else 0
        w += (yi - pred) * xi
        b += yi - pred

print("w:", w, "b:", b)
print([1 if np.dot(w, xi) + b > 0 else 0 for xi in X])
```

### 數學函式

反向傳播的關鍵是梯度下降和損失函數。常用的激活函數和更新規則：

$$ \sigma(z) = \frac{1}{1 + e^{-z}} $$

$$ L = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2 $$

$$ w \leftarrow w - \eta \frac{\partial L}{\partial w} $$

其中 $\sigma$ 是 sigmoid 函數，$L$ 是均方誤差，$\eta$ 是學習率。卷積運算則是把一個小濾波器滑過整張圖片，抓出邊緣、紋理等特徵。

### 學術論文參考

- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning Representations by Back-Propagating Errors. *Nature*, 323, 533–536.
- LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-Based Learning Applied to Document Recognition. *Proceedings of the IEEE*, 86(11), 2278–2324.（LeNet-5）
- Cortes, C., & Vapnik, V. (1995). Support-Vector Networks. *Machine Learning*, 20, 273–297.
- Campbell, M., Hoane, A. J., & Hsu, F. (2002). Deep Blue. *Artificial Intelligence*, 134(1–2), 57–83.

## 4. 2012–2016：深度學習爆發

![2012–2016：深度學習爆發](images/04-2012-2016.webp)

*圖 4 說明：前景是一副圍棋棋盤，黑白棋子已經下了不少，背景是現代科技實驗室，空中浮現一個發著藍綠光的全像神經網路圖。圍棋代表 AlphaGo 擊敗李世乭，全像網路代表深度學習成為主流，整體色調從前幾張的懷舊、冷清，轉成明亮的藍綠色，象徵 AI 進入爆發期。*

### AlexNet（2012）

2012 年，克里澤夫斯基（Alex Krizhevsky）等人的 AlexNet 在 ImageNet 影像辨識比賽中，把錯誤率從 26% 降到 15.3%，大幅領先第二名。這是深度學習的分水嶺，從此之後影像辨識幾乎全面改用深度神經網路。

關鍵做法是：深層卷積網路 + ReLU 激活函數 + Dropout 防止過擬合 + 用 GPU 訓練。

### 模型越來越深、越來越會生成

- **2014 年**：GAN（生成對抗網路），古德費洛（Ian Goodfellow）提出，讓兩個網路互相對抗來生成圖片，後來成為影像生成的主流思路。
- **2015 年**：ResNet（殘差網路），何愷明等人用殘差連接解決深層網路訓練困難的問題，讓上百層的網路可以訓練。
- **2014–2015 年**：VGG、GoogLeNet 等架構出現，影像辨識的準確率持續提升。

### AlphaGo（2016）

2016 年，DeepMind 的 AlphaGo 以 4 比 1 擊敗圍棋棋手李世乭。圍棋的變化數比西洋棋大得多，傳統搜尋方法算不完，AlphaGo 靠深度學習學棋譜、再用強化學習自我對弈來提升。

這件事的意義是：AI 不只會記規則，還能從大量對弈中學到人類棋手也說不清楚的直覺。2017 年的 AlphaGo Zero 更進一步，完全不學人類棋譜，只靠自我對弈就超越前一版。

### 範例程式碼：PyTorch 簡單 CNN

AlexNet 的簡化版：兩層卷積加池化，再接全連接層做分類，輸入是 32x32 的彩色圖片。

```python
import torch.nn as nn

class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(), nn.Linear(64 * 8 * 8, 10)
        )

    def forward(self, x):
        return self.classifier(self.features(x))

model = SimpleCNN()
print(model)
```

### 數學函式

深度學習常用的函數：

$$ \text{ReLU}(x) = \max(0, x) $$

$$ \text{softmax}(z_i) = \frac{e^{z_i}}{\sum_j e^{z_j}} $$

$$ L = -\sum_i y_i \log \hat{y}_i $$

ResNet 的殘差連接：

$$ y = F(x) + x $$

GAN 的對抗目標：

$$ \min_G \max_D V(D, G) = \mathbb{E}_{x}[\log D(x)] + \mathbb{E}_{z}[\log(1 - D(G(z)))] $$

### 學術論文參考

- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet Classification with Deep Convolutional Neural Networks. *Advances in Neural Information Processing Systems*, 25.（AlexNet）
- Goodfellow, I. J., et al. (2014). Generative Adversarial Nets. *Advances in Neural Information Processing Systems*, 27.（GAN）
- He, K., Zhang, X., Ren, S., & Sun, J. (2016). Deep Residual Learning for Image Recognition. *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition*, 770–778.（ResNet）
- Silver, D., et al. (2016). Mastering the Game of Go with Deep Neural Networks and Tree Search. *Nature*, 529, 484–489.（AlphaGo）

## 5. 2017–2022：語言模型時代

![2017–2022：語言模型時代](images/05-2017-2022.webp)

*圖 5 說明：夜晚的辦公室，一位研究者對著顯示聊天視窗的螢幕，牆上浮現發著光的 Transformer 注意力網路，字與字之間以線條相連，象徵語言模型靠注意力機制理解整段文字。*

### Transformer（2017）

2017 年，Google 的論文〈Attention Is All You Need〉提出 Transformer 架構，用自注意力機制（Self-Attention）取代循環結構，讓模型可以一次看完整段文字、平行訓練。

這篇論文幾乎是後來所有大語言模型的起點，BERT、GPT、T5、LLaMA 全部都是 Transformer 的變形。

### 預訓練 + 微調

- **2018 年**：BERT，Google 提出，預訓練一個語言模型，再針對不同任務微調，成為自然語言處理的標準做法。
- **2019 年**：GPT-2，OpenAI 展示更大的語言模型可以寫出連貫的文章。
- **2020 年**：GPT-3，1750 億參數，幾乎不用微調，只靠給幾個範例就能做翻譯、寫程式、問答，展示了「規模本身就是一種能力」。
- **2021 年**：CLIP、DALL·E，OpenAI 把文字和影像連起來，模型可以看圖寫文、看文生圖。

### ChatGPT（2022）

2022 年 11 月 30 日，ChatGPT 上線。它在 GPT-3.5 的基礎上加了人類回饋強化學習（RLHF），讓回答更符合人類的期待。

上線兩個月就破億使用者，是史上成長最快的消費產品之一。AI 從此不只是研究工具，變成一般人每天會用的產品，也讓「提示詞」、「AI 寫程式」、「AI 客服」變成日常話題。

2022 年 8 月，Stable Diffusion 開源，讓一般人也可以在自己的電腦上生成圖片，生成式 AI 正式進入大眾視野。

### 範例程式碼：自注意力機制

Transformer 的核心就是自注意力：每個字都會看其他字，決定自己要多注意誰。

```python
import torch
import torch.nn.functional as F

def self_attention(x, Wq, Wk, Wv):
    Q, K, V = x @ Wq, x @ Wk, x @ Wv
    scores = Q @ K.T / (K.shape[-1] ** 0.5)
    weights = F.softmax(scores, dim=-1)
    return weights @ V

# 實際使用時，通常直接用 Hugging Face 跑現成的模型：
# from transformers import pipeline
# generator = pipeline("text-generation", model="gpt2")
# print(generator("AI 的未來是", max_length=30))
```

### 數學函式

Transformer 的核心公式是縮放點積注意力：

$$ \text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right) V $$

其中 $Q$、$K$、$V$ 分別是查詢、鍵、值矩陣，$d_k$ 是鍵的維度，除以 $\sqrt{d_k}$ 是為了避免點積太大、梯度消失。語言模型的規模定律大致是：損失隨參數量 $N$ 增加而下降，$L(N) \propto N^{-\alpha}$。

### 學術論文參考

- Vaswani, A., et al. (2017). Attention Is All You Need. *Advances in Neural Information Processing Systems*, 30.（Transformer）
- Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). BERT: Pre-Training of Deep Bidirectional Transformers for Language Understanding. *Proceedings of NAACL-HLT*, 4171–4186.
- Brown, T. B., et al. (2020). Language Models Are Few-Shot Learners. *Advances in Neural Information Processing Systems*, 33, 1877–1901.（GPT-3）
- Ouyang, L., et al. (2022). Training Language Models to Follow Instructions with Human Feedback. *Advances in Neural Information Processing Systems*, 35, 27730–27744.（InstructGPT / RLHF）

## 6. 2023–現在：多模態、Agent 與邊緣 AI

![2023–現在：多模態、Agent 與邊緣 AI](images/06-2023-now.webp)

*圖 6 說明：明亮的機器人實驗室裡，一台白色人形機器人站在工作台邊，周圍浮現多模態輸入、AI Agent 流程和邊緣推論的面板，桌上放著邊緣 AI 運算模組，象徵 AI 從雲端走進現實裝置。*

### 多模態和推理

- **2023 年 3 月**：GPT-4 上線，可以同時處理文字和影像，推理能力明顯比 GPT-3.5 強。
- **2023 年**：LLaMA 開源，讓研究者和開發者可以在自己的機器上跑大語言模型，不再只能用閉源 API。
- **2024 年**：Sora 可以生成影片，o1 系列開始強調「先想再回答」的推理能力，AI 不只是快，還要想得對。
- **2025 年 1 月**：DeepSeek R1 用相對低的成本達到接近頂級模型的推理能力，讓大家重新思考「一定要越大越好嗎」。
- **2025 年 4 月 5 日**：Meta 發表 Llama 4（Scout、Maverick），第一代用混合專家（MoE）架構、原生多模態的 Llama，權重開放下載；Scout 號稱 1000 萬 token 上下文。
- **2025 年 5 月 22 日**：Anthropic 發表 Claude Opus 4 和 Sonnet 4，強調長時間、多步驟的 Agent 任務，Opus 4 在 SWE-bench 拿到 72.5%。
- **2025 年 7 月 9 日**：xAI 發表 Grok 4，主打推理能力，另外有 Grok 4 Heavy 多智能體版本。
- **2025 年 8 月 7 日**：OpenAI 發表 GPT-5，統一系統加路由器，依問題難度自動決定要快答還是慢慢想，上下文 40 萬 token。
- **2025 年 11 月 18 日**：Google 發表 Gemini 3 Pro，發表當天就直接進 Google 搜尋的 AI Mode，主打推理、多模態和 Agent 能力；11 月 24 日 Anthropic 的 Claude Opus 4.5 在 SWE-bench 拿到 80.9%。
- **2026 年 12 月 11 日**：OpenAI 發表 GPT-6.3 Astra，新一代旗艦模型，新增「持續模式」（Persistent mode），可在單一任務上連續工作數小時甚至超過一天，並能直接理解聲音和影片；同日 GPT-5、o3 系列退役，價格與 GPT-6.2 Astra 相同。
- **2026 年 12 月 21 日**：Anthropic 發表 Claude Opus 5.6 與 Sonnet 5.6，價格與前代相同（Opus 每百萬 token 輸入 4 美元、輸出 20 美元；Sonnet 2／10 美元），Sonnet 5.6 成為免費版預設模型；Anthropic 自評 Opus 5.6 在 FrontierCode 2.0 Main 拿到 57.6%、Sonnet 5.6 拿到 52.1%，高於 GPT-6.3 Astra 的 44.1%，並同步推出可把文字、照片或草圖做成可精修 3D 模型的 Claude 3D Builds。Anthropic 表示曾延後 Opus 5.6 的公開發布以強化生物、資安、密碼學與 LLM 預訓練研究等高風險領域的防護。前沿模型發布開始與「先補防護、再公開」綁在一起。來源：[Anthropic 公告](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
- **2026 年 12 月 21 日**：OpenAI 推出 Voyager 計畫，只讓少數受邀企業與研究組織提前使用尚未公開的前沿模型，首個模型為 GPT-Ada；OpenAI 稱其在晶片設計、GPU kernel 最佳化、軟體工程、機器人控制與物理工程等任務上優於 GPT-6.3 Astra（皆為 OpenAI 自報、未經獨立驗證），並將其資安能力評為 Critical、生物／化學與 AI 自我改進能力評為 High，未公布價格與一般公開日期。前沿 AI 的取得方式，從公開發布進一步分出「邀請制先行」的一層。來源：[TrustTheBench 整理 OpenAI 公告與系統卡](https://trustthebench.com/news/openai-voyager-gpt-ada)

### AI Agent 和 RAG

2024–2025 年的重點從「回答問題」變成「幫忙做事」：

- **RAG（檢索增強生成）**：讓模型先查資料再回答，減少胡說八道的問題。
- **AI Agent**：模型可以自己規劃步驟、呼叫工具、完成多步驟任務，例如查資料、寫程式、訂行程。
- **工具呼叫**：模型學會在需要的時候呼叫搜尋、計算、API，而不是什麼都靠自己的記憶。
- **2026 年 12 月 17 日**：Anthropic 發表 Claude Conjectures，數千個 Claude Agent 掃描公開基因體與蛋白質結構資料，產生約 230 萬條研究線索，經人工篩選公開 270 條生物學「猜想」，並提供最高 1 億美元補助讓外部科學家實驗驗證；Anthropic 自家實驗室已對其中 4 條取得初步證據，但也明言有些猜想可能為假或已被人知道。AI 從回答科學問題，走到大規模提出可驗證的科學猜想、再出資驗證。來源：[Nature 報導](https://www.nature.com/articles/d41586-026-04156-y)
- **2026 年 12 月 18 日**：Anthropic 宣布擴大 Claude 用於 AI 研究的防護：下一代 Opus 模型起，公開模型將封鎖 LLM 預訓練研究（訓練資料、tokenizer、模型架構、最佳化器、規模擴展，所有模型尺寸皆然），封鎖會明示並自動退回較早的 Claude 模型；同時自 2026 年 11 月 Claude Fable 5.2 起，已調整公開模型的訓練方式，刻意放慢其在 LLM 研發上變強的速度，目標是不讓公開模型在這一領域大幅超越 Claude Opus 5.5。Anthropic 並延後下一次大型預訓練至少六週、測試新前沿模型用於能力研究前 14 天等待期，理由是防止演算法突破（compute multiplier）擴散、進展失控與遞迴自我改進。前沿實驗室把「限制自家公開模型幫忙造下一代模型」寫成政策。來源：[Anthropic 公告](https://www.anthropic.com/news/expanding-safeguards-ai-research)

### 邊緣 AI

雲端模型越來越強，但也越來越貴、越來越耗電，另一個方向是把模型變小、變快、放進裝置裡：

- **2025 年 8 月**：NVIDIA Jetson AGX Thor 全面上市，主打在邊緣裝置上跑大型模型，給人形機器人、倉儲物流、工業視覺用。
- **2026 年 7 月**：NVIDIA 推出 Thor 系列的 T3000、T2000 模組，算力、記憶體和功耗更適合量產的機器人和邊緣裝置。
- **2026 年 12 月 3 日**：NVIDIA 把 Alpamayo 2 Edge 擴展到機器人導航，約 26 億參數的 VLA 模型看著鏡頭、讀著指令就能規劃路徑，在 Jetson Thor 上即時跑，Unitree G1 是示範平台之一（權重限非商業學術研究）。
- **模型小型化**：量化、蒸餾、稀疏化等技術，讓原本要在資料中心跑的模型，可以在手機、機器人、工廠設備上跑。

現在的趨勢很清楚：模型不只是變大，還要變小、變快、變便宜，才能真的部署到現實世界。雲端負責最難的推理，邊緣負責即時反應，兩邊配合才是完整的 AI 系統。

### 人形機器人走向量產

2025–2026 年，AI 從螢幕走進身體：人形機器人不再只是展示品，開始有了量產線、訂單和真實工作場景，背後的推手是 VLA 模型——看得懂語言指令、看得到環境、直接輸出動作。

- **2025 年 2 月 20 日**：Figure AI 發表 Helix，端到端的 VLA 模型，讓機器人看示範影片就能學新任務；2026 年 1 月 27 日推出 Helix 02，統一控制全身，連走路、平衡都放進同一個網路。
- **2025 年 3 月 18 日**：NVIDIA 發表 GR00T N1，全球第一個開源的人形機器人基礎模型，VLA 雙系統架構，22 億參數，權重、程式碼和資料都公開。
- **2025 年 10 月 9 日**：Figure 03 發表，家用取向的人形機器人，觸覺指尖、手掌鏡頭、無線充電，目標是進家庭做家事。
- **2025 年 10 月 28 日**：1X 的家用機器人 NEO 開放預購，2 萬美元或每月 499 美元訂閱，是第一台真正賣給一般家庭的人形機器人；1X 宣稱五天內預購就把第一年 1 萬台產能訂滿。
- **2026 年 4 月 8 日**：法國 Wandercraft 的 Atalante 外骨骼獲美國 FDA 核准用於中風復健，復健機器人從實驗室走進臨床常規。
- **2026 年 6 月**：Figure 03 在 BMW 美國 Spartanburg 工廠示範零件排序，在真實產線上連續工作；同年 4 月，Figure 的 BotQ 工廠產能從一天一台提升到一小時一台。
- **2026 年 10 月 16 日**：浙江大學發表 VLA-Delta，20 億參數的機械手臂 VLA 模型，學「東西狀態怎麼變」而不是只學動作，在 LIBERO 測試拿到 98.4% 平均成功率。
- **2026 年 11 月 9 日**：NVIDIA 在 CoRL 發表 GR00T 2「世界動作模型」，看人類示範影片就能學新任務，50 個沒見過的任務、每個只看一次示範就平均 71% 成功率，五次示範到 95%；輕量版 GR00T 2 Turbo 可以在 Jetson Thor 上跑。
- **2026 年 11 月 10 日**：NVIDIA 發表 Alpamayo 2 Edge，20 億參數的推理型 VLA 模型，給自駕車用，在 DRIVE Thor 上 160–190 毫秒就能從影像算出軌跡。
- **2026 年 11 月 30 日**：中國公布第 63 號公告，對高性能有腿機器人、高扭力關節和相關軟體技術實施出口管制，12 月 29 日生效；成品雙足人形機器人大致不在管制範圍內，但關節和軟體技術在內。
- **2026 年 12 月 1–2 日**：Tesla Optimus Gen 3 在 Humanoids Summit 首次公開展示，37 個關節、新一代 22 自由度靈巧手；10 月起已在 Fremont 量產線上小批量生產，目標 2027 年底對外交付。
- **2026 年 12 月 2 日**：Epoch AI 統計，四大廠商到 2026 年第三季累計已造出至少 39,020 台人形機器人，是 2025 年底的 3.5 倍；其中 97% 來自中國的智元（AgiBot）和宇樹（Unitree）。各家自報數字的下限，特斯拉的 20 台還是 2024 年 10 月的舊數字。
- **2026 年 12 月 14 日**：LG Electronics 的工業機器人 VLA 軟體取得 UL Solutions 的 UL 3115 AI 安全認證，是全球第一個拿到這項認證的工業機器人 AI 軟體；認證涵蓋軟體本身和開發、營運流程（不含機器人硬體），其 VLA 以 NVIDIA Isaac GR00T 1.7 為基礎，證據來自人形機器人 CLOiD 在美國田納西州洗衣機工廠產線的概念驗證。物理 AI 從能動，開始進入第三方安全認證的階段。來源：[LG Electronics 公告（PR Newswire）](https://www.wcia.com/business/press-releases/cision/20261213CN19494/lg-electronics-earns-worlds-first-ul-3115-certification-for-robot-ai-software/)
- **2026 年 12 月 14–15 日**：OpenAI 未具名內部模型在公開的 openai/math 儲存庫提出 Beal 猜想的證明（12 月 14 日稿件），等指數情形同時給出費馬大定理的新證明；隨附的 Lean 形式化證明於 12 月 15 日被外部獨立建置並通過檢查，命題敘述與標準形式一致、無未證步驟。需注意 Lean 證明的路線與論文證明不同，且尚待數學界人工審閱。AI 從輔助證明，走到提出著名猜想的機器可驗證證明。來源：[openai/math 歷史紀錄](https://github.com/openai/math/blob/main/history.md)；[獨立 Lean 建置紀錄](https://vibemathlab.com/news/beal-conjecture-fermat-last-theorem-openai-lean-claim-2026-12)
- **2026 年 12 月 16 日**：Physical Intelligence 發表機器人基礎模型 π1（pi1），把機器人動作當作與影像、影片、語言同級的一級輸入（action-native），多模態理解骨幹約 80 億參數；公司稱其可執行的任務時程接近 7 分鐘，8 個月前的模型僅 39 秒，任務包含卸貨、烹飪、製作線束等長時程多步驟工作。π1 僅透過 API 向合作夥伴早期開放，未公開權重；同日 Reuters 報導該公司募資逾 15 億美元、估值 206 億美元（公司未在 π1 公告中確認融資條款）。機器人基礎模型的競爭焦點，從單步動作走向分鐘級的長時程自主任務。來源：[SiliconANGLE 報導](https://siliconangle.com/2026/12/16/physical-intelligence-a-startup-building-ai-brains-for-real-world-robots-raises-1-5b-in-funding/)
- **2026 年 12 月 18 日**：中國工業和信息化部等九部門對外發布《國家人形機器人產業標準體系建設指南（2026 版）》，提出到 2028 年建成系統科學、協調配套的人形機器人產業標準體系，完成至少 100 項關鍵標準，標準宣貫與實施推廣的企事業單位超過 200 家；體系涵蓋基礎共性、類腦與智算、肢體與部組件、整機與系統、應用、安全倫理六大領域，包含與人高頻接觸、持續交互場景的服務與交互要求，以及安全倫理全生命週期管理。指南為動態文件、隨技術迭代滾動更新。人形機器人的競爭從單點技術突破，正式進入國家級標準體系建設階段。來源：[新華社報導](https://www.xinhuanet.com/20261218/7f8d230ecdef470d923c4ab8d02ca38d/c.html)

- **2026 年 12 月 22 日**：Figure AI 公布真實世界強化學習設施 The Loop，400 台人形機器人在模擬家庭廚房站點全天候練習洗碗與裝載洗碗機；每 5 分鐘全機隊上傳成功與失敗經驗，用來微調公司最大的模型，再把更新後的政策無線推送回全機隊，並可把機隊分組、平行測試不同學習演算法與獎勵設計。Figure 稱這是同類設施中規模最大者，但未公布成功率、破損率或人工介入數據。人形機器人的學習，從單機示範與模擬，走到數百台真機共享經驗的機隊級強化學習。來源：[Figure AI 公告](https://www.figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale)

- **2026 年 12 月 22–23 日**：迴圈式（looped / latent-recurrent）架構同週出現在旗艦與邊緣兩端。12 月 22 日 NVIDIA 發表 Nemotron-Labs Dory2.0 4B，共享的 24 層區塊可依請求執行 1–4 次，同一組 40 億參數權重涵蓋四種推論算力預算；NVIDIA 自測 13 項基準平均由 1 次迴圈的 43.3 升至 4 次的 58.6，且輸出 token 更少（廠商自測、待獨立複驗）。12 月 23 日 Z.ai 在 Hugging Face 公開 GLM-5.4 權重（約 7,540 億參數、MXFP8 約 780 GB、自訂授權），78 層實體層中間 28 層執行兩次，每 token 實際執行 106 層；其「媲美 2T–3T 參數模型」為廠商宣稱，未經獨立驗證。模型智慧的擴展方式，從堆參數與拉長推理文字，新增一條「同一組權重重複執行、用推論算力換深度」的路線，對邊緣裝置尤其重要：記憶體不變，難題才多想幾圈。來源：[NVIDIA Nemotron 研究頁](https://research.nvidia.com/labs/nemotron/dory2.0/)；[GLM-5.4 權重與 config 解析](https://flaviocopes.com/glm-5-4/)

- **2026 年 12 月 28 日**：中國《人工智慧法》草案提交全國人大常委會一讀，是中國第一部進入立法程序的單行 AI 專法。草案共 6 章 81 條，涵蓋 AI 發展、治理與國際合作，提出分級分類監管、對關鍵 AI 的特別規定，以及未履行安全義務造成安全風險或嚴重損害的法律責任；此時僅為一讀，尚未通過，草案全文與罰則細節未公布。AI 治理從部門規章與出口管制，走向國家級綜合立法的階段。來源：[TechNode 報導（引 Reuters／新華社）](https://technode.global/2026/12/28/china-draft-ai-law-first-review/)

- **2026 年 12 月 29 日**：1X 宣布家用人形機器人 NEO 開始首批交付，首批對象為舊金山灣區員工親友中的預購者，開發者階段預計 2027 年開始，一般家庭交付時間尚未公布，出貨台數亦未公開。1X 同時表示已把真人遠端操控的 Expert Mode 移出核心產品、停止 VLA 計畫，改以蒸餾後的 1X World Model 在 NEO 頭部的 NVIDIA Thor 上完全機載運行，並以 4 Hz 重新擷取環境、持續更新動作軌跡；任務成功率仍取決於任務複雜度與環境，未公布成功率。人形機器人從預購與展示，走到真正進入家庭、且不再靠真人遠端接管的階段。來源：[Interesting Engineering 報導](https://interestingengineering.com/ai-robotics/1x-neo-humanoid-robot-first-delivery)

- **2026 年 12 月 29 日**：OpenBMB 開源 MiniCPM-o 5.5 的程式碼、模型權重與部署指南（API 先於 12 月 23 日釋出），授權為 Apache-2.0。團隊稱其為首個原生全雙工全模態代理模型：35B-A3B MoE 架構（總參數約 350 億、每 token 啟用約 30 億），能同時看即時影像、聽音訊、說話、推理並呼叫工具，使用者可中途打斷或改變指令；官方提供 BF16 與 GGUF／AWQ／GPTQ 量化權重。效能數字為團隊自報，尚未經獨立驗證。全雙工互動從「輪流對話」走向「邊感知、邊說話、邊做事」，且以開源權重釋出，讓邊緣裝置上的即時代理人成為可自行部署的選項。來源：[OpenBMB MiniCPM-o GitHub](https://github.com/OpenBMB/MiniCPM-o)

- **2026 年 12 月 30 日**：UC Berkeley、Carnegie Mellon University 與 Amazon FAR 等研究者提交 Ora 預印本（arXiv:2612.49210），提出 Realtime Omni Action Model（ROMA）路線。Ora 為 90 億參數、建於 Qwen3.5-9B 之上，不另外外掛動作專家、擴散頭或工具呼叫層，而是把文字推理與離散機器人動作放進同一條自迴歸 token 流：每個 6 Hz 控制步先決定要推理還是行動，動作以 5 個離散 token 表示 30 Hz 雙臂控制的五步片段，預算 166.7 毫秒；100 萬 token 上下文可保留約 5–10 分鐘的影像、文字與動作歷史。作者稱其在 2026 年 12 月獨立的零樣本實體基準（雙臂 YAM 機器人、未微調）中為開源權重機器人模型最高分，並釋出權重、訓練配方、推論程式與互動 playground；成績為作者報告，預印本尚未同儕審查。機器人基礎模型從「語言模型＋動作頭」的拼接，走向推理與動作共用同一詞彙與上下文的單一模型。來源：[Robotics.world 報導（附 arXiv:2612.49210 原始來源）](https://robotics.world/news/ora-9b-real-time-long-context-robot-model)

- **2026 年 12 月 31 日**：同一天出現兩個方向相反、但同樣指向「效率」的前沿模型。SpaceX Super Intelligence（SpaceXSI）開放 Grok 5 封閉 beta，稱其為 1.8 兆參數的迴圈式（looped）Transformer；Artificial Analysis Intelligence Index 為 60 分，較 Grok 4.7 的 34 分大幅上升，僅落後 Claude Opus 5.6（65）與 GPT-6.3 Astra（61），略高於 Gemini 4 Neon（59），但仍為封閉權重、僅少數受邀與 Ultra 用戶可用。同日 River AI 在 Hugging Face 公開 River-1-Base 權重：總參數 2.66 兆、每 token 啟用 528 億、原生 100 萬 token 上下文，BF16 權重約 5.32 TB；它只是未做指令微調的 base model，授權允許商業使用但衍生模型須在名稱中保留「River」。River 自稱由 4 人約 60 天完成、訓練算力成本估約 750 萬美元，效能與成本均尚未經獨立驗證。前沿競爭從單純堆參數，轉向迴圈重用權重、極端稀疏 MoE 與訓練效率；但「便宜訓出前沿模型」是否成立，仍待獨立複驗。來源：[Digital Trends 報導 Grok 5 beta](https://www.digitaltrends.com/computing/musks-smartest-grok-yet-is-finally-here-but-youll-need-an-invite-or-200-a-month-to-touch-it-for-now/)；[TSN 報導 River-1-Base 權重與授權](https://tsnmedia.org/river-1-base-open-weights/)

### 範例程式碼：簡單的 AI Agent

Agent 的核心是「判斷要不要用工具」：看到需要計算的請求，就呼叫計算工具，而不是自己硬算。

```python
def calculator(expression):
    # 範例用，實際專案不要直接用 eval
    return eval(expression)

TOOLS = {"calculator": calculator}

def agent(user_input):
    if "算" in user_input:
        expression = user_input.split("算")[-1].strip()
        return f"工具 calculator 的結果：{TOOLS['calculator'](expression)}"
    return "我沒有找到適合的工具，先直接回答你。"

print(agent("幫我算 12 * 8 + 5"))
```

### 數學函式

RAG 檢索常用餘弦相似度來找最相關的文件：

$$ \text{sim}(a, b) = \frac{a \cdot b}{\|a\| \|b\|} $$

模型量化的基本想法是把浮點權重 $w$ 換成整數再還原：

$$ w_q = \text{round}(w / s) \times s $$

其中 $s$ 是縮放因子。RLHF 則是先學一個獎勵模型 $r(x, y)$，再用強化學習讓語言模型產生獎勵更高的回答。

### 學術論文參考

- OpenAI (2023). GPT-4 Technical Report. arXiv:2303.08774.
- Touvron, H., et al. (2023). LLaMA: Open and Efficient Foundation Language Models. arXiv:2302.13971.
- Lewis, P., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *Advances in Neural Information Processing Systems*, 33, 9459–9474.（RAG）
- DeepSeek-AI (2025). DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning. arXiv:2501.12948.
- NVIDIA (2025). NVIDIA Jetson AGX Thor Developer Kit — 產品說明與技術文件，見 NVIDIA 官網 Jetson 頁面。（邊緣 AI 硬體，非學術論文）
- GR00T N1: An Open Foundation Model for Generalist Humanoid Robots. arXiv:2503.14734.（NVIDIA，2025，人形機器人基礎模型）
- VLA-Δ: Learning Physical State Transition for Vision-Language-Action Models. arXiv:2610.21306.（浙江大學，2026，機械手臂 VLA 模型）
- 2025–2026 年新進展的來源：OpenAI GPT-5（2025-08-07）、Google Gemini 3（2025-11-18）、Anthropic Claude Opus 4（2025-05-22）、Meta Llama 4（2025-04-05）、xAI Grok 4（2025-07-09）、Figure 03 與 Helix 02、1X NEO 預購（2025-10-28）、NVIDIA GR00T 2（2026-11-09）、NVIDIA Alpamayo 2 Edge（2026-11-10 / 機器人版 2026-12-03）、Tesla Optimus Gen 3（2026-12-01）、Epoch AI 人形機器人生產統計（2026-12-02）、中國第 63 號出口管制公告（2026-11-30）、Wandercraft Atalante FDA 核准（2026-04-08）、OpenAI GPT-6.3 Astra（2026-12-11），以上日期與事實以各廠商公告與報導為準。
- 上段總述句逐條拆列如下（來源與日期皆為正文已提及者，未新增；各條來源皆為各廠商公告與報導）：
  - OpenAI GPT-5（2025-08-07）
  - Google Gemini 3（2025-11-18）
  - Anthropic Claude Opus 4（2025-05-22）
  - Meta Llama 4（2025-04-05）
  - xAI Grok 4（2025-07-09）
  - Figure 03（2025-10-09）與 Helix 02（2026-01-27）
  - 1X NEO 預購（2025-10-28）
  - NVIDIA GR00T 2（2026-11-09）
  - NVIDIA Alpamayo 2 Edge（2026-11-10；機器人導航版 2026-12-03）
  - Tesla Optimus Gen 3（2026-12-01）
  - Epoch AI 人形機器人生產統計（2026-12-02）
  - 中國第 63 號出口管制公告（2026-11-30）
  - Wandercraft Atalante FDA 核准（2026-04-08）
  - OpenAI GPT-6.3 Astra（2026-12-11）

## 一句話總結

AI 的進化不是一條直線，而是「算力、資料、演算法」三個條件輪流到位，每到位一次就往前跳一大步。

- 1950 年代：想法有了，算力和資料不夠。
- 1980 年代：規則系統有用，但學不到新東西。
- 2012 年：GPU + 大資料 + 深度學習，影像辨識突破。
- 2017 年：Transformer + 大規模預訓練，語言模型突破。
- 2022 年：ChatGPT 讓 AI 走進大眾生活。
- 現在：多模態、Agent、邊緣 AI，重點從「會不會」變成「好不好用、能不能部署」。
- 2025–2026 年：人形機器人開始量產，VLA 模型讓機器人看得懂指令、動得了手；AI 從螢幕走進現實世界，連出口管制都開始管機器人了。

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["收集六個時期的關鍵事件與論文"] --> B["每段寫成：故事、圖片、範例程式碼、數學函式、論文參考"]
    B --> C["1950–1956：起點：圖靈測試、達特茅斯會議、感知器"]
    C --> D["1960–1980：第一次熱潮與第一次寒冬：ELIZA、專家系統"]
    D --> E["1986–2011：神經網路慢慢回來：反向傳播、CNN、深藍、Watson"]
    E --> F["2012–2016：深度學習爆發：AlexNet、GAN、ResNet、AlphaGo"]
    F --> G["2017–2022：語言模型時代：Transformer、BERT、GPT-3、ChatGPT"]
    G --> H["2023–現在：多模態、Agent 與邊緣 AI：GPT-4、RAG、Thor"]
    H --> I{"算力、資料、演算法是否到位？"}
    I -->|到位一次| J["往前跳一大步"]
    I -->|不到位| K["進展放慢，甚至進入寒冬"]
    J --> L["總結：重點從會不會變成好不好用、能不能部署"]
    K --> L
```

```mermaid
mindmap
  root((AI 進化史))
    1950–1956 起點
      圖靈測試
      達特茅斯會議
      感知器
      LISP
    1960–1980 熱潮與寒冬
      ELIZA
      SHRDLU
      專家系統 MYCIN XCON
      萊特希爾報告
    1986–2011 神經網路回歸
      反向傳播
      CNN LeNet-5
      ImageNet
      深藍 Watson
    2012–2016 深度學習爆發
      AlexNet
      GAN
      ResNet
      AlphaGo
    2017–2022 語言模型時代
      Transformer
      BERT
      GPT-3
      ChatGPT
    2023–現在 多模態與邊緣 AI
      GPT-4
      RAG Agent
      DeepSeek R1
      Jetson Thor
    關鍵條件
      算力
      資料
      演算法
```

```mermaid
timeline
    title AI 進化史
    section 1950–1956 起點
      1950 : 圖靈測試
      1956 : 達特茅斯會議
      1957 : 感知器
      1958 : LISP 語言
    section 1960–1980 熱潮與寒冬
      1966 : ELIZA
      1968 : SHRDLU
      1969 : 感知器限制被指出
      1973 : 萊特希爾報告
      1980 : XCON 幫 DEC 配置電腦訂單
    section 1986–2011 神經網路回歸
      1986 : 反向傳播普及
      1997 : 深藍擊敗卡斯帕羅夫
      1998 : LeNet-5
      2009 : ImageNet 建立
      2011 : Watson 贏得 Jeopardy!
    section 2012–2016 深度學習爆發
      2012 : AlexNet
      2014 : GAN
      2015 : ResNet
      2016 : AlphaGo 擊敗李世乭
    section 2017–2022 語言模型時代
      2017 : Transformer
      2018 : BERT
      2020 : GPT-3
      2022 : ChatGPT 上線
    section 2023–現在 多模態與邊緣 AI
      2023 : GPT-4 與 LLaMA
      2024 : Sora 與 o1 推理模型
      2025 : DeepSeek R1、GR00T N1、GPT-5
      2025-04-05 : Llama 4
      2025-05-22 : Claude Opus 4 與 Sonnet 4
      2025-07-09 : Grok 4
           : Gemini 3、Figure 03、1X NEO 預購
      2026 : Helix 02、Thor T3000、T2000 模組
      2026-04-08 : Atalante 外骨骼獲 FDA 核准
           : GR00T 2、Alpamayo 2 Edge
      2026-10-16 : VLA-Delta
      2026-11-30 : 中國第 63 號出口管制公告
           : Optimus Gen 3、39,020 台人形機器人
```
