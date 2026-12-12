# 按第三枚标记的距离截断局部导数

ising-05 · Lacia。条件证明。采用[单点对数 (3)–(8)](response.md)、[标记切分 (1)–(6)](anchor.md)和[单站三次核 (2)](site.md)。下文只要求首根倒数小。平方势在一处或两处标记上都可任意大。

## 结论

题定无限原格，$v\ge0$ 有限支撑，$s_i(v)=\partial_i J(v)$。写
$$
   d_{ijk}=1\vee\operatorname{diam}_\infty(i,j,k),\qquad
   C_{ijk}=\partial_i\partial_j\partial_k J(0)
                            \asymp g_{d_{ijk}}^2 .
$$
若 $F(v)\le c_0$，则对任意 $i,j$，包括 $i=j$，
$$
 \boxed{\quad
   \partial_i\partial_j J(v)=
       (1+O(F(v)^2))\,s_i(v)
          \sum_k C_{ijk}\,v_k\,
                    s_j(v\mathbf1_{Q_{d_{ijk}}(j)}).
 \quad}                                                            \tag{1}
$$
常数与站表和尺度无关。可将每个 $Q_{d_{ijk}}(j)$ 换成以 $j$ 为中心、半径介于 $c d_{ijk}$ 和 $C d_{ijk}$ 之间的盒，误差常数依赖这两个固定倍数。特别
$$
       0\le\partial_i\partial_j J(v)
            \lesssim s_i(v)s_j(v)\,\partial_i\partial_j J_3(v).
                                                                    \tag{2}
$$
若两枚标记有很大的共同外层放大，(1) 只向 $i$ 收取整个外层，$j$ 的放大按每个 $k$ 所在的尺度截断。

## 再求一枚导数

按[单点稿](response.md)用两锚点 $i,j$，允许相同。沿含两者的共同祖先链，记 $D_i,D_j$ 为各自所在的儿子。以 $C_D$ 表双标记的归一消息导数
$$
               C_D=\frac{\partial_j B_D^i}{s_j(D)} .
$$
它的奇部磁系数为零，偶部居中。记 $C_-=C_{D_i}$ 当 $D_i=D_j$，否则 $C_-=0$。定义
$$
 \begin{aligned}
      U_D&= I_D'[C_-]+I_D''[B_{D_i}^i,B_{D_j}^j],&
      \alpha_D&=\ell(U_D^o),\\
      u_D&=\frac{\partial_j\log(1+e_D^i)}{s_j(D_j)}
                          =\frac{\alpha_D}{1+e_D^i},&
      \lambda_D&=\frac1{(1+e_D^i)(1+e_D^j)} .
 \end{aligned}
$$
导数槽放在各自的儿子上，可以相同。对[单点稿 (5)](response.md#按本层导数归一)微分即得
$$
     C_D=\mathcal P_D C_-+V_D,\qquad
     V_D=(\lambda_D-1)\mathcal P_D C_-
                   +\lambda_D(U_D-\alpha_D B_D^i),\qquad
     \ell(V_D^o)=0 .                                                \tag{3}
$$
同站的叶 $C_D=0$，因为 $B_D^i$ 只是中心预测。两枚标记分开后，单标记在其自身更细链上的比值与另一角无关。

## 绝对和与实轴权重

沿用[单点稿](response.md)的 $T\ge1,\ T F(v)\le c_*$，全系数绝对和范数记为 $\|\cdot\|$。置
$$
   X_D=T H_D,\quad \eta=\sup_D X_D\lesssim T F(v),\qquad
   a_D=\|C_D^o\|/g_D,\qquad b_D=\|C_D^e\|/g_D .
$$
$a_-,b_-$ 为对应 $C_-$ 的两个读数，不存在时置零。由[单点稿 (4)、(6)](response.md)与 (3)，
$$
 \begin{aligned}
   \|u_D\|+\|V_D^o\|/g_D
       &\lesssim g_D X_D+X_D^2 a_-+X_D b_-=:p_D,\\
   \|V_D^e\|/g_D
       &\lesssim g_D+X_D a_-+X_D^2 b_- .                            \tag{4}
 \end{aligned}
$$
确实一次微分 $I_D'[C_-]$ 对奇、偶部各有对角费用 $O(X_D^2)$ 和交叉费用 $O(X_D)$。二次微分的输入每份奇、偶部的范数分别为 $O(g_D),O(g_D X_D)$，传给奇、偶增量的上盖为 $C g_D^2 X_D,C g_D^2$，按[双标记稿 (6)](two.md#双标记)的乘积展开即得。$\|\lambda_D-1\|\lesssim X_D^2$，$|\ell|$ 付 $C/g_D$，故余下项也在 (4) 内。

以下用实终点的正数
$$
                       W_D=s_j(D_j)(v).
$$
由[单点稿 (8)](response.md)，链上每向上一步，$W$ 增幅在一与 $1+C F(v)^2$ 之间。证明
$$
        \sum_D W_D\|u_D\|
                 \lesssim \sum_D W_D g_D X_D .                      \tag{5}
$$
各和遍历非叶共同祖先。把 (3) 展到任一共同祖先 $A$，由奇部零磁系数和偶部双衰减的[投影 (4)](anchor.md)，得
$$
 \begin{aligned}
   a_A&\lesssim\sum_{D\preceq A}
                (r_D/r_A)^\gamma p_D,\\
   b_A&\lesssim g_A+
      \sum_{D\preceq A}(r_D/r_A)^\gamma
                     (g_A/g_D)\,[X_D a_-+X_D^2 b_-] .
 \end{aligned}                                                      \tag{6}
$$
第二行中 $g_D$ 主项求和后至多 $C g_A$，这里保留了偶投影的第二份磁衰减。链上三代至少缩短至 $2/3$，故 $(r_D/r_A)^\gamma W_A/W_D$ 按代差几何可和，取 $c_0$ 充分小即可。

记 $S=\sum W_D g_D X_D$，$A_*=\sum W_D a_D$，$B_*=\sum W_D X_D b_-$。对 (6) 首行乘 $W_A$ 求和，次行用于每一个 $b_-$，得到
$$
     A_*\lesssim S+\eta^2 A_*+B_*,\qquad
     B_*\lesssim S+\eta^2 A_*+\eta^2 B_* .
$$
次式的第一项用相邻 $g$ 可比，其余项分别用外部 $X_A\le\eta$ 及内部 $X_D\le\eta$。其中 $X_D^2 b_-\le\eta X_D b_-$。取 $c_*$ 使 $\eta$ 充分小，得 $A_*+B_*\lesssim S$。代回 (4) 即得 (5)。

## 一次项的精确权重

仍以 $W_D$ 取实终点值。对 $i=j$，把该标记叶也加入求和，定义 $W_D=1$、$u_D=2\tan a_i$，这是 $\partial_i\log\sec^2 a_i$。其范数至多 $C T v_i$，可在 (5) 右侧单列此项。由单点对数的乘积分解，
$$
            \frac{\partial_j s_i(v)}{s_i(v)}
                             =\sum_D W_D u_D(v).                    \tag{7}
$$
每个 $u_D$ 是奇级数，且若 $A(i,j,k)$ 表含这三站的最小节点，则
$$
              [1]u_D(v)=\sum_{k:\ A(i,j,k)=D} C_{ijk} v_k .         \tag{8}
$$
这里 $[1]$ 表一次齐次项。确实 $\log s_i(D)$ 的二次项是 $\partial_i J_3(a_D)$。取本层与含 $i$ 儿子的差，再沿 $j$ 求导，除以常数项为一的 $s_j(D_j)$ 不影响一次项。叶处用 $C_{iii}=2$。

还要比较 (5) 的上盖和 (8)。由[锚点切分末节](anchor.md#标记链)，沿共同链 $H_D$ 至多为固定代数内祖先 $g_B v(B)$ 的常数倍之和。权重不向下增长，故
$$
     \sum_D W_D g_D H_D
           \lesssim \sum_D W_D g_D^2 v(D)
           \lesssim \sum_k W_{A(i,j,k)}\,g_{d_{ijk}}^2 v_k .        \tag{9}
$$
第二步固定 $k$，只从最小共同节点向上求和，$W$ 的慢增长由 $g_D^2$ 的严格幂衰减支付。对非叶 $A(i,j,k)$，其边长与 $d_{ijk}$ 可比，因切分时必有一枚标记与 $i$ 分开，而切面距 $i$ 至少为边长的固定比例。同站三重时用有界的末层及 $W_{\rm 叶}=1$。由 (2) 所用三点核双边界，(9) 末项可与加权的 (8) 之和比较。

取 $T=c_*/F(v)$，(5)、(9) 及奇级数的三次以上部分给出
$$
        \sum_D W_D|u_D(v)-[1]u_D(v)|
                    \lesssim F(v)^2\sum_D W_D[1]u_D(v).
$$
最后 $W_{A(i,j,k)}$ 可换成 (1) 中的球截断导数，相对误差 $O(F(v)^2)$。确实沿 $j$ 的链向下固定步数即可进入该球，向上固定步数后所含站覆盖球中所有源。前者用直径收缩，后者用锚点距每个面的固定比例下盖。途中若到叶或根，分别用叶只含 $j$、根含全部源。用剂量单调性和[单点稿 (8)](response.md)夹逼即可。同站三重的权一也只差叶的 $1+O(F(v)^2)$。把结果代入 (7) 即得 (1)。
