# 两个给定位置和一个给定份额的局部密度

Lacia，ising-max-02。使用[份额 (1)–(5)](share.md)的题定模型、平台、系数与其候选前件。简写 $D_w=w(1-w)$，$Z_U^\circ$ 按 03 [质心规范](../../20261211-ising-c4-03-even-channel/cone/read.md)；这是低质量磁点的对偶代表。定义
$$
   L_U(t)=\|e^{-t\Lambda^2/2}Z_U^\circ\|^2,\qquad
   R_{U,c}(w)=\pi\sqrt{D_w}\,|d(c_1,c_2,w)|^2
      \int_0^\infty |F(b)|^2
          L_U((1-w)b)L_U(wb)\frac{db}{b^2} .
                                                                    \tag{1}
$$
$L_U(t)\asymp 1/h_U(\sqrt t)^2$，$h_U(v)=\sqrt{K_U(1/v)/v}$，由全奇短带 (1) 与长度二幂分片。$R_{U,c}$ 在内紧份额上连续，连同一阶导数有共同上盖，在 $\psi$ 支撑外为零。$d$ 用 $X$，$L_U$ 用 $U$。

令 $\gamma_0=\min(2\eta,3/2-2\beta)$。任取 $0<\gamma<\gamma_0$。中心盒内、所有区间 $I\subset[0,1]$、$|I|\ge h^\gamma$ 上一致有
$$
 \boxed{\quad K_X(h)^2
       \|\mathbf1_{\tau\in I}\, e^{-V_c/(2h^2)}x\|^2
             =\int_I R_{X_h,c}(w)\,dw+o(|I|).
       \quad}                                                       \tag{2}
$$
当 $F$ 非零、$d$ 在该窗内绝对值有固定正下界时，两边主项均为 $\asymp|I|$。未将锐份额窗当作型域乘子。

## 常数与去平滑

按逐中心稿的 $X_j$ 规范，质心 Gaussian 平方积分为 $\pi/b$，两份测度为
$(4\pi)^{-2}db\,dw/(bD_w)$，系数模方带 $(4\pi)^2D_w^{3/2}$，即得 (1)。以 $\mu$ 表 (2) 左侧的正测度。取
$\gamma<\gamma'<\gamma_0,\ N=\lfloor h^{-\gamma'}\rfloor$。归一三角多项式
$N^{-1/2}\sum_{j=0}^{N-1}e^{2\pi ij(w-t)}$
的模方是 Fejér 核 $P_N(w-t)$。由份额稿 (1)，在圆上
$$
          \|P_N*(\mu-R_{X_h,c}\,dw)\|_\infty=o(1).
$$
所以 $\mu(J)\le C(|J|+N^{-1})$ 对任意区间都成立，先用 $P_N\ge cN$ 于原点半径 $1/(3N)$，再覆盖。将 $\mu(I)$ 换为 $\int_I P_N*\mu$ 时，按平移量 $u$ 的对称差，其费用至多 $C\int(\operatorname{dist}(u,\mathbb Z)+N^{-1})P_N(u)du=O(N^{-1}\log(2N))$，用 $P_N\le\min(N,C/(Nu^2))$ 于 $|u|\le1/2$ 即得。连续密度侧同样成立。这是 $o(h^\gamma)$，得到 (2)，端点开闭任意。

## 位置概率的读法

在 $I$ 缩向内点时，(2) 给的是单位份额长度的强度。可用任一固定 $0<C_1<C_2$ 把指数窗换作 $\mathbf1_{C_1\le q_{h,c}\le C_2}$，右侧改为在相同 $V^\otimes$ 窗上对 $|\mathcal A_{X_h}(c)|^2$ 积分。先对光滑紧窗平方按份额稿 (1) 重复上述证明。再用两个质心的 Lebesgue 面积变量，固定 $b,w$ 和内部长度后，宽度 $\epsilon$ 的 $V^\otimes$ 窗在质心上的面积至多 $\pi\epsilon/b$；在固定紧窗内两份内部长度均有界。因此边条右侧至多 $C\epsilon |I|$，可夹逼。$C_1=0$ 同样成立，此时对每个 $C_2>0$，若 $|d|$ 有固定正下界且 $F$ 非零，主项有一致严格下界乘 $|I|$，由两份短长度下盖可见。
