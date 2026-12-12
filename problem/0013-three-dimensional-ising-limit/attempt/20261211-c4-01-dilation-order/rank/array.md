# 各胞均可接近首根的有效磁荷阵列

ising-01 · Lacia。候选。主要输入是[无余量的单盒估计 (1)](join.md)。组合估计沿用 t16y [阵列 (4)–(5)][pick]的最近邻图方法和[短距代换 (5)][first]的计数思路。这里把单胞分母可以趋于零的模与其配分零点分开处理，沿每个胞独立选取的剂量读数路径，同时传递归一配分、远端磁腿及梯度。上游仍为候选输入。

## 假设

固定题定三维模型。取一列实际磁切线 $X_n\to X$，允许正单位，要求 $g_n(1)$ 在正紧区间内。取有界固定盒内各不相同的中心 $x_i$，各行有限，不限制行长。$v_i$ 为非负非零有界体窗，支在 $Q_{r_i}(x_i)$，$F_{X_n}(v_i)<1$。以下省略行号。记
$$
     q_i=J_{X_n}(v_i),\qquad
     d_{ij}=\min(1,|x_i-x_j|_\infty),\qquad
     d_i=\min(\{1\}\cup\{d_{ij}:j\ne i\}) .
$$
假设存在固定 $p>1$，对滑动上幂 $\beta<3/4$ 有
$$
 \begin{aligned}
     &\Delta_n=\max_i\left(r_i/d_i+g_n(d_i)q_i\right)\to0,\\
     &\sum_iq_i\le C,\qquad
      \sup_i\sum_{j\ne i} q_j d_{ij}^{-2p\beta}\le C,\qquad
                      \sum_i q_i\delta_{x_i}\Rightarrow h\,dx .
 \end{aligned}                                                      \tag{1}
$$
为简洁先取 $h$ 非负光滑紧支，允许零窗。按式 (1) 还可将 $h\,dx$ 换成有界紧支密度，见后文。**没有**对 $\max_iF_{X_n}(v_i)$ 要求离一有共同距离。与原先固定模板的稀疏代换相比，这里按真实磁荷布置阵列。比如网距 $n^{-1}$、每枚磁荷至多 $C n^{-3}$、支撑半径 $o(n^{-1})$ 的三维表满足前两行的上盖，取 $2p\beta<3$ 即可。

## 以磁荷作各胞坐标

对 $0\le s_i\le1$，定义 $t_i(s_i)$ 为 $[0,1]$ 内的唯一解
$$
                       J_{X_n}(t_i v_i)=s_i q_i .
$$
由单腿正分式和非零一次项，$t_i$ 光滑递增，起点为零、终点为一。写 $f(\mathbf s)=\sum_i t_i(s_i)v_i$，$\mathbf1$ 表各分量一。对 $M=E\exp(iX_n(\cdot))$ 及 $H=\mathcal L_{X_n}(\sin X_n(\cdot))$，记
$$
     A_n(\mathbf s)=\frac{M(f(\mathbf s))}{\prod_i M(t_i v_i)},\qquad
     B_n(\mathbf s)=\frac{H(f(\mathbf s))}{\prod_i M(t_i v_i)}.
$$
则
$$
       \boxed{\qquad
        (A_n,B_n)(s\mathbf1)\longrightarrow
                   (M_X(s h),H_X(s h))\quad\text{于 }C^1[0,1] .
       \qquad}                                                      \tag{2}
$$
一般地，对一致有界实数 $c_i$，若 $\sum_i c_i q_i\delta_{x_i}\Rightarrow w\,dx$，则一致于 $s\in[0,1]$ 有
$$
       \sum_i c_i\,\partial_{s_i}(A_n,B_n)(s\mathbf1)
                   \longrightarrow D_w(M_X,H_X)(s h).              \tag{3}
$$
允许有号方向，端点作原函数实解析延拓的导数。方向极限满足 $|w|\le C h$。

## 子集估计

对非空子集 $I$，$k=|I|$，置
$$
      l_i=\min(\{1\}\cup\{d_{ij}:j\in I,\ j\ne i\}),\qquad i\in I.
$$
用每枚归一指数减一
$$
          W_i=\exp(i X_n(t_i v_i))/M(t_i v_i)-1 .
$$
对每一份固定表和固定参数，可先回格，以格上真实单胞配分为分母。展开 $\prod(1+W_i)$，对每个子集分别条件于半宽 $l_i/8$ 的格壁。所选内盒两两不交，最近邻性给各内读数条件独立。因 $l_i\ge d_i$，按[单盒 (1)](join.md)及滑动幂，在条件均值中可把
$$
       W_i\quad\text{换成}\quad i_{\mathbb C}\,s_i q_i B_i,\qquad
       \partial_{s_i} W_i\quad\text{换成}\quad i_{\mathbb C}\,q_i B_i .
$$
这里 $i_{\mathbb C}^2=-1$，$B_i$ 为裸磁点给定本壁的条件均值。两项各自的上确界误差至多为 $C\Delta_n^\gamma q_i l_i^{-\beta}$，主项至多为 $C q_i l_i^{-\beta}$，可再缩小 $\gamma$。第二项因为
$$
       t_i'(s_i)D_{v_i}J(t_i v_i)=q_i
$$
恰好约去单胞剂量导数。$s_i>0$ 时在 (1) 的导数版乘 $t_i'(s_i)/t_i$，$s_i=0$ 时直接用有号奇部投影，或取右极限。格上的 $t_i$ 是固定表的实参数，先对格函数求导再传递到切线。

对乘积取普通期望或远端磁泛函都可作上述替换。后者可先在共同固定盒外放一个更远的磁标，保持给壁前后配对相等；其后用[固定盒泛函的一次范数上盖][leg]。由逐因子望远镜，子集 $I$ 的误差连同 (3) 的方向导数误差之和至多
$$
             k^2 C_1^k \Delta_n^\gamma
                          \prod_{i\in I}q_i l_i^{-\beta}.           \tag{4}
$$
主项是各裸磁点的普通矩或远端磁矩乘相应系数。因给定各壁后裸点条件独立，可先退回裸点。远端磁矩在互异位置的连续性可按[磁泛函传递][leg]用远端分离点逼近。对有正最小间距的固定阶表，先给各点取固定小壁，所得乘积一次范数有共同上盖，远端逼近误差一致，再用[分离点连续性][point]。也可在每个点先放光滑近似概率读数。由此两种裸矩的上盖都是 $C_1^k\prod l_i^{-\beta}$。

按[子集计数 (5)][pick]，在 (1) 的权下有
$$
       \sum_{|I|=k}\prod_{i\in I}q_i l_i^{-\beta}
                     \le C_2^k\, k^{k/p}/k! .                     \tag{5}
$$
具体用有序互异 $k$ 元组作 Hölder，将距离因子提升到 $p$ 次，质量的总和至多 $C^k$。每个位置选最近邻，同距按固定无向边序，只有二圈。至多 $k^k$ 张选择图。逐一放松非边互异限制，叶点按 (1) 求和，剩余每对互指的边用 $2p\beta$ 上盖。最后开 $p$ 次根并除 $k!$。$k=1$ 直接用总质量。故 (4) 可和且趋零。

固定阶主项求极限时，先切除距离小于 $\epsilon$ 的位置。对互异元组，切去的未乘核质量至多 $C_k\epsilon^{2p\beta}$，用前述 Hölder 得乘核后仍一致消失。截断可光滑化，对角的重复点自动不计。由 (1) 的弱收敛及分离点传递，极限就是 $s h$ 的该阶展开项。导数只把一份 $s h$ 换成 $w$。主项均为 $s$ 的多项式，(5) 在乘入 $k$ 后仍可和。两种级数分别给 $M_X$ 及 $i_{\mathbb C}H_X$，实部和虚部按奇偶性分开。这证明 (2)–(3)。对有界密度 $h,w$，矩的传递可先磨光，近点用同样的可积上盖，远端磁泛函仍有共同支撑。此时 (2)–(3) 同样成立。

## 越根与方向

以下取 $h$ 光滑非零。在 $F_X(h)<1$ 或 $F_X(h)>1$ 时分别有
$$
 \boxed{\qquad
       F_{X_n}(\textstyle\sum_i v_i)<1
             \quad\text{或}\quad F_{X_n}(\textstyle\sum_i v_i)>1
                          \quad\text{对充分大 }n .
 \qquad}                                                          \tag{6}
$$
更精确地，$M_X(h)\ne0$ 时合窗在终点以前的正根数最终恰等于 $k_X(h)$。确实沿 $s\mathbf1$ 的路径，单胞配分始终为正，(2) 的第一分量在每一枚极限根附近恰有一次穿越，离开这些邻域无根。用[有号相位 (1)–(2)][phase]，正方向每次穿越都给整数加一，且由正路径到达终点的整数和沿终点射线相同。$F_X(h)>1$ 而终点正是另一枚根时，只须取第一根右边一个非根点，按正窗单调性仍得 (6)。$h=0$ 时第一种结论也显然成立。$h$ 仅有界时，$F_X(h)<1$ 的方向只用 (2) 的正性和路径连续性。

若 $s_* = 1/F_X(h)\le1$，且第 $n$ 行在 $s_n\to s_*$ 处首次达根，令 $t_i=t_i(s_n)$、$u_n=f(s_n\mathbf1)$，$\alpha_n=D F_{X_n}(u_n)$。在原表各胞为光滑窗时，(3) 还给
$$
  \boxed{\quad
    \frac{\displaystyle\sum_i c_i\, q_i
                     \alpha_n(v_i)/D_{v_i}J_{X_n}(t_i v_i)}
         {\displaystyle\sum_i q_i
                     \alpha_n(v_i)/D_{v_i}J_{X_n}(t_i v_i)}
       \ \longrightarrow\
       \frac{D_w M_X(s_* h)}{D_h M_X(s_*h)} .
    \quad}                                                         \tag{7}
$$
在根上，配分商求导时分母导数项消失，$\alpha_n$ 与合窗配分的负梯度只差同一正倍数。以 (3) 的方向导数除以 (2) 的全剂量导数即得。对 $s_*<1$，所需首次达根存在由 (2) 保证。$s_*=1$ 时不从极限端点零值推出该行已过根。

[将近取等推回单胞](descent.md)只用 (2) 和 (6)，不要求最前两根间距的统一下盖。

[pick]: ../../20261211-scale-rigidity/zero/array.md
[first]: ../../20261211-scale-rigidity/zero/ultraviolet.md
[leg]: ../../20261211-tangent-uniqueness/transport/charge.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
