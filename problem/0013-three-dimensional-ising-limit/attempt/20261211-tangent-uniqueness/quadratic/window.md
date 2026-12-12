# 单站预测只需一列有限自由盒

沿用[偏置重叠](offset.md)的两次预测量 $A(t)$、预测方差除以偏置平方 $C(t)$。先在无限自由态下只许使用 $Q_L=[-L,L]^3\cap\mathbb Z^3$ 内的 $Z_t(x)=\sigma_x(\tau_x+\sqrt t)$，对应量记为 $A_L(t), C_L(t)$。取小 $t>0$，使 $v_R=\chi_R/R^3\asymp t$，例如取首个 $v_R\le t$ 的二幂。对任意整数 $L\ge R$ 有
$$
 \begin{aligned}
 0\le C(t)-C_L(t)&\le C_*\,\frac RL\left(1+\log\frac LR\right),\\
 |A(t)-A_L(t)|&\le C_* \left[\frac RL\left(1+\log\frac LR\right)\right]^{1/2}.
 \end{aligned}                                                     \tag{1}
$$
这两个误差不需要径向性。以下还把观察盒置于明确大小的有限自由宿主，得到没有预选尺度、没有内层极限的判据。

对每个充分大整数 $n$，取
$$
     t=1/n,\qquad L=\lceil n\log(2n)\rceil,\qquad M=n^3.
$$
以有限自由盒 $Q_M$ 的二点在 $Q_L$ 上的主子矩阵为 $G_n$。记 $e_0$ 为原点单位向量，置
$$
        w_n=(G_n\circ G_n+n^{-1}G_n)^{-1}G_n e_0,\qquad
        a_n=n^{-1}w_n^\top G_n w_n .
$$
则
$$
                  a_n=A(1/n)+O\left(\sqrt{\frac{1+\log\log n}{\log n}}\right).
                                                                     \tag{2}
$$
因此在[偏置重叠定理](offset.md)的径向性输入下，原格方差归一二点沿全体实宽唯一，当且仅当这个单一有限矩阵数列 $a_n$ 收敛。未证明该数列的实际收敛。

## 观测区域的截断

沿用[正源二次对偶](overlap.md)的 $g,b$，动量取环面最大范数，$d_*k$ 用归一 Haar 测度。写
$$
       W=b+t g,\qquad h(k)=\frac{t g(k)}{b(k)+t g(k)}.
$$
由最优投影系数 $h/\sqrt t$ 和投影余项的正交性，
$$
 C(t)-C_L(t)= t^{-2}\inf_{P}
               \int |h(k)-P(k)|^2 W(k)\,d_*k,
$$
其中 $P$ 跑遍 Fourier 指标在 $Q_L$ 的实偶三角多项式。只需实偶系数，因为权和目标均实偶。

对位移 $\xi$，置 $d=|\xi|$、$a=Rd$。先证
$$
 \int |h(k+\xi)-h(k)|^2 W(k)\,d_*k
 \le C_* t^2\big[a(1+\log_+(1/a))+a^3\big].                         \tag{3}
$$
零位移单独为零。在 $|k|\le4d$ 用 $0\le h\le1$，代价至多
$C_*(v_s^2+t v_s)$，$s=1\vee d^{-1}$，因为 $b,g$ 在此球内积分分别与 $v_s^2,v_s$ 可比。由[尺度比较 (2)](overlap.md)，当 $a\le1$ 时 $v_s/t\lesssim a$，当 $a\ge1$ 时 $v_s/t\lesssim a^{3/2}$，正好得到 (3) 所需上盖。

再取 $|k|\asymp\rho$ 且 $|k|>4d$ 的一枚二幂壳。$g,b,W,h$ 在固定倍扩大的壳 $\rho/4\le|k|\le4\rho$ 上各自只差有界倍数，此处 $\rho$ 可取壳的外半径。记代表值为 $g_\rho,b_\rho,W_\rho,h_\rho$。由于 $g,b$ 逐坐标的绝对值非增，沿任一坐标的截面，在每个同号区间上 $h=tg/W$ 的总变差至多 $C_* h_\rho$。$b$ 的单调性见[投影稿 (6)](projection.md)。逐坐标移动 $\xi$，线段均在扩大壳上，每一截面只有固定个区间（跨环面接缝时再分一次）。一维平移的 $L^1$ 误差至多为位移乘总变差，故平方误差对 $k$ 积分至多 $C_*h_\rho^2\rho^2 d$。乘权后该壳的代价至多
$$
 C_*W_\rho h_\rho^2 \rho^3(d/\rho)
     \le C_*' t^2\min(1,R\rho)(d/\rho).
$$
事实上 $Wh^2=t^2(g^2/b)\cdot b/(b+tg)$，$g^2/b\asymp\rho^{-3}$，$b/g\lesssim t R\rho$ 于 $\rho\le R^{-1}$。对 $\rho\gtrsim d$ 求和，$\rho\ge1/R$ 的部分为几何级数，$\rho<1/R$ 的每壳至多 $C_* t^2 a$，得 (3)。

取非负偶核 $K_L$，积分为一，Fourier 指标支于 $Q_L$，且 $K_L(\xi)\le C_N L^3(1+L|\xi|)^{-N}$。例如把固定实偶光滑函数支于 $(-1/2,1/2)^3$，在 $L^{-1}\mathbb Z^3$ 上采样作三角多项式，将模平方归一化即可，衰减由 Poisson 求和得到。用 $P=K_L*h$，由 Jensen 和 (3) 得
$$
 t^{-2}\int |h-P|^2 W\,d_*k
 \lesssim (R/L)(1+\log(L/R))+(R/L)^3 ,
$$
从而证明 (1) 的首式。由于
$$
 A(t)=t^{-1}\|E[\Pi_t\sigma_0\mid\sigma]\|_2^2
$$
且区域限制后也有同一恒等式，条件期望收缩及投影差的勾股式给
$|\sqrt{A(t)}-\sqrt{A_L(t)}|\le\sqrt{C(t)-C_L(t)}$。用[单站估计 (3)](offset.md)的 $A(t)\lesssim1$ 得 (1) 的末式。

## 在有限自由盒内实现

记 $G$ 为无限格二点在 $Q_L$ 上的主子矩阵，$G'=G_n$。以下矩阵范数取 $\ell^2$ 算子范数。由[六面比较](../paper/local.tex)证明中完整盒的误差界，以及 $L=o(M)$，
$$
                0\le G_{ij}-G'_{ij}\le C_*/M\qquad(i,j\in Q_L).
$$
写 $S=G\circ G+tG$、$v=G e_0$、$w=S^{-1}v$，撇号表示相应有限量。$S,S'$ 皆有一致正谱下界。确实 $G,G'\succeq cI$ 来自分别条件于奇偶两类站点后的独立单站方差下界，再用 $(G-cI)\circ G\succeq0$ 和单位对角。行和上界给
$$
 \|S-S'\|\le C_*(L^2+t L^3)/M,\qquad
 \|v-v'\|_2\le C_*L^{3/2}/M.
$$
用 $\epsilon=(L^2+tL^3)/M$，$\|z\|_S^2=z^\top S z$，于是 $S'$ 和 $S$ 相对只差 $O(\epsilon)$。投影公式给
$$
 \|w\|_S^2=C_L(t)\lesssim\log(1/t),\quad
 t\, w^\top G w=A_L(t),\quad
 S'(w'-w)=v'-v+(S-S')w .
$$
故 $\|w'-w\|_S\lesssim\epsilon\sqrt{\log(1/t)}$。用 $tG'\preceq S'$ 及 $t\|G-G'\|\lesssim t L^3/M$ 得
$$
       |t(w')^\top G' w'-t w^\top G w|
                            \lesssim\epsilon\log(1/t)
                            =O(n^{-1}\log^4 n).
$$
$v_R\lesssim1/R$ 给 $R\lesssim1/t$，代回 (1) 即得 (2)。

最后由 $A(t)=E[t/(u(K)+t)^2]$ 可知 $|tA'(t)|\le A(t)\lesssim1$。在 $1/(n+1)$ 与 $1/n$ 之间的变化量趋零，所以整数倒数序列读出的极限控制整个 $t\downarrow0$。若再有[严格上端幂界](../rigidity/upper.md)，$R\lesssim t^{-1/(1+\eta)}$ 对某个 $\eta>0$ 成立，因而在 (2) 中也可取 $L=n$ 并得到某个固定负幂的误差。
