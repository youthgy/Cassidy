# Cassidy 个人主页

这是一个原生 HTML、CSS、JavaScript 静态项目，没有框架、构建步骤或后端。

- `index.html`：页面样式、首页与详情页切换、媒体展示，以及供本地直接打开的数据快照。
- `data.json`：页面文案、分类、阶段、媒体记录和封面路径。
- `media/`：44 条媒体记录对应的文件和 4 张封面。
- `sync_data.py`：把 `data.json` 同步到 HTML 的本地数据快照，只使用 Python 标准库。
- `prepare_site.py`：校验媒体路径和文件大小，将公开网站收集到 `_site/`。
- `.github/workflows/deploy.yml`：推送 `main` 后自动发布到 `gh-pages`。

## 部署到 GitHub Pages

仓库：<https://github.com/youthgy/Cassidy>

完成首次上传和 Pages 设置后，访问：<https://youthgy.github.io/Cassidy/>

### 1. 首次上传

本地已初始化 `main` 分支，远程 `origin` 指向上述仓库。先确认本地存在首次提交：

```sh
cd /Users/yl/Documents/Codex/Cassidy
git log -1 --oneline
```

如果使用 GitHub CLI，在 macOS 终端执行以下命令。已安装 `gh` 时跳过第一行：

```sh
brew install gh
gh auth login --hostname github.com --git-protocol https --web --scopes workflow
gh auth setup-git
git push -u origin main
```

按照终端提示在浏览器登录 `youthgy`，输入终端提供的一次性验证码并完成授权。验证码只在 GitHub 官方登录页填写。上传需要网络能够连接 GitHub。

如果更喜欢图形界面，也可以安装 [GitHub Desktop](https://desktop.github.com/)，登录 `youthgy`，通过 **File → Add Local Repository** 选择本项目目录，再点击 **Publish branch**。本地已经配置远程仓库，无需另外创建同名仓库。

### 2. 等待部署分支生成

进入 <https://github.com/youthgy/Cassidy/actions>。

首次推送会触发 **Deploy Cassidy to GitHub Pages**。等它显示绿色勾，Action 就会自动创建 `gh-pages` 分支。不需要手动创建该分支，也不需要配置个人访问令牌或 Secrets。

如果 Actions 被禁用，先在仓库 **Settings → Actions → General → Actions permissions** 允许使用 `actions/*` 和 `JamesIves/github-pages-deploy-action`，然后回到 Actions 重新运行工作流。

### 3. 开启 Pages（只需要一次）

打开 <https://github.com/youthgy/Cassidy/settings/pages>，在 **Build and deployment** 区域设置：

- **Source**：`Deploy from a branch`
- **Branch**：`gh-pages`
- **Folder**：`/ (root)`

点击 **Save**。这是 JamesIves Action 要求的分支发布方式。等待 GitHub 的 Pages 发布任务完成后，打开 <https://youthgy.github.io/Cassidy/>。完整地址包含区分大小写的 `/Cassidy/`。

该流程使用 GitHub 自动提供的 `GITHUB_TOKEN`，工作流已声明 `contents: write`。如果部署出现 `403`，检查 Actions 日志、仓库或组织是否限制工作流写入，以及 `gh-pages` 是否受分支保护规则限制。

### 4. 后续更新

修改页面、`data.json` 或 `media/` 后，在项目目录执行：

```sh
python3 sync_data.py
python3 prepare_site.py
git add .
git commit -m "Update Cassidy website"
git push
```

GitHub 会自动重新部署。只编辑并推送 `main`，`gh-pages` 由 Action 管理。如果在 GitHub 网页上直接修改 `data.json` 并提交到 `main`，Action 同样会自动同步数据、生成网页并发布。

也可以在 **Actions → Deploy Cassidy to GitHub Pages → Run workflow** 中选择 `main` 手动重新部署。

### 视频与本地预览

4 个 MOV 视频已另存为 H.264 / AAC MP4，最高 1080p，启用网页渐进播放。`data.json` 和 HTML 内嵌数据已更新为 MP4 路径。本地 MOV 原件保留，但被 `.gitignore` 排除；部署只包含数据引用的 48 个媒体与封面文件、`index.html`、`data.json` 和 `.nojekyll`。

当前发布目录约 173 MiB，单文件均小于 GitHub 的 100 MiB 限制。以后新增视频优先使用 MP4，并在 `data.json` 中使用 `media/文件名.mp4` 这样的相对路径。

发布前可运行 `python3 prepare_site.py` 检查缺失媒体和过大文件，然后预览发布目录：

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

访问 <http://127.0.0.1:8000>。`_site/` 是自动生成的发布目录，不提交到 `main`。

配置依据：[JamesIves Action 官方说明](https://github.com/JamesIves/github-pages-deploy-action)、[GitHub Pages 发布源设置](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)、[GitHub 大文件限制](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)。

## 打开页面

直接双击 `index.html` 即可查看，保留同目录下的 `media/` 文件夹。

也可以在项目目录运行：

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

然后访问 <http://127.0.0.1:8000>。通过 HTTP 访问时，页面直接读取同目录下的 `data.json`。

## 更新内容

修改 `data.json` 后运行：

```sh
python3 sync_data.py
```

这样双击 HTML 时也能看到最新内容。增加媒体时，将文件放入 `media/`，并在 `data.json` 中填写相对路径。

## 原页面无法显示的原因

1. 封面背景图片的字符串拼接引号错误，导致 `SyntaxError: Unexpected string`，整个初始化脚本无法执行。首页内容由 JavaScript 填充，因此只剩静态外壳。
2. 修复语法后，直接双击 HTML 仍会因 `file://` 下的 `fetch("data.json")` 被浏览器 CORS 策略阻止而无法读取数据。现在本地打开使用内嵌 JSON 快照，通过 HTTP 访问时继续读取 `data.json`。

目前首页按代码配置展示 `music`、`visual`、`bridge`、`environment` 四个分类。数据中的 `research` 和 `community` 未加入首页展示列表。
