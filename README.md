# sutras
用 AI 翻譯的白話文佛經

佛經原文和白話逐段對照的閱讀網頁。每部經一個資料夾，首頁是目錄。

> **請先讀這段**
>
> 白話是由 AI（Anthropic 的 Claude）協助翻譯的。金剛經、圓覺經、維摩詰經、六波羅蜜多經、楞伽經、楞嚴經另由 AI（OpenAI 的 Codex）校訂經意，其中金剛經、圓覺經、維摩詰經、六波羅蜜多經、楞伽經再由 AI（Google 的 Gemini）修順白話，幾個 AI 互相審查。我沒有能力檢正譯文是否正確，也沒有請佛學專家審訂過，更未經 CBETA 審閱或認可。閱讀時請以經文原文和歷代註疏為準，不要把白話當成定本引用。
>
> 這裡的白話翻譯、大意和段落名稱都不可以拿去做營利用途。

## 目錄

| 經典 | 資料夾 | 原文來源 |
| --- | --- | --- |
| 楞嚴經（大佛頂如來密因修證了義諸菩薩萬行首楞嚴經），10 卷 | [shurangama](shurangama/) | CBETA，大正藏第 19 冊 No. 945 |
| 金剛經（金剛般若波羅蜜經），1 卷 | [diamond](diamond/) | CBETA，大正藏第 8 冊 No. 235 |
| 圓覺經（大方廣圓覺修多羅了義經），1 卷 | [perfect-enlightenment](perfect-enlightenment/) | CBETA，大正藏第 17 冊 No. 842 |
| 楞伽經（楞伽阿跋多羅寶經），4 卷 | [lankavatara](lankavatara/) | CBETA，大正藏第 16 冊 No. 670 |
| 大乘理趣六波羅蜜多經，10 卷 | [six-paramitas](six-paramitas/) | CBETA，大正藏第 8 冊 No. 261 |
| 維摩詰經（維摩詰所說經），3 卷 | [vimalakirti](vimalakirti/) | CBETA，大正藏第 14 冊 No. 475 |

## 每部經的資料夾

- `index.html` 和 `juanNN.json`：閱讀網頁，以及各卷的原文（`s`）和白話（`t`）
- `source/`：CBETA 發布的原始 XML 檔，檔頭完整保留，未經修改
- `CBETA-LICENSE.md`：CBETA 聲明全文和這部經的版本資訊
- `IMAGES.md` 和 `img/`：圖片與來源

## 授權

| 內容 | 授權 |
| --- | --- |
| 經文原文 | CBETA，CC BY-NC-SA 4.0，見各經的 `CBETA-LICENSE.md` |
| 白話翻譯、大意、段落名稱、網頁程式 | [CC BY-NC-SA 4.0](LICENSE)，不得營利 |
| 古畫圖像 | 公有領域（CC0），不受上面的非營利限制，見各經的 `IMAGES.md` |
| 內嵌的罕用字字型 | 花園明朝（Hanazono Mincho，© 2008-2011 GlyphWiki Project）的部分字符，依 Hanazono Font License 可自由使用、修改和散布，無保證 |

轉載或改作時，請保留 CBETA 的出處和聲明，註明白話由 AI 協助翻譯，並用相同授權釋出。

網頁的一般字型（Noto Serif TC、Noto Sans TC）由 Google Fonts 載入，讀者的瀏覽器會連到 Google 的伺服器。

白話可能有錯，請對照原文判斷。經文原文如有疑問，請向 CBETA 查詢。
