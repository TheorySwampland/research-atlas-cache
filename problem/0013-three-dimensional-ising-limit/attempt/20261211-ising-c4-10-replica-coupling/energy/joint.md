# 磁信号、普通梯度与标记梯度可以分别指定

**前提。** 沿用[磁荷速度](charge.md)、[跨尺度二次界](average.md)和[标记逐轮替换](iterate.md)的全部候选输入。取高斯窗 $f$ 方差一的一枚实际切线，独立两份 $X,Y$，$S=(X+Y)/\sqrt2$，$D=(X-Y)/\sqrt2$，标记 $\nu_f$ 和伸缩速度 $\mathcal B_f$ 按[伸缩稿](../variation/dilation.md)。用两个梯度范数的和
$$
        \|A\|_*^2 = E\int |A(z,D)|^2\,dz+\nu_f(|A|^2).
$$
以下给出同时适用两种范数的结论。特别地，若某一枚切线没有尺度律，则对每个固定 $k\ge1$，存在一列实际切线 $X_N$ 和相应的差场多项式 $G_N$ 满足
$$
 \boxed{\quad
  \|G_N\|_2\le C_k\,2^{-\xi N},\qquad
  \|\nabla G_N\|_*\le C_k N^{-k/2},\qquad
  |\mathcal B_f^{X_N}(G_N)|\ge c_k>0 .
 \quad}                                                            \tag{1}
$$
此时 $G_N$ 的值本身也趋于零，次数与支撑对固定 $k$ 有界，最细宽度至少 $2^{-C_k N}$。允许 $X_N$ 变化是为了将任一指定切线放到宽度 $2^{-N}$ 处。若只要求梯度趋零，$X_N$ 可直接取同一枚无尺度律切线。

## 局部读数的四个系数

取非负偶紧支光滑概率窗 $\rho$，支在单位球。记
$$
 A_h=\|X(\rho_{h,0})\|_2,\qquad Z^{(h)}=X(h\cdot)/A_h .
$$
在本节暂取一枚 $\rho$ 方差一的切线 $Z$，用 $Z'$ 表独立副本，$D_0=(Z-Z')/\sqrt2$，$S_0=(Z+Z')/\sqrt2$。记 $\ell_1(H)=\mathcal L_Z(E[H\mid Z])$。局部读数取
$$
                \psi(D_0)=\sum_i \phi_i(D_0(w_i)),
$$
其中 $w_i$ 为实光滑紧支窗，$\phi_i$ 为实奇多项式。定义
$$
 \begin{aligned}
 c_Z(\psi)&=\sqrt2\,\ell_1(\psi(D_0)),\\
 d_Z(\psi)&=\sqrt2\,\ell_1\left(\sum_i S_0(w_i)\phi_i'(D_0(w_i))\right),\\
 u_Z(\psi)&=\sum_i E[\phi_i'(D_0(w_i))] I(w_i),\qquad I(w)=\int w .
 \end{aligned}                                                      \tag{2}
$$
$c$ 是读数对差场的磁系数，$d$ 是其梯度在标记内积下的弱系数，$u$ 为普通均值。再对局部切线用 $\rho$ 规范作相反伸缩，$Z_t=Z(e^t\cdot)/\|Z(e^t\cdot)(\rho)\|_2$，另一份用 $Z'_{-t}$。记
$$
 e_Z(\psi)=\left.\frac d{dt}\right|_0 \sqrt2\,
     \mathcal L_{Z_t}\left(E_{Z'_{-t}}\psi((Z_t-Z'_{-t})/\sqrt2)\right).
$$
这里 $\mathcal L_{Z_t}$ 的单位随场变化。按形式系数用 $\psi(D_0)=\sinh(\sqrt2 D_0(w))$，直接有
$$
 \boxed{\quad
     (c_Z,d_Z,u_Z,e_Z)(\psi)
     =\sqrt2\,e^{2P(w)}
          \big(L(w),\,DL(w)[w],\,I(w),\,\dot L(w)\big).
 \quad}                                                            \tag{3}
$$
$P,L,\dot L$ 的记号见[磁荷速度](charge.md)，该稿证明在 $\rho$ 规范下逐字成立，末步改用 $\rho$ 检验方差。为核对 (3)，展开正负指数并用翻号。$d_Z$ 中的 $\sqrt2 S_0(w)$ 等于 $Z(w)+Z'(w)$，两项分别给出远端分子的导数和分母的负对数导数。$e_Z$ 的两层配分乘积 $e^{P_t(w)+P_{-t}(w)}$ 在零的导数消失。若在相反伸缩外还乘上相反振幅 $e^{\lambda t},e^{-\lambda t}$，新的 $e_Z$ 为
$$
                             e_Z+\lambda(d_Z-c_Z),                 \tag{4}
$$
可由 $L_{aZ}(w)=a^{-1}L_Z(aw)$ 求导核对。

由[磁荷速度 (1)–(5)](charge.md)，对每枚 $Z$ 可以用这类奇多项式任意指定 $c,d,u$。若该 $Z$ 没有尺度律，第四个数也可以同时任意指定。这里不需要用整个指数作局部替换。从 $w$ 换成 $tw$ 后按 $t$ 的奇次系数取有限个即可。对前三个数的指定，在全部 $\rho$ 规范切线的紧集上，可从一张固定有限表中取有限线性组合，系数由所指定三元组的范数乘统一常数上盖。确实每枚切线有某个三阶小行列式不为零，矩和远端磁荷在切线上连续，故用有限覆盖。任一选定表的 $e_Z$ 也一致有界，由远端泛函的一阶界、$T_t$ 的窗导数和同尺度比较即得。

## 从局部公式传到固定宏观窗

对宽度 $h$，在 (2) 中用 $Z=Z^{(h)}$，省略下标。定义
$$
 \begin{aligned}
 V_h^\psi(g)&= A_h\int g(y)\sum_i
           \phi_i\big(D(w_{i,h,y})/A_h\big)\,dy,\\
 J_h^\psi(z)&=\int\sum_i w_{i,h,y}(z)
              \phi_i'\big(D(w_{i,h,y})/A_h\big)\,dy,
 \qquad w_{i,h,y}(x)=h^{-3}w_i((x-y)/h).
 \end{aligned}
$$
取任意固定有限表及有界系数，所有局部窗在某个固定球内。$E J_h^\psi(z)=u$。取固定宏观窗 $g$ 与差场柱多项式 $H$，则对某个 $\eta,\epsilon>0$，
$$
 \begin{aligned}
 \|V_h^\psi(g)-cD(g)\|_{2+\epsilon}&=O(h^\eta),\\
 \|H(\nabla V_h^\psi(g)-gJ_h^\psi)\|_*&=O(h),\\
 \nu_f(gH J_h^\psi)&=d\,\nu_f(gH)+O(h^\eta),\\
 \mathcal B_f(V_h^\psi(g)H)
        &=c\,\mathcal B_f(D(g)H)
               +[e+\lambda_h(d-c)]\nu_f(gH)+O(h^\eta),
 \end{aligned}                                                      \tag{5}
$$
其中
$$
          \lambda_h=\partial_{\log h}\log A_h-N'(0),
             \qquad N(t)=\|X(e^t\cdot)(f)\|_2 .
$$
常数可取 $C\|g\|_{C^m}[H]_m$，$m$ 为充分大的固定整数，表示大小如[逐轮替换](iterate.md)。$\lambda_h$ 一致有界。

逐项说明。局部奇读数标准差至多 $C A_h$，减去两层的磁首项后用[相对平滑 (3)](../../20261211-tangent-uniqueness/transport/tree.md)，再与粗上盖 $C_p A_h$ 插值得第一式。第二式把 $g(y)$ 换为 $g(z)$，支撑内误差 $O(h)$。普通项用 Wick，标记项在展开后有一枚 $S$ 与偶数个微观磁窗，至少一枚配到宏观窗，余下由相应的 $A_h$ 分母支付，如[标记稿 (5)](../variation/mark.md)。第三式把位置窗移入 $S$，剩下的局部奇读数正是 (2) 中定义 $d$ 的那一项乘 $A_h$，再作相对平滑。

末式中相反伸缩后的两层在宽度 $h$ 各有局部单位比 $A_{he^{\pm t}}/(A_h N(\pm t))$，其对数导数分别为 $\pm\lambda_h$，归一切线则恰为 $Z^{(h)}$ 的相反伸缩。远端系数按新场单位读取，故 (4) 给出 $e+\lambda_h(d-c)$。两层换位并翻号使宏观主项的形式为
$$
       \frac{c(t) U_t(g)-c(-t) W_{-t}(g)}{\sqrt2},
             \qquad c(0)=c,\qquad c'(0)=e+\lambda_h(d-c)
$$
用的是[伸缩稿](../variation/dilation.md)的 $U_t,W_{-t}$。与 $S_t(f) H(D_t)$ 相乘再求导即得末式的两个首项。误差按该稿 (5) 的方法求导。本处虽可有多于三枚微观窗，全部在同一个中心且已用 $A_h$ 归一，故固定阶导数的粗上盖仍为 $C_m h^{-b}$，$b<3/4$。每层单独平移其微观中心到零，再对宽度作对数微分，固定系数及支撑上的所有上盖一致。差分插值得正幂。

## 同时压低两种梯度的每一轮

在每个宽度 $h$ 按前两节选择
$$
                         c=1,\qquad d=u=0 .                       \tag{6}
$$
简记 $J_h=J_h^\psi$，并在[逐槽替换 (5)](average.md)的定义中改用 $L_h(g)=V_h^\psi(g)-D(g)$。所得 $P_hG,\overline P_{j,N}G$ 有
$$
 \begin{aligned}
 \|\nabla\overline P_{j,N}G\|_*
       &\le C N^{-1/2}\|\nabla G\|_*+ C\,2^{-\eta j}[G]_m,\\
 \|\overline P_{j,N}G-G\|_2
       &\le C\,2^{-\eta j}[G]_m,\\
 \mathcal B_f(\overline P_{j,N}G)
       &=\mathcal B_f(G)+\Gamma_{j,N}\nu_f(\nabla G)
                                        +O(2^{-\eta j}[G]_m),
                       \qquad |\Gamma_{j,N}|\le C .
 \end{aligned}                                                     \tag{7}
$$
最后一式的 $\Gamma_{j,N}$ 为各 $e-\lambda_h$ 的平均。由 (5) 及乘积求导，除首式外均已得到，且 $\nabla P_hG$ 在两种范数下等于 $J_h\nabla G$ 加 $O(h^\eta[G]_m)$。说明剩下的细尺度乘积估计。

* **普通平均。** 取 $p\le q$，各 $J_p,J_q$ 的固定位置 $L^l$ 范数对任一固定有限 $l$ 一致有界，且均值为零。把 $J_q(z)$ 的每一场窗在 $z$ 的 $\sqrt{pq}$ 邻域截掉，过渡至二倍半径，在任一固定 $L^l$ 中代价至多 $C_l(p/q)^{(3-b)/2}$。这是因为宽 $q$ 的窗在小球内至多 $C q^{-3}$，该球的磁单位相对 $A_q$ 至多 $C(q/\sqrt{pq})^b$，用乘积差和 Wick 即可。剩下项与 $J_p(z)$ 按[相对混合](../../20261211-tangent-uniqueness/higher/signed.md)分离，给 $|E[J_p(z)J_q(z)]|\le C(p/q)^\delta$。$p,q$ 可比时直接用二次界。再按[无标记替换 (6)](compare.md)的半径 $\sqrt q$ 截断处理宏观因子，给
  $$
         E[|\nabla_z G|^2J_p(z)J_q(z)]
          =E|\nabla_z G|^2\,E[J_p(z)J_q(z)]+O([G]_1^2 q^\eta).
  $$
* **标记平均。** [跨尺度二次界 (1)](average.md)与[标记逐轮替换 (2)](iterate.md)对这里的 $J_p,J_q$ 仍成立，因 $d=0$。核对一般次数时，位置移动的 Wick 配对有 $p$ 组奇数枚和 $q$ 组偶数枚微观窗。若奇数组有一枚配到外面，余下成本按各自的 $A_p,A_q$ 支付。若该组都配在局部，则必有一条 $p,q$ 交叉边，费用至多 $C A_q^2$，且 $q$ 组至少一枚配到外面，故同样只付 $p$ 组枚数减一的 $A_p$ 和 $q$ 组全部枚数的 $A_q$。每组有号窗及其导数均用固定非负包络。移动后细组的局部奇读数正是 (2) 的 $d$ 项，二范数 $O(A_p)$，远端系数为零。对它在宽 $q$ 上的平滑用[跨尺度二次界 (2)–(4)](average.md)，其中粗组 $D_q^2/V_q$ 换成任一标准化偶次多项式，仍有全部固定矩上盖。最后在 $p\ge q^{1+\tau}$ 时，两组合成的局部奇读数二范数至多 $C A_p$，其余完全按[标记逐轮替换 (2)](iterate.md)处理。在 $p<q^{1+\tau}$ 时，上述跨尺度幂界本身已给 $q$ 的正幂。故有 $|a_{p,q}|\le C(p/q)^\delta$ 和
  $$
     \nu_f(|\nabla G|^2J_pJ_q)
             =a_{p,q}\nu_f(|\nabla G|^2)+O([G]_1^2 q^\eta).
  $$

两种平均依次在 $p,q$ 的二幂层上求和、除以 $N^2$、取平方根即给 (7) 首式。每轮次数至多增加固定表中最高次数减一，表示大小的增长上盖为 $C 2^{C_0(j+N)}$，用每个微观窗的 $C^m$ 界 $C h^{-3-m}$ 即得。

## 保留速度并使值和梯度一同消失

若只需在一枚无尺度律切线上使两种梯度都消失，而保留非零速度，可直接从[一次替换 (8)](average.md)的 $G$ 出发，按[逐轮替换末节](iterate.md)在 (7) 中选组。第一轮速度修正为零，以后各轮均为 $O(N^{-1/2})$，得到 $|\mathcal B_f(\overline G_N)|\ge c$ 和 $\|\nabla\overline G_N\|_*\le C_k N^{-k/2}$。

再证明 (1)。将所给的无尺度律切线用 $\rho$ 定为方差一，记为 $Z$。取
$$
         h=2^{-N},\qquad
         X_N(x)=Z(x/h)/\|Z(\cdot/h)(f)\|_2 .
$$
这是实际高斯窗方差一切线，且宽度 $h$ 下的 $\rho$ 规范切线恰为 $Z$。用 (3) 及[磁荷速度](charge.md)选一枚固定局部 $\psi$ 满足
$$
                   c=d=u=0,\qquad e=1\qquad\text{于 }Z.
$$
固定一枚非负非零光滑紧支 $g$，置 $Q_N=V_h^\psi(g)$。由 (5)、方差规范、固定域二点比较和 Wick，
$$
 \begin{aligned}
  \|Q_N\|_2+|\nu_f(\nabla Q_N)|&\le C 2^{-\eta N},\\
  \|\nabla Q_N\|_*&\le C,\qquad [Q_N]_m\le C2^{C_1 N},\\
  \mathcal B_f^{X_N}(Q_N)&=\nu_f(g)+O(2^{-\eta N})\ge c_0>0
 \end{aligned}
$$
对充分大的 $N$ 成立。所有宏观常数对 $X_N$ 一致。以 $Q_N$ 起步做 $k$ 轮 (7)，选第 $i$ 轮的 $j=M_i N$，依次令
$$
        \eta M_i\ge 1+C_1+C_0\sum_{l<i}(M_l+1),\qquad M_i>M_{i-1}+1
$$
其中 $M_0=1$。于是每轮表示误差至多 $C_k2^{-N}$。第一轮速度修正为 $O(2^{-\eta N})$，其余由标记 Cauchy 至多 $C_k N^{-1/2}$。由 (7) 归纳即得 (1)。所有连续位置积分可在固定 $N,k$ 后按所用量同时作有限 Riemann 逼近。

若存在固定的无尺度律切线在向小尺度重标时有一枚无尺度律聚点，可把 $X_N$ 固定为该原切线，先沿达到这一聚点的宽度 $h\downarrow0$ 取 $N=\lfloor|\log_2 h|\rfloor$，只需在 $h$ 邻近的局部切线上连续解出四个系数。一般情形尚未排除 (1)，且单切线的尺度律本身还不能完成 C。
