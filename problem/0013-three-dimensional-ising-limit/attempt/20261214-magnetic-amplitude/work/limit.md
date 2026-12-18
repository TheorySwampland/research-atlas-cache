# 任意边际重数下均有扩充振幅极限

在[有限阶归约](jet.md)的候选输入下，再明确使用 [07 三球面恒等式 (2)][ward]、[有限阶共轭 (3)–(4)][chart]和[固定精度的非振荡](precision.md)，其中最后一项基于 [Ding 预印本][D]。本页主结论无需使用慢轨道的有理指数定理。

**结论。** 对三维临界原格和任意非负非零 Schwartz 探针 $p$，有
$$
               \boxed{\displaystyle\lim_{R\to\infty}
                 R^\Delta\|M_R(p)\|_2\ \in[0,\infty].}              \tag{1}
$$
这里右端是扩充非负轴，包含 $+\infty$。**没有排除零或正无穷。** 对不同探针，三种情形一致，正有限时相差固定端相应二次范数的比。对 $\dim E$ 无额外假设。因而以下条件等价。

* 所有正实格距有纯幂归一化，单位固定为 $R^\Delta$，所得极限非退化。
* 某个实数 $\gamma$、某一枚正探针和某一条无穷列上，$R^\gamma\|M_R(p)\|_2$ 同时有正常下界和有限上界。
* 存在一个纯幂单位及一条格距趋零的列，沿此列磁场弱收敛到非零律。
* 对原格轴向二点 $G(R)=E\sigma_0\sigma_{\lfloor R\rfloor e_1}$，存在 $R_i\to\infty$ 使 $G(R_i^2)/G(R_i)^2$ 有严格正的下界和有限上界。

最后一项采用[原格磁点恢复][point]。也可换成一份固定分离非负双窗协方差而免掉点恢复。后文证明这一项时特别处理任意稀疏列的间隙。若只需 $R_i=2^{2^i}$，用[平方半径 (2)](square.md)即可。模型上上述任一正有限条件仍待证明。

## 将形式度量变成对称矩阵

[三球面恒等式 (2)][ward]比通常所引的形式梯度结论还多一条结构。令 $W_c$ 为该稿的常源球面对数配分，$\mathcal G$ 为一次球谐上的二阶变分，$\beta$ 为源流速度。写
$$
        H=3W_c/\pi^4,\qquad G=4\mathcal G/\pi^4 .
$$
则 $G$ 对称，$G(0)=I$，并且
$$
       \nabla H-\tfrac13 D\beta^\top\nabla H=G\beta .
$$
由 $\beta=O(|g|^2)$，$\nabla H$ 从二次开始。在常源坐标 $g$ 中有
$$
 \boxed{\displaystyle
       \nabla\!\left(H-\tfrac13 DH[\beta]\right)
                       =\left(G-\tfrac13 D^2H\right)\beta.}         \tag{2}
$$
这是乘积求导，$D\beta^\top\nabla H$ 被精确消去。右侧矩阵对称，常数项为恒等。因而每个预先指定的有限阶 $N$ 上都能用**真正的实解析黎曼梯度场**代表源速度至该阶。取左侧括号的 $N+1$ 阶截断 $\mathcal H_N$，右侧矩阵的 $N$ 阶截断 $g_N$，在小邻域上后者仍正定。$g_N^{-1}\nabla\mathcal H_N$ 与 $\beta$ 的 $N$ 阶系数相同。只需先在上游多做两阶，无须无穷级数收敛。

## 原格一步的高精度插值

沿用[有限阶归约 (4)–(10)](jet.md)的 $q_j,x_j,f,\theta$。只看非指数支，令 $r_j=|x_j|$，$w_j=|f(x_j)|$，$s=\theta/(1-\theta)$。则
$$
   \begin{gathered}
       r_j>0,\qquad r_j=O(j^{-1/(s-1)}),\qquad w_j\gtrsim r_j^s,\\
       x_{j+1}-x_j=f(x_j)+o(w_j),\qquad r_{j+1}/r_j\to1 .          \tag{3}
   \end{gathered}
$$
确实 $\theta=1/2$ 时只有指数支。否则由该稿 (5)–(6)，$r_j\le C e_j^{1-\theta}\le C v_j^{1/s}$，又由 (8)，$v_j\le C(w_j+\lambda^j)$。该稿末段使指数项比 $r_j$ 的每个固定幂小。即得速度下盖，其余由该稿 (7)、(10) 和 $w_j=O(r_j^2)$。

取任意大 $N$。由[平面稿 (2)](plane.md)的任意维中心图构造，存在唯一的中心迭代 $N$ 阶多项式 $F_N$ 使实际轨道在图上至该阶满足
$$
                    x_{j+1}=F_N(x_j)+O_N(r_j^{N+1}).              \tag{4}
$$
这里的唯一指形式中心图在坐标 $x=\Pi q$ 下的系数唯一。该稿用 $r_j\sim b j^{-\kappa}$ 的地方只需 (3)，因为相邻比趋一给 $r_i/r_j\le C_\epsilon e^{\epsilon|i-j|}$，可吸收几何卷积。

由[有限阶共轭 (3)–(4)][chart]，取源坐标到中心投影的 $N$ 阶多项式 $\varphi$，有 $D\varphi(0)=I$。共轭稿的参数图用 $\varphi^{-1}$ 重参数化就是上述形式中心图，因每阶补空间系数只须反演 $DT(0)|_V-I$。因此 $F_N$ 是以下实解析向量场的时间一映射至 $N$ 阶，
$$
                X=\varphi_*\left(\tau\, g_N^{-1}
                                   \nabla\mathcal H_N\right),
                            \qquad \tau=\log B .
$$
$X$ 是解析度量下的负梯度，势为 $-\tau\mathcal H_N\circ\varphi^{-1}$，度量用 $\varphi^{-1}$ 回拉。记其真流为 $\Phi$。令 $\chi$ 为在零附近等零、一附近等一的光滑截断。对 $0\le t\le1$ 取
$$
 y(j+t)=(1-\chi(t))\Phi_t(x_j)+\chi(t)\Phi_{t-1}(x_{j+1}).
$$
各段在整数端相合成光滑曲线。由 (4)，两份流的差连同一次导数均为 $O_N(r_j^{N+1})$。$X=O(|x|^2)$，$DX=O(|x|)$，所以 $\Phi_1(x_j)-x_j=X(x_j)+O(r_j|X(x_j)|)$。若 $N+1>s$，由 (3) 即得
$$
     |y|\sim r_j,\qquad |\dot y|\sim w_j,\qquad
                  |\dot y-X(y)|=O_N(r_j^{N+1}).                  \tag{5}
$$
各式在整段一致。故任给精度 $M\ge1$，先取 $N+1>M+s$，就可使用[固定精度过线结论 (1)–(2)](precision.md)。这样对每个原点附近可定义的开集 $O$ 都有
$$
 \boxed{\displaystyle
   \limsup_j r_j^{-M}\operatorname{dist}(x_j,O^c)>0
                       \ \Longrightarrow\ x_j\in O\ \text{最终成立}.} \tag{6}
$$
(6) 的论断只涉及原来的 $x_j$，不同精度可用不同插值。


## 取一次差后仍能判号

对任意固定实多项式 $P$，$P(0)=0$，写 $p_j=P(x_j)$。由 (6) 应用到两个严格符号开集，或者 $p_j$ 最终严格定号，或者对每个 $M$ 都有 $p_j=o(r_j^M)$。第二种情形绝对可和。第一种情形的和有扩充实极限。因此[有限阶归约 (2)](jet.md)给 $\log A_{R_n}$ 扩充实极限，由紧倍率一致性得 (1)。

再设 $\sum_j |p_j|=\infty$。允许整体换号，令 $p_j>0$ 最终成立。取 $N,M$ 足够大使 $N+1>M$ 及 $\sum j r_j^M<\infty$。由 (4)，
$$
                    p_{j+1}-p_j=(P\circ F_N-P)(x_j)
                                            +O_N(r_j^{N+1}).
$$
右端的多项式由 (6) 最终同号或为 $o(r_j^M)$。若最终非负或为该小量，就有 $p_j\le C\sum_{i\ge j}r_i^M$，与不可和矛盾。故它最终严格为负。令
$$
      h_i=(P-P\circ F_N)(x_i)>0,\qquad
                    m_j=\sum_{i\ge j}h_i .
$$
$h_i$ 之和有限，因左端一步差可望远镜，误差绝对可和。$m_j$ 正、递减趋零，且 $\sum |p_j-m_j|<\infty$。特别 $\sum i h_i=\infty$。此处不要求真实的一步差在无限精度下处处同号。

对磁增益的多项式取回原符号，记 $\sigma=\pm1$。用[有限阶归约 (2)](jet.md)并吸收绝对可和余项，得到下面的加强。若没有纯幂，则存在 $m_j\downarrow0$ 正而不可和，使
$$
                   \log A_{R_n}=c+\sigma\sum_{j<n}m_j+o(1).
                                                                        \tag{7}
$$
初段可补成递减且非负。故振幅对数在对数半径上趋向一条凹函数或一条凸函数，误差趋零。若有纯幂，原多项式序列绝对可和。由[平面稿末节 (6)](plane.md)的余项控制，纯幂等价于对一份参考双窗协方差 $D$ 有
$$
        \sum_j\left|\log\frac{D(R_{j+1})}{D(R_j)}+
                                      2\Delta\log B\right|<\infty       \tag{8}
$$
对任意边际重数均成立。式 (8) 另用该稿的分离磁矩与磁腿输入。

## 任意一列的平方半径

由固定端的窗矩及[原格磁点恢复][point]，
$\log G(R)=-2\Delta\log R+2\log A_R+c'+o(1)$。若振幅没有正有限极限，取 $n$ 使 $R_n\le R<R_{n+1}$，则 $R^2$ 所在档号为 $2n+O(1)$。有限项位移对 (7) 的和仅改动 $o(1)$。对 $M_n=\sum_{j=0}^{n-1}m_j$，
$$
       2M_n-M_{2n}
        =\sum_{j=0}^{n-1}(m_j-m_{n+j})
                  \ \ge\ \sum_{i=0}^{n-1}(i+1)(m_i-m_{i+1})
                  \ \longrightarrow\ +\infty .
$$
故在 $[0,\infty]$ 上有三种互斥情形
$$
 \boxed{
 \begin{array}{c|ccc}
 \lim R^\Delta Z_R &0&A\in(0,\infty)&+\infty\\ \hline
 \lim G(R^2)/G(R)^2 &+\infty&(e^{c'}A^2)^{-1}&0 .
 \end{array}}                                                        \tag{9}
$$
这里 $c'$ 依参考探针而变，$e^{c'}A^2$ 在中支等于轴向二点的纯幂系数。对任意固定 $\lambda>1$，把 $G(R^2)/G(R)^2$ 换成 $G(R^\lambda)/G(R)^\lambda$，同样成立，中支变为 $(e^{c'}A^2)^{1-\lambda}$。用分段线性延拓的 $M$，有 $\lambda M_n-M_{\lambda n}\ge(\lambda-1)(M_n-nm_n)$。

由 (1) 与标准差的正则变化，若 $R_i^\gamma Z_{R_i}$ 沿任一列保留正有限双侧界，必有 $\gamma=\Delta$，又 (1) 排除其余两端，只余纯幂。某纯幂单位有一个非零弱极限时，可由 Ising I 换单位，或由磁场紧性与各探针的四阶矩界得到同样的双侧界。反向由[有限阶归约 (1)](jet.md)的全场说明。与 (9) 合并即得四个等价条件。

[ward]: ../../20261211-ising-c4-07-radial-comparison/sphere/ward.md
[chart]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[point]: ../../20261212-ising-trace-ward/pin.md
[D]: https://arxiv.org/abs/2612.21513v1
