# 只比一个正高度磁点和一个物理距离

采用[同一虚移 (1)–(3)](branch.md)、[单边判据](bound.md)、[磁零点 (1)–(7)](residue.md)、[角平均 (2)–(5)](average.md)及各自的候选前提。本页结合[对数平均引理](walk.md)去掉判据中显式的首谱、幂权和角平均。仍有一个尚未证明的比较方向。目标为[固定临界模型的完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。

## 判据

在每枚实际切线 $Y$ 上，写 $K=K_Y$，$K(1)=1$，$u_h=e^{-hA}\xi(0)$ 是正高度磁点的真面预测，$\|u_h\|^2=K(2h)$。$v$ 为半径一递增单位非真空首态，$P$ 是一根水平轴动量。令
$$
     0<L<1,\qquad
     \theta=\sqrt{1-L^2},\qquad h=\sqrt{1+L^2}-1,\qquad
      z_L=\frac{e^{\theta P}v}{\|e^{\theta P}v\|}.
$$
在所列输入下有
$$
 \boxed{\quad
  \text{完整 C}\quad\Longleftrightarrow\quad
    \liminf_{L\downarrow0}\ \inf_{Y\text{ 实际切线}}
             \frac{|\langle u_h,z_L\rangle|^2}{K_Y(L)}\ge1 .
        \quad}                                                       \tag{1}
$$
这里只用二次向量。换言之，$u_h$ 在虚移首态直线上的投影长度，须渐近至少达到 $\|u_{L/2}\|$。归一磁单位可任取，同一份 $Y$ 上两边同时变化。若 C 成立，每个 $L$ 都恰好相等。**未证明 (1) 右侧。**

## 正高度和真实单位

写 $s=1-\theta$，$\lambda=\lambda_Y$，$a=\lambda/2$，$Z_s=e^{\theta P}v$。引入
$$
       \Phi^0_Y(s)=(2L^2)^a\langle u_h,Z_s\rangle,\qquad
       \mathcal P_Y(s)=(2L^2)^\lambda K_Y(L)\|Z_s\|^2 .
$$
(1) 的比值就是 $|\Phi^0_Y(s)|^2/\mathcal P_Y(s)$。因 $L^2=2s-s^2$，$\mathcal P_Y(s)\asymp\mathcal D_Y(s)$ 一致。与[临界枝稿 (1)](branch.md)的 $q$ 相比，$h=q+O(s^2)$ 且两者均为 $s+O(s^2)$。由 $\|\partial_t u_t\|\le C g_Y(t)/t$，有
$$
    \|u_h-u_q\|\le C s g_Y(s).
$$
这里导数上盖可直接由物理半群的谱及滑动幂得到。$(1+h)^2-\theta^2=2L^2$，因此
$$
 \boxed{\quad
       |\Phi^0_Y(s)-\tilde c_Y(s)b(Y)|
                 \le C s^\eta\sqrt{\mathcal P_Y(s)},\qquad
       \tilde c_Y(s)=1+O(s),\quad
       \eta=\min\{1-\beta+\alpha/2,1-\beta/2\}>0 .
       \quad}                                                       \tag{2}
$$
确实将临界枝稿的读数乘 $(2L^2/[(1+q)^2-\theta^2])^a$ 后换磁点高度，后一误差除以 $\sqrt{\mathcal P}$ 至多 $C s g_Y(s)/g_Y(L)\le C s^{1-\beta/2}$。

若 (1) 右侧成立，则 (2) 迫使全部 $b(Y)\ne0$，且一致有
$$
          \mathcal P_Y(s)\le(1+o(1))|b(Y)|^2 .
                                                                    \tag{3}
$$
特别[磁零点稿 (1)](residue.md)的前提以 $\kappa=0$ 成立。反向，若有 C，则 $K(R)=R^{-\lambda}$ 且 $v=2^a u_1$，见[反向](bound.md#必要性与反向代价)。实平移的二点解析到虚移，得
$$
      |\langle u_h,z_L\rangle|^2
            =\frac{K(\sqrt{(1+h)^2-\theta^2})^2}{K(2L)}
            =K(L).
$$

## 所有固定倍率有同一末端

固定任意起始切线 $X$。取任意 $r_j\to\infty$ 使 $Y_j=X_{[r_j]}\to Y_*$，$\lambda_{Y_j}\to d>1$，$b_* = b(Y_*)\ne0$。对每个固定 $T>0$，取
$$
      X'=X_{[T/\sqrt2]},\qquad
      r'_j=\sqrt2\,r_j/T,\qquad
      L_j=T/r_j,\qquad 1-s_j=\sqrt{1-L_j^2}.
$$
于是 $(X')_{[r'_j]}=Y_j$，$l_{s_j}=L_j/\sqrt2=1/r'_j$，完全吻合[磁零点稿](residue.md)。对应的弱极限记为 $Z'$，长度分布记为 $C'_S$。各 $T$ 可分别抽列，下面只用 $X$、$d$ 相同。由于
$$
   \mathcal P_{Y_j}(s_j)
       =[4(1-s_j/2)]^{\lambda_{Y_j}} K_{X'}(\sqrt2)
                                      \|Z'_{\epsilon_j}\|^2,
$$
由 (3) 及弱下半连续得
$$
                 4^d K_{X'}(\sqrt2)\|Z'\|^2\le |b_*|^2 .            \tag{4}
$$
这一步使用 (1) 右侧对全部趋零距离的量词，不能直接只在二幂列上用 (4) 处理任意 $T$。

## 比较指数与首谱分开

令 $2\alpha\le e\le2\beta$，这是任一比较参数。使用[角平均稿 (2)](average.md)中参数为 $e$ 的窗 $F_S^{(e)}$，另记
$$
       H_{e,X}(S)=\frac{\|I_X F_S^{(e)}\|^2}{n_e(S)},\qquad
       F_e(x)=\exp(e x)K_X(\exp x),\qquad h_e(x)=H_{e,X}(\exp x).
$$
此处 $h_e$ 是一元函数，区别于正高度 $h$。两份函数满足[对数平均引理 (1)](walk.md)，其中 $u=2\alpha,v=2\beta$。具体有
$$
                    H_{e,X}(S)\asymp S^e K_X(S).
$$
确实 $\rho_X([0,c/S])\asymp S K_X(S)$ 对每个固定 $c>0$。上盖直接用 Laplace 表示，下盖在大固定 $B$ 处用
$\int_{m>c/S}e^{-B S m}d\rho_X\le e^{-Bc/2}\int e^{-B S m/2}d\rho_X$，后者与整份 Laplace 积分之比趋零，使用定倍比较。窗在零附近为 $S^{e-1}$ 的正倍数，取 $c$ 小即得下盖。上盖用角平均稿的衰减 $|F_S^{(e)}(m)|\le C S^{e-1}(1+mS)^{-e/2}$，按 $mS$ 的二幂带用 $\rho_X([0,2^k/S])\le C 2^{k(2\beta-1)} S K_X(S)$。常数均可在所用紧段中统一。

角平均稿 (4) 的第二、三行在参数 $e$ 下直接给
$$
                        A F_e=W_e h_e ,                            \tag{5}
$$
核的记号见[对数平均引理](walk.md)。事实上以 $T=\exp x$，$S=T\exp y$，概率权 $(2T)^e w_{e,T}(S)n_e(S)dS$ 正是 $W_e(dy)$，另一侧为对 $2T\cos t$ 的平均。

对 (4) 的每份 $Z'$，按磁零点求值和长度支撑，仍可用参数 $e$ 的窗测参数 $d$ 的长度初值。由 $F_S^{(e)}(0)=n_e(S)/c_e$ 得
$$
       \|C'_S\|^2\ge |b_*|^2\frac{c_d^2}{c_e^2}
                                  \frac{n_e(S)}{H_{e,X'}(S)} .
$$
以 $w_{d,\sqrt2}$ 积分，左边是 $\|Z'\|^2$。为核对常数，任给 $t>0$，换元 $S=t\exp y$ 并作 Beta 积分，有
$$
       \frac{c_d^2}{c_e^2}w_{d,t}(S)n_e(S)dS
                 =2^{-d} t^{e-2d}
                       C_{d,e}\, W_{d,e}(dy) .                     \tag{6}
$$
这里 $c_d=1/(\sqrt{2\pi}\,2^{d/2}\Gamma(d/2))$。确实 $n_e(S)/c_e^2=2^e\Gamma(e/2)^2 S^{e-1}/\Gamma(e)$，积分中两个 Beta 参数为 $(e+1)/2,d-e/2$。故在 $t=\sqrt2$ 使用 (4) 给
$$
        C_{d,e}\,(\sqrt2)^e K_{X'}(\sqrt2)
              \int\frac{W_{d,e}(dy)}{H_{e,X'}(\sqrt2\exp y)}
                      \le1 .
$$
伸缩 $X'=X_{[c]}$ 时，实际质量测度是 $m\mapsto cm$ 的推前除以 $cK_X(c)$，所以 $H_{e,X'}(S)=H_{e,X}(cS)/(c^e K_X(c))$。取 $c=T/\sqrt2$ 即得
$$
                      C_{d,e} F_e\,W_{d,e}(1/h_e)\le1              \tag{7}
$$
对所有 $x=\log T$ 成立。这里使用的都是同一 $d$，没有把变化半径上的首谱事先设为常数。

## 整场

由 (5)、(7) 及[对数平均引理](walk.md)，$d\in[2\alpha,2\beta]$，$F_d$ 恒定。轴距一归一给 $K_X(R)=R^{-d}$。在 $T=\sqrt2$ 的 (4) 中 $X'=X$，于是 $\|Z'\|^2\le (2\sqrt2)^{-d}|b_*|^2$。[角平均 (1)](average.md)给反向且 $\mathcal H_d(X)=1$，取等后由长度交织认出 $X$ 的整场尺度律。故所有实际切线都固定，按[闭合标准](../HANDOFF.md#闭合标准)得到完整 C。整场识别与慢漂移排除均保留其候选输入。
