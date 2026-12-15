# 远端磁荷的熵定标

考虑有限零场铁磁图，或在题定无限格上只向有限多站施场。若读给定站 $z$，写 $q(h)=\langle\sigma_z\rangle_h$，$a_i=G(z,i)$。允许乘任意公共正常数。若读[远端磁荷](../../20261211-tangent-uniqueness/transport/local.md#局部读数中的一个系数) $q(h)=\ell(e^{\sigma\cdot h}/E e^{\sigma\cdot h})$，则 $a_i=1$，该版本保留所引的远端极限输入。两者都有
$$
       q(te_i)=a_i\tanh t,\qquad
       T(h)=-D^2 q(h)\succeq0,\qquad T(h)_{ij}\ge0
                     \quad(h\ge0).
$$
有限站的两种正性分别由[矩阵 GHS](../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性)和普通 GHS。远端版可在给定有限站表上逐项传递，因配分分母为同一个正数，分子是有限图样的固定线性组合。

## 两项都保序的熵分解

写 $\lambda(f)=\sum_i a_i f_i$。对非负表 $f$ 定义
$$
      E_q(f)=\int_0^\infty
                [q(tf)-\lambda(f)\tanh t]\,\frac{dt}{t^2} .
$$
零端差为 $O_f(t^3)$，无穷端有界。若 $a_i=1$ 且 $f$ 为概率，这个定标满足
$$
 \boxed{\quad
   E_q(cf)=c E_q(f)-c\lambda(f)\log c,\qquad
   0\le E_q(f)\le \mathcal H(f):=-\sum_i f_i\log f_i .
 \quad}                                                            \tag{1}
$$
首式对任意 $a_i$、任意非负表、$c>0$ 成立，由共同截断后换元。下界由 $q$ 凹及单点公式，上界由次可加和首式。更一般的上盖为 $-\sum a_i f_i\log f_i$。

对 $a_i=1$ 的平移不变远端版本，$E_q$ 与 $\mathcal H-E_q$ 都是凹函数，故对任意有限平移平均 $g=\mu*f$，
$$
      0\le E_q(g)-E_q(f)\le \mathcal H(g)-\mathcal H(f).               \tag{2}
$$
上盖也不超过平移量的 Shannon 熵。以下给出一份同时证明这两种凹性的概率分解。对一般 $a_i$ 保留相应加权公式。所有微分只在固定正支撑的内部使用。

## 有两个已知边缘的正测度

设 $\lambda(f)>0$。在有序站对与正强度上引入
$$
       d\Pi_f(i,j,t)=\frac{f_i f_j}{\lambda(f)} T(tf)_{ij}\,dt .
$$
这是一份概率，两个站边缘都精确为 $\pi_i=a_i f_i/\lambda(f)$。事实上
$$
     \int_0^\infty\sum_j T(tf)_{ij} f_j dt
            =\partial_i q(0)-\partial_i q(\infty f)=a_i .
$$
末项为零来自 $f_i>0$ 的站在强场极限被钉正，有限站表时还以指数速度衰减。积分后的对称矩阵仍半正定。任意实方向 $v_i=f_i w_i$ 有
$$
 \begin{aligned}
  -D^2 E_q(f)[v,v]
           &=\lambda(f)\,E_{\Pi_f}(w_iw_j)\ge0,\\
  -D^2\left(-\sum a_i f_i\log f_i-E_q(f)\right)[v,v]
           &=\tfrac12\lambda(f)\, E_{\Pi_f}(w_i-w_j)^2\ge0 .       \tag{3}
 \end{aligned}
$$
因此两种凹性都成立。边界用连续性逼近，可由 $0\le q(tf)\le\sum a_i\tanh(tf_i)$、零端一致三阶展开与有界支撑直接得到。特别地，沿线段积分 (3)，得到
$$
    0\le E_q(f)+D E_q(f)[g-f]-E_q(g)\le
                \sum_i g_i\log(g_i/f_i)
$$
于 $a_i=1$、$f,g$ 同一支撑的概率表。

若 $T_f$ 服从 $\Pi_f$ 的强度边缘，生存函数为 $(d/dt)q(tf)/\lambda(f)$。设 $T_*$ 的生存函数为 $\operatorname{sech}^2 t$。分部积分给
$$
          \boxed{\quad E_q(f)/\lambda(f)=
                           E\log T_f-E\log T_* .\quad}             \tag{4}
$$
两条尾积分均绝对可积。故新单位取决于响应下降的位置在对数轴上的平均。$a_i=1$、$\sum f_i=1$ 时，$e^{-E_q(f)}$ 随平移平均非增，且 (2) 逐段精确相加。

## 无量纲的合并读数

设 $q_1=q(tf)$、$q_2=q(tg)$，$q_{12}=q(t(f+g))$。磁荷损失
$$
   D_q(f,g)= E_q(f)+E_q(g)-E_q(f+g)
             =\int_0^\infty(q_1+q_2-q_{12})\,\frac{dt}{t^2}
$$
逐站随任一表非减，这是 GHS 的递减差。对于 $\lambda(f),\lambda(g)>0$ 有
$$
  0\le D_q(f,g)\le (\lambda(f)+\lambda(g))
           \mathcal H_2\!\left(\frac{\lambda(f)}{\lambda(f)+\lambda(g)}\right)
     \le(\lambda(f)+\lambda(g))\log2,                              \tag{5}
$$
其中 $\mathcal H_2(x)=-x\log x-(1-x)\log(1-x)$。上下盖分别来自次可加、对两个单位质量表用凹性再用 (1)。$D_q(f,f)=2\lambda(f)\log2$。故可以将 (5) 最右项直接用两次同窗测量的平均取得，既不需要测一阶导数也不需要公共参考窗。

取 $a_i=1$ 的平移不变版本。若 $p$ 为概率表，$g=\tau_x p$，
$$
       E_q\big((p+g)/2\big)-E_q(p)=\log2-\tfrac12 D_q(p,g).         \tag{6}
$$
将离散立方按三个轴各分二半，或用八份一起平均，就把跨一倍半径的熵增精确分成各次合并的损失。式 (2)、(5) 给每步的范围，还没有给不同尺度上的损失相同。

## 只用一张窗和它的一个平移

取 $f\in C_c^\infty(\mathbb R^3)_+\setminus\{0\}$，令 $p_R$ 在格上正比于 $f(i/R)$，总质量一。取 $p_R^d$ 为它沿第一轴平移 $\lfloor Rd\rfloor$ 格的副本。远站仍取 $y_R=\lfloor R^2\rfloor e_1$，令 $q_R(h)=\langle\sigma_{y_R}\rangle_h$。设 $\mathcal D\subset (0,\infty)$ 为任一预先固定的无界集合，允许任意稀疏，例如 $2^{2^n}$。在[单站稿](remote.md)所列前提下，再用[两团合并 (2)](../../20261211-tangent-uniqueness/defect/merge.md)的三次主项与相对余量，则
$$
 \boxed{\quad
  \mathrm C \quad\Longleftrightarrow\quad
    \text{对每个 } f,\ d\in\mathcal D,\qquad
    \frac{2D_{q_R}(p_R,p_R^d)}
         {D_{q_R}(p_R,p_R)+D_{q_R}(p_R^d,p_R^d)}
      \text{ 在实 }R\to\infty\text{ 时收敛}.
 \quad}                                                            \tag{7}
$$
读数在 $[0,1]$。即使只要求对每个 $f$ 的所有充分大 $d\in\mathcal D$ 成立也够，起点可因窗而异。

沿 $X_R=u_R M_R\Rightarrow X$ 的列，令 $p=f/\int f$，则 (7) 的比值趋于
$$
                 D_X(p,\tau_{d e_1}p)/(2\log2)
$$
其中 $D_X$ 用 $q(h)=L_X(h)$。事实上在 (5) 先换元 $s=u_R t$，再同除 $G(0,y_R)$。固定 $t$ 用[单站稿 (3)](remote.md)及同一远端逼近对平移取整的连续性。无穷端用该式的常数上盖。零端需消去线性项。若 $U$ 是按 $u_R$ 放大的其中一窗或和窗，$m_z(t)=\langle\sigma_z\rangle_{tU}$，则
$$
      t\,m_z'(0)e^{-t^2 E U^2/2}\le m_z(t)\le t\,m_z'(0).
$$
第一步用分子磁矩非负及 Wick 分母上盖，第二步用 GHS，故差的组合按相同单位至多 $C_{f,d} t^3$。单窗导数的归一极限为一，来自固定紧支与远端比较。因此可以传递积分。

假如所有 (7) 的读数都收敛，则两枚切线 $X,Y$ 对每个 $p$ 及所有充分大允许间距有相同的 $D$。令 $K_X(d)$ 为第一轴上相距 $d$ 的二点核，$q_{X,p}$ 如[单站稿](remote.md)。两团三次合并公式与 (3) 的支配给
$$
     D_X(p,\tau_{d e_1}p)=
       2K_X(d)\left(\int_0^\infty q_{X,p}(t)^3\,\frac{dt}{t^2}\right)
                                  (1+O_p(d^{-\eta})).              \tag{8}
$$
在这里分别先取固定 $d$ 的格极限，再令 $d$ 增大。相对误差对剂量一致，且两个副本有相同磁荷。以任意固定另一概率窗的同间距损失相除，消去 $K_X(d)$，沿允许间距取极限。得所有窗三次积分的同一比例，非单位质量的窗用强度换元。由[单站稿 (5)–(7)](remote.md)的极化与 Mellin 反演，$X,Y$ 只差正常数，证毕。

## 取回单位

采用实际原格无穷远端 $q=\ell$ 版本时，同样传递给
$$
        E_q(p_R)-\log u_R\longrightarrow
        \int_0^\infty [L_X(tp)-\tanh t]\,\frac{dt}{t^2}.            \tag{9}
$$
换元后额外的 $\tanh t-u_R^{-1}\tanh(u_Rt)$ 的积分恰是 $\log u_R$。所以 $e^{-E_q(p_R)}$ 是原始磁化量纲的单位。C 成立时它给出非零全极限，附加纯幂条件正是 $E_q(p_R)-\Delta\log R$ 有有限极限。对概率窗，(6) 还说明，只要所有窗之间的 $E_q$ 差有极限，也已经得到 C，因为使用格平移及其平均时共同的加法常数消去。取整造成的窗误差可由 (9) 的同一支配及标准化窗的光滑收敛处理。
