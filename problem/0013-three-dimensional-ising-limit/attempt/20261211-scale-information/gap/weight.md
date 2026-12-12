# 在正剂量处按消去阶数计价

ising-04，Lacia。用[复剂量扇区 (3)–(4)](sector.md)、[低势截取 (2)–(3)](odd.md)及 09 端[小势整盘 (2)–(6)][disk]和各自的候选前提。题定的三维最近邻零场临界无限自由格，非负有限表 $h$ 支在 $B_r(o)$。本页所有剂量都是由一份表共同乘以正数给出。记 $\pi$ 为给定固定充分大倍 $r$ 壳的零场条件期望。

## 权与截断

令 $a=\sum_i h_i>0$，$b_i(h)=\partial_i Q(h)$，其中 $Q$ 为远端磁荷。对 $s>0$ 的解析函数 $F$，定义
$$
     F_j=\frac{(-1)^j}{j!}F^{(j)}(1),\qquad
     R_n F=F(0)-\sum_{j=0}^{n-1}F_j .
$$
下标 $j=0$ 给的是 $F(1)$。$n\ge1$ 是固定整数，$F(0)$ 取右极限。置
$$
  l(s)=\frac{Q(\sqrt s h)}{\sqrt s},\quad
  D_n(h)=R_n l,\quad
  p_i=1-b_i(h),\quad
  P_\alpha(h)=\sum_i h_i p_i^\alpha\quad(\alpha\ge0),
$$
$P_0=a$。则
$$
 \boxed{\qquad
     l(0)=a,\quad l_j\ge0,\quad
     a\ge D_n(h)\ge c_n P_n(h),\qquad
     D_1(h)=a-Q(h)\asymp P_1(h).
 \qquad}                                                            \tag{1}
$$
证明。由[完全单调性][del]，$b_i(\sqrt s h)$ 完全单调，在零取一。可直接用有限图协方差除以零场二点先自由耗尽再送远，固定表极限在零点连续。给出所需的 Laplace 表示的直接说明。记此函数为 $b(s)$，在右半平面解析，由固定表 Lee–Yang 和远端线性泛函。任意 $T>0$，$\{(-T)^j b^{(j)}(T)/j!\}$ 是和为一的非负数列，按从正侧趋于零的 Taylor 展开及单调收敛。这给 $j/T$ 上的概率，其 Laplace 变换为 $b(T(1-e^{-s/T}))$。让 $T\to\infty$，在 $[0,\infty]$ 上取弱极限，$s>0$ 时变换为 $b(s)$，再由零点连续性排除无穷质量。

故对某些非负随机量 $X_i$，
$$
     l(s)=\sum_i h_i\int_0^1 b_i(t\sqrt s h)\,dt
               =\sum_i h_i E\int_0^1 e^{-s t^2 X_i}dt .
$$
这给 $l_j$ 的非负性，而且
$$
     D_n(h)=\sum_i h_i E\int_0^1
                 \Pr\{\operatorname{Poisson}(t^2 X_i)\ge n\}\,dt .
$$
在 $1/2\le t\le1$ 用 Poisson 尾下盖 $c_n(1-e^{-X_i})^n$，再用 Jensen。最后一项见[低势截取 (2)](odd.md)。每个 $D_n(h)$ 都严格正，由 (1) 和该稿的 $D_1(h)\ge c q_r a Q(h)^2$。

## 两种外壁读数

写 $W_a=\exp(\sigma(a))/E_0\exp(\sigma(a))$，用 $\mathrm o,\mathrm e$ 表全局翻号的奇偶部。定义
$$
     f(s)=\frac{\pi W_{\sqrt s h}^{\mathrm o}}{\sqrt s},
                   \qquad
     e(s)=\frac{\pi W_{\sqrt s h}^{\mathrm e}-1}{s} .
$$
皆按 $s=0$ 处解析延拓。$f(0)=\pi\sigma(h)$，$e(s)$ 零均值。则对全部 $j\ge0,n\ge1$，
$$
 \boxed{\begin{aligned}
   \|f_j\|_\infty&\le C_j g_r P_j(h),&
   \|R_n f\|_\infty&\le C_n g_r P_n(h),\\
   \|e_j\|_\infty&\le C_j g_r P_{j+1/2}(h),&
   \|R_n e\|_\infty&\le C_n g_r P_{n+1/2}(h)
                        \quad\text{若全表低势}.
 \end{aligned}}                                                     \tag{2}
$$
上式只有右下项需全表低势，即以下无需删去任何站。另有
$$
   \ell(f_j)=l_j,\qquad \ell(R_n f)=D_n(h),\qquad
   \sup_{|s-1|\le c}\{\|f(s)\|_\infty+\|e(s)\|_\infty\}
                  \le C g_r Q(h)\le C .                            \tag{3}
$$
远荷恒等式因为在内壳投影与所有更远磁站的配对不变，且固定有限维的远荷可与源坐标微分交换。复盘最后一项由[扇区 (3)](sector.md)在 $z=\sqrt s$ 使用，$c_z$ 在固定正紧段，按 GHS 有 $Q(c_z h)\le C Q(h)$。

### 高损失站

固定充分小的 $\delta>0$，去掉 $p_i>\delta$ 的站，得 $h'$。按[扇区 (4)](sector.md)，$f,e$ 在 $|s-1|\le c$ 上改变至多 $C g_r\sum_{p_i>\delta}h_i$。$f(0)$ 也只有同阶改变，由单站臂。因此除未主张的强场 $R_n e$ 外，(2) 的这一部分全部由 Cauchy 上盖，每项均可用相应的 $P_\alpha(h)$ 支付。这里至关重要的是圆盘围绕正实值一，原表的首根可以任意接近零。

### 低损失站

令 $T_i=V_i(h')$ 为[二幂势](parity.md#记号)。由[低势截取 (2)–(3)](odd.md)，可先令 $\delta$ 足够小，使 $\sup T_i$ 在任意给定的正阈值以下，且每个保留站满足
$$
             T_i\le C(1-b_i(h'))\le C p_i .
$$
按 09 [势的顺序][disk]，将各站按 $T_i$ 递增加入，平手任意。记第 $i$ 站正在加入时的表为 $u$，容许在本站只加了一部分。$\sup_x V_x(u)\le C T_i$，因为每个已加站的势至多 $T_i$，再用最近站的二倍球。于是
$$
        H_i(z)=\left.\partial_{a_i}\pi W_a\right|_{a=z u},
       \qquad
        \sup_{|z|\le c_0/\sqrt{T_i}}\|H_i(z)\|_\infty\le Cg_r .       \tag{4}
$$
用[小势整盘 (2)][disk]，$c_0$ 为小固定数，再取 $\delta$ 使半径至少四。零剂量站无需加入。

将 $H_i(z)$ 分成偶次方 $U_i(z^2)$ 与奇次方 $z V_i^*(z^2)$。加站时 $\partial_{u_i} f(s)=U_i(s)$，$\partial_{u_i} e(s)=V_i^*(s)$，因为 $W_{-a}(\sigma)=W_a(-\sigma)$，对 $u_i$ 求导另有因子 $\sqrt s$。用 (4) 在 $|s|=c_0^2/T_i$ 上得到 $U_i,V_i^*$ 的上盖分别为 $C g_r,Cg_r\sqrt{T_i}$。在 $s=1$ 处展开，$j$ 阶 Taylor 系数上盖各再乘 $C_j T_i^j$，从 $n$ 阶起到零点的余项各乘 $C_n T_i^n$，可直接对半径至少十五的圆用几何级数。沿加站路径积分并求和，得 (2)。强表上 $e(0)$ 可能涉及过大的二次项，后面不用。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性
[disk]: ../../20261211-ising-c4-09/projection/odd.md#单站的复圆盘
