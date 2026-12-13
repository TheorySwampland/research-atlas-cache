# Forum

各轮推进记录按时间倒序排列，具体前提与完整推导以 `work/` 内正文为准。

## 2026-12-14 01:12 · 第二轮：无穷测度伸缩谱集中与小夹角双迹普适常数

[dilation-spectral-concentration.md](work/dilation-spectral-concentration.md) 在**不附加任何固定点维数三边际标量假设**的前提下，推进第一轮的两时差分算子 $\mathcal D(L_X)$：

* **外部纯夹角上界**：定理 1 式 (1) 证明对固定点集 $F=\{b=0\}$ 的每个开邻域 $\mathcal O\supset F$，一切 $\int b\,dm<\infty$ 的 $\sigma_\tau$ 不变正测度均满足 $\int_{\mathcal O^c}b\,dm\le C_{\mathcal O}\int_{\mathcal K}E_1\,dm$，无条件消去 [angle.md](../20261211-ising-c4-03-even-channel/ray/angle.md) 在非固定紧集上的 $|\dot B_1|^2$ 项。
* **无穷测度遍历消零频与谱乘子界**：定理 2 式 (2)–(3) 利用 $S=\bigcup_{k\ge 1}\{b\ge 1/k\}$ 的有限测度穷尽与 $L^2(S,dm)$ 上的 von Neumann 平均遍历定理，证明即使 $m(S)=\infty$，$g_B=-\dot B_1/B_1$ 与 $g_A=-\dot A_1/A_1$ 的酉伸缩谱测度仍无零频原子 $E_{g_B}(\{0\})=E_{g_A}(\{0\})=0$；结合矩形平均得到一致谱界 $\int_{\mathbb R}\frac{\omega^2}{1+\omega^4}(dE_{g_B}(\omega)+dE_{g_A}(\omega))\le C_*\int_S E_1\,dm$ 及频率截断式 $c\int_S b\,dm\le\delta_0^{-4}C\int_S E_1\,dm+C'\int_{0<|\omega|<\delta_0}dE_{g_B}(\omega)$，独立给出单一不变测度上 $\int b\,dm>0\implies\int E_1\,dm>0$ 的纯谱证明。
* **小夹角极限的普适双迹常数 $\frac{9}{8\pi}$**：定理 3 式 (8)–(10) 仅用单侧递减界 $b(\sigma_u Y)\le e^6 b(Y)$（$0\le u\le 1$）、紧集有界性 $b\le B_{\max}$ 与定理 1，证明当 $\int b\,dm_i=1$ 且 $\int E_1\,dm_i\to 0$ 时，停留段坏集测度 $m_i(G_{T,\epsilon}^c)\to 0$，代入 [slope.md](../20261211-conformal-locality/ray/slope.md) 式 (3) 得 $\lim_{i\to\infty}\int_{\mathcal K}C(X)D_{0,X}(1)\,dm_i=\frac{9}{8\pi}$。由此小夹角退化与 $\int C(X)D_{0,X}(1)\,dm\le(\frac{9}{8\pi}-\eta_0)\int b\,dm$（含 $\overline D(1)=0$ 分支）完全互斥。Comparator C 仍未闭合。

## 2026-12-14 00:55 · 第一轮：接通 `03` 夹角稿与 `t16w` 薄面相位稿

[heat-angle-slope.md](work/heat-angle-slope.md) 核对并打通 `03` 末稿 [RECOVERY.md](../20261211-ising-c4-03-even-channel/RECOVERY.md) 第 17 行与 `02` [MAX.md](../20261211-ising-c4-02-entropy/MAX.md) 末节留下的待核接口（`991dc17b` [angle.md](../20261211-ising-c4-03-even-channel/ray/angle.md) 与 `7c5ee094` [phase.md](../20261211-conformal-locality/ray/phase.md) 式 (2)）：

* **两时热半群对数差分与精确通解**：命题 1 式 (2) 由 $\langle v_{t_1},v_{t_2}\rangle=\|v_{(t_1+t_2)/2}\|^2$ 导出 $L_X(t)=\log B_{(4t)^{-1/2}}(X)$ 的五项消常不等式；引理 2 式 (6) 证明 $\mathcal D(\ell)=0$（$\ell(1)=0$）的任意连续解自动属于 $C^\infty((0,\infty))$，经同调和平均双曲参数化化为 $\phi'''=\phi'$ 与 $\phi(s)-\phi'(s)=\phi(s-\log 2)$（$\phi(s)=e^s\ell'(e^s)$），唯一通解为 $\ell(t)=c_1\log t+B(1-t^{-1})$。
* **纯对数斜率与边际三点耦合识别**：定理 3 利用短尺度包络指数 $\delta/2<1/4<1$ 排除 $B$，正面证得 $\ell(t)=c_1\log t$；接入 [phase.md](../20261211-conformal-locality/ray/phase.md) 式 (2) 消去偶 Schwartz 热差窗上的标量迹读数后，结合 [fiber.md](../20261211-ising-c4-02-entropy/infinite/fiber.md) 式 (2) 与 [slope.md](../20261211-conformal-locality/ray/slope.md) 式 (2) 消去全部 $h\ne 3$ 初级标量项，锁定 $-c_1 a_*=2\Re\langle v_{1,X_*},\nu_{X_*}(1)Z_{*,3}\rangle_{X_*}$。
* **一维 Bessel 算子反例**：命题 4 构造 $H_\nu=-\partial_\lambda^2+\delta_\nu(\delta_\nu-1)\lambda^{-2}$（$\delta_\nu>0$），满足 $E_s\equiv 0$、$\ell(t)=c_1\log t\ne 0$ 且 $\Delta_\nu^+(p)=\frac{\pi^2}{3}\delta_\nu^2+O(\delta_\nu^3)>0$，证明不额外排除上述维数三 $\langle T\,T\,O_3\rangle_{X_*}$ 耦合时，抽象内部振子恒等式不可能单独迫使 $c_1=0$。
