# 三个核心站和任意多外围站

本篇证明[逆二点阵稿](order-inverse.md)的 (1) 在一类树宽三的图上成立。以下的外围站可以同时连接三个核心站，不要求度一。

**结论**　零场有限铁磁图上，若存在三站 $a,b,c$ 使每条边至少接触其中一站，则
$$
 \boxed{\qquad -(G^{-1})_{ij}\ge
      F_{G_{ij}}(J_{ij})
      =\frac{\sinh(2J_{ij})}
                 {2(\cosh(2J_{ij})-G_{ij}\sinh(2J_{ij}))}
                  \quad(i\ne j).\qquad}                          \tag{1}
$$
特别，物理图上若有两个站覆盖全部边，可取这两站和鬼点为核心。于是无论其余站数、各站的非负场和各正边强度如何，[单站删场比较](order-inverse.md#单站删场作用到全图)及配额流的 $\psi_i>1/2$ 都成立，按有场的连通分支解释。

## 三站的四个奇字符

先证逆阵非对角非正。若有直接的核心边，可用一个新的外围站分成两段，使两段耦合的双曲正切之积等于该边双曲正切。这样旧站边际不变。从细分图的逆阵消掉新增站就是旧站逆阵，正定 M 矩阵在这一步封闭。所以以下假设没有直接核心边。

写 $s=(\sigma_a,\sigma_b,\sigma_c)$，$\tau=\sigma_a\sigma_b\sigma_c$。外围站以 $i$ 编号，给定 $s$ 时相互独立，各有有效场
$$
     h_i(s)=A_i\sigma_a+B_i\sigma_b+C_i\sigma_c,\qquad A_i,B_i,C_i\ge0 .
$$
按整体翻号取商，核心的四个代表为 $s^0=(+++)$、$s^a=(-++)$、$s^b=(+-+)$、$s^c=(++-)$。记
$$
    L_{ir}=\cosh h_i(s^r),\quad t_{ir}=\tanh h_i(s^r),
       \qquad r=0,a,b,c.
$$
设四个翻号类的概率为 $p_0,p_a,p_b,p_c$。则 $p_r\propto\prod_i L_{ir}$。定义
$$
 u_i=\frac{L_{i0}L_{ic}}{L_{ia}L_{ib}},\qquad
 v_i=\frac{L_{i0}L_{ib}}{L_{ia}L_{ic}},\qquad
 w_i=\frac{L_{i0}L_{ia}}{L_{ib}L_{ic}},
 \qquad
 U=\prod_i u_i,\quad V=\prod_i v_i,\quad W=\prod_i w_i .
$$
这些量都至少为一，如 $L_{i0}L_{ic}-L_{ia}L_{ib}=\sinh(2A_i)\sinh(2B_i)$。记
$$
 x=p_0/p_a=\sqrt{UV},\qquad
 y=p_0/p_b=\sqrt{UW},\qquad
 z=p_0/p_c=\sqrt{VW}.
$$

取四个奇字符 $\phi=(\sigma_a,\sigma_b,\sigma_c,\tau)^\top$。外围站的条件均值都是奇函数，写成
$$
 f_i(s)=t_{ir}\ \ (s=s^r),\qquad
 f_i(s)=\sum_{\alpha=a,b,c}\ell_{i\alpha}\sigma_\alpha-b_i\tau.
$$
置
$$
  P_{i\alpha}=2L_{i0}(\ell_{i\alpha}-b_i)=L_{i0}(t_{i0}-t_{i\alpha}),
     \qquad Q_i=4L_{i0} b_i .
$$
核心计算是
$$
 \begin{aligned}
 P_{ia}P_{ib}=u_i-1,\quad P_{ia}P_{ic}=v_i-1,\quad
 P_{ib}P_{ic}=w_i-1,\qquad Q_i=P_{ia}P_{ib}P_{ic}.
 \end{aligned}                                                     \tag{2}
$$
确实 $P_{ia}=\sinh(2A_i)/L_{ia}$，其它两个同理。又
$$
 Q_i=L_{i0}(t_{ia}+t_{ib}+t_{ic}-t_{i0})
          =P_{ia}(w_i-1)
$$
用 $t_{ib}+t_{ic}=\sinh(2A_i)/(L_{ib}L_{ic})$。故 $P_{i\alpha},Q_i$ 均非负，零耦合也适用。

给定核心后剩余噪声 $\sigma_i-f_i(s)$ 两两正交且与 $\phi$ 正交，其方差为
$$
 d_i=\sum_r \frac{p_r}{L_{ir}^2}
      =\frac{p_0}{L_{i0}^2}D_i,\qquad
 D_i=1+\frac{u_i v_i}{x}+\frac{u_i w_i}{y}+\frac{v_i w_i}{z}.       \tag{3}
$$

## 线性投影中的第四个坐标

先将 $\tau$ 也作为一个站保留。$H=E\phi\phi^\top$ 的逆为
$$
       H^{-1}=\frac1{16}\sum_{r=0,a,b,c}
                         \frac{\phi(s^r)\phi(s^r)^\top}{p_r},
$$
因为四个列向量两两正交、长度均为二。新增外围站后，完整二点阵的逆对应二次型
$$
 \xi^\top H^{-1}\xi+
   \sum_i\frac{(\eta_i-\sum_\alpha\ell_{i\alpha}\xi_\alpha
                                      +b_i\xi_\tau)^2}{d_i}.
$$
这是把上节末的正交分解直接求逆。现在将 $\xi_\tau$ 换成 $\xi_\tau+\xi_a+\xi_b+\xi_c$ 再消去 $\xi_\tau$，所得正是实际 $G^{-1}$，因为对最后一个坐标取极小不受该平移影响。记换元后未消元的矩阵为 $M$。由 (2)–(3)，
$$
 \begin{aligned}
 16p_0 M_{\tau\tau}
     &=1+x+y+z+\sum_i\frac{(u_i-1)(v_i-1)(w_i-1)}{D_i}=:T,\\
 8p_0 M_{a\tau}
     &=1+x-\sum_i\frac{(u_i-1)(v_i-1)}{D_i}=:N_a,\\
 8p_0 M_{b\tau}
     &=1+y-\sum_i\frac{(u_i-1)(w_i-1)}{D_i}=:N_b,\\
 4p_0 M_{ab}
     &=1+\sum_i\frac{u_i-1}{D_i}=:S .
 \end{aligned}                                                      \tag{4}
$$
类似地有轮换各核心标签后的式子。外围站间 $M_{ij}=0$，且 $M_{i\tau}=b_i/d_i\ge0$，$M_{ia}=-(\ell_{ia}-b_i)/d_i\le0$。故只须证
$$
                    N_a\ge0,\qquad N_a N_b-TS\ge0                  \tag{5}
$$
及轮换式。前者控制外围与核心，后者控制核心之间。

第一条置 $\rho_i=\sqrt{u_i v_i}$，则 $\prod_i\rho_i=x$。由
$(u_i-1)(v_i-1)\le \rho_i^2-1$ 及 (3)，
$$
       1+x-N_a\le \sum_i\frac{x(\rho_i^2-1)}{x+\rho_i^2}\le x-1.
$$
末步用 $t\mapsto x(e^{2t}-1)/(x+e^{2t})$ 在 $[0,\log x]$ 上的超加性。它在零处为零，导数关于 $\tfrac12\log x$ 对称并向中点上升，故相同长度的增量在贴端点时最小。


## 核心之间的符号

写 $e_i=u_i-1$，$e_I=\prod_{i\in I}e_i$。定义
$$
  a_i=v_i/\sqrt V,\qquad b_i^*=w_i/\sqrt W,\qquad
  z_i=\frac{u_i(v_i/x+w_i/y)}{D_i}\in[0,1).
$$
则有恰好非负的展开
$$
 \begin{aligned}
 \frac{N_aN_b-TS}{z}
   &=\sum_{i<j}e_i e_j
               \frac{(1-a_i a_j)(1-b_i^* b_j^*)}{D_i D_j}\\
   &\quad+\sum_{|I|\ge3} e_I
          \left(1-\sum_{i\in I}z_i+
                      \sum_{\{i,j\}\subset I}z_i z_j\right).       \tag{6}
 \end{aligned}
$$
第二行内和按无序二元子集计。第一行逐项非负，因为 $v_i v_j\le V$、$w_i w_j\le W$。第二行非负可看作取独立成功率 $z_i$ 的 Bernoulli 变量，其成功个数为 $B_I$，括号是 $E[(B_I-1)(B_I-2)]/2$。

下面给出展开的验算。令
$$
  c_i=\frac{v_i/x+w_i/y}{D_i},\qquad
  d_{ij}^*=\frac{(v_i-v_j)(w_i-w_j)}{zD_iD_j}.
$$
用 $xy=zU$，将 (4) 的两项乘积展开得
$$
 \frac{N_aN_b-TS}{z}
       =U-1-\sum_i e_i[1+(U-u_i)c_i]
                    -\sum_{i<j}e_i e_j d_{ij}^*.                 \tag{7}
$$
具体地，单个分母 $D_i$ 上的分子在提出 $-e_i$ 后为
$$
    \frac{v_i w_i+y v_i+x w_i+z}{z}
                  =D_i+(U-u_i)(v_i/x+w_i/y).
$$
含两个不同分母的交叉项正好合成末项，同一分母平方的项抵消。由于
$D_i=1+a_i b_i^*+u_i(a_i+b_i^*)/\sqrt U$，有
$$
 1-z_i-z_j-d_{ij}^*
      =\frac{(1-a_i a_j)(1-b_i^* b_j^*)}{D_i D_j}
                         +(U-u_i u_j)c_i c_j .                    \tag{8}
$$
这一步通分，先消去仅含一个 $u_i$ 或 $u_j$ 的项，再配出 $(a_i+b_i^*)(a_j+b_j^*)$ 即得。最后将 $U=\prod_i(1+e_i)$ 代进 (7)。其中
$$
 \sum_i e_i(U-u_i)c_i=\sum_{|I|\ge2}e_I\sum_{i\in I} z_i .
$$
在二元项上使用 (8)，最后一笔贡献为
$$
 \sum_{i<j}e_i e_j(U-u_i u_j)c_i c_j
                =\sum_{|I|\ge3}e_I\sum_{\{i,j\}\subset I}z_i z_j .
$$
合起来就是 (6)，完成 (5)。逆阵非对角非正已证。最后在原图上改变任一正边，从零增至给定强度，图类保持不变，故由[单边微分不等式 (8)](order-inverse.md#五站也有完整的局部界)得 (1)。

## 可见的严格号

无直接核心边时，(6) 还精确判别某一核心对 $a,b$ 的 $D_{ab}=-(G^{-1})_{ab}$ 是否严格为正。若至少三枚外围站都同时正连 $a,b$，则选取其中三站为 $I$，对应 $e_I>0$，且 $z_i<1$ 使 $P(B_I=0)>0$，所以 $D_{ab}>0$。若只有两枚 $i,j$ 同时正连 $a,b$，那么严格号等价于另有外围站同时正连 $a,c$，并另有外围站同时正连 $b,c$。这里的另有都指在 $i,j$ 之外，因为 (6) 要求 $V>v_i v_j$ 且 $W>w_i w_j$。若不足两枚，$D_{ab}=0$。

这证明了一个有任意多圈的有限图类的删场输入。任意物理图、以及在保持配额时每一条单键的磁压符号，仍没有由本篇推出。
