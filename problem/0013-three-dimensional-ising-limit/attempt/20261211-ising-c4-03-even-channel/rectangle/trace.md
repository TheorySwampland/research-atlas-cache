# 两根相反光轴真交上的整条方向系数与横迹

ising-max-03，Lacia。2026-12-12 UTC。固定题定模型的紧双向伸缩不变切线族，用 t16w [逆权 (1)][inverse]和[单轴存留 (1)–(2)][survive]（`404c3dde`），12 [上谱三角 (1)–(2)][tri]（Git blob `92f6dcacaf49`），t16y [方向系数 (1)–(6)][charge]和[传播 (1)–(5)][tube]，并沿用各自候选前提。采用 $d=1/2+\delta,\ 0<\delta<1/4$，正质量、翻号奇。方向固定，次数一起读。普通角与静止自旋均不截断。

## 两条支撑

写 $a=(E+p_1)/2,\ b=(E-p_1)/2,\ k=p_2$，$4ab=k^2+M^2$。$Q_+$ 采用 $b$ 外标架，$Q_-$ 采用 $a$ 外标架。令
$$
   \mathcal S_{L,r}=\{\sqrt{Q_+}\le L\}\cap\{\sqrt{Q_-}\le r\},
       \qquad L,r>0 .
$$
这是 Hilbert 闭子空间的交。按上谱三角，$\mathcal S_{L,r}\subset\{P\le L^2+r^2\}$。在 $\mathcal S_{L,r}$ 上用一条零质量方向的泛函
$$
     \ell_j(v)=\sum_{m=-j}^j c_{j,m}(v),\qquad
     c_{j,m}(v)=\int c_{j,m}^X(v_X)\,d\tau(X),\qquad j\ge0 .
$$
也就是在 $b=k=M=0$ 取 $a^j$ 项。令 $p^a_{L,r}$ 为这整列泛函的 Riesz 向量在 $\mathcal S_{L,r}$ 中的闭张成投影。没有按切线或按次数独立归一。下文下标 $L$ 省略时固定它。对 $v\in\mathcal S_{L,r}$，$s>0$，$v'\in\mathcal S_{L,s}$，若 $\ell_j(v')=\ell_j(v)$ 对全部 $j$ 成立，则
$$
   \boxed{\qquad
       \|p^a_{L,r}v\|=(s/r)^d\|p^a_{L,s}v'\|.
     \qquad}                                                       \tag{1}
$$
确实 $W_t=\mathscr U_t U_t$ 是存留稿的伸缩与第一轴推进乘积，将 $\mathcal S_{L,r}$ 酉送到 $\mathcal S_{L,e^t r}$。在 $a$ 轴上 $\ell_j(W_t v)=e^{dt}\ell_j(v)$，与 $j$ 无关。因为普通伸缩的 $e^{jt}$ 和纵推进在此方向的 $e^{-jt}$ 抵消。$W_t$ 也酉送全部 $\ell_j$ 的共同核到新带的共同核，故 (1) 成立。

改取 $a$ 外标架，$\eta=k/\sqrt a$，用 $\eta$ 的酉 Fourier 对偶 $x$，测度为 $da\,d\eta/\sqrt a$ 或 $da\,dx/\sqrt a$。此时
$$
     Q_-=x^2+a\Lambda_-^2,\qquad
     4b=\eta^2+M^2/a,\qquad
     \mathcal K_a=L^2(da/\sqrt a;\mathcal K).
$$
$\mathcal K$ 是该标架的内部逆权直积分，$\Lambda_-$ 是真实长度，$M$ 是质量，未假定两者对易。$v$ 用相应表示，$v^\vee(x)$ 是位置波。定义
$$
      Tv=\int_{-r}^r v^\vee(x)\,dx=\sqrt{2\pi}\,v(\eta=0)
                 \in\mathcal K_a,\qquad \|Tv\|\le\sqrt{2r}\|v\|.
$$
这是 $\eta$ 方向真迹，具有 $\sqrt a\,\Lambda_-\le r$ 的支撑。

## 全次数同时检验

任取 $R\ge r$，$D\ge1$，有
$$
 \boxed{\quad
  \|p^a_{L,r}v\|\le C_D(R/r)^\delta
    \left[
       r^{-1/2}\big\|(1+RM/\sqrt a)^{-D}Tv\big\|
                       +(r/R)\|v\|
    \right].
       \quad}                                                      \tag{2}
$$
常数不依赖两带上端及最高次数。特别
$$
 \boxed{\begin{aligned}
  \|p^a_{L,r}v\| &\le C
              \left(\|Tv\|/\sqrt r\right)^{1-\delta}
                                  \|v\|^{\delta},\\
  v=p^a_{L,r}v&\quad\Longrightarrow\quad
                     \|Tv\|\ge c\sqrt r\,\|v\|.
 \end{aligned}}                                                    \tag{3}
$$
实际还可在第二行保留 $(1+rM/\sqrt a)^{-D}$，因 (2) 可选一个充分大的固定 $R/r$ 吸收第二项。该迹并不由普通 $L^2$ 直接读取，使用了真交在相反方向给出的横支撑。

**证明。** 取实偶 Schwartz 函数 $\chi$，$\chi(0)=1$，Fourier 原像支于 $[-1,1]$。置 $v'=\chi(2R\sqrt b)v$。它在 $\mathcal S_{L,r+R}$，因为 $b$ 与 $Q_+$ 强对易，余弦对另一长度的传播速度按此规范为一。$\ell_j(v')=\ell_j(v)$ 用存留稿的逐次乘法，在 $a$ 轴上乘子为一。故 (1) 给
$$
             \|p^a_{L,r}v\|\le (1+R/r)^d\|v'\| .
$$
由 $x$ 支撑，
$$
      \|v(\eta)-(2\pi)^{-1/2}Tv\|_{\mathcal K_a}
                            \le C|\eta| r^{3/2}\|v\| .
$$
对常数项用 $|\chi(2R\sqrt b)|\le C_D(1+RM/\sqrt a)^{-D}(1+R|\eta|)^{-2}$，对余项忽略质量并用同一 $\eta$ 衰减。得到
$$
   \|v'\|\le C_D R^{-1/2}\|(1+RM/\sqrt a)^{-D}Tv\|
                              + C(r/R)^{3/2}\|v\| .
$$
因 $d-1/2=\delta$，得 (2)。在 (2) 中删去质量权，若 $Tv\ne0$，取 $R/r=\max(1,\sqrt r\|v\|/\|Tv\|)$，否则令 $R/r\to\infty$，得 (3)。

不能只靠横反射去掉上述一次误差。物理横反射同时作用于内部空间，可能有内部奇行。可在付出 $a$ 轴的升次后用[任意阶消去 (1)](cancel.md)。本页不保证 $T$ 在整个真交上有下盖，也不保证真交扩大到单轴后 $p^a$ 存留。

[inverse]: ../../20261211-conformal-locality/disk/inverse.md
[survive]: ../../20261211-conformal-locality/disk/survival.md
[tri]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[charge]: ../../20261211-scale-rigidity/mirror/casimir.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
