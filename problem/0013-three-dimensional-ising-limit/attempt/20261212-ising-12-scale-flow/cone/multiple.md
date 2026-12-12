# 邻近光方向的 Hardy 公共倍数强收敛

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线，使用增广网。采用[邻向指数图 (1)–(5)](rotation.md)、[嵌套条带 (1)–(5)](../strip.md)、06 [盘外交 (1)](../../20261211-c4-06-exterior-response/disk/intersection.md)、[Hardy 交 (1)–(6)](../../20261211-c4-06-exterior-response/disk/hardy.md) 与 [复旋转 (1)](../../20261211-c4-06-exterior-response/disk/rotation.md) 的候选前提。与 06 同时想到以不同方向处理条带两端。下文可直接用 06 的近向估计，末节另给只需较窄复域的独立证法。全页只在一枚切线内取方向极限。

## 结论

取 $-\pi<\Im z<0$ 上的向量 Hardy 空间 $\mathscr H$，用两边的二次范数平方和。写 $w=e^{-z}$，则 $\Im w>0$。所有 Hardy 范数仍在原条带取。设正光方向 $n_{1,R},n_{2,R}\to n$，正数 $d_{1,R},d_{2,R}\to d>0$，$Q_{j,R}=Q_{n_{j,R}}$，$Q=Q_n$。定义

$$
 \begin{aligned}
     \Theta_{1,R}(z)&=e^{i d_{1,R} w Q_{1,R}},&
     \Theta_{2,R}(z)&=e^{-i d_{2,R} Q_{2,R}/w},\\
     \mathscr S_R&=\Theta_{1,R}\mathscr H\cap\Theta_{2,R}\mathscr H,&
     \Theta(z)&=e^{i d(w-1/w)Q}.
 \end{aligned}
$$

对闭子空间 $\mathscr S$ 写 $P(\mathscr S)$ 为正交投影。则

$$
     \boxed{\quad
           P(\mathscr S_R)\ \longrightarrow\
                           P(\Theta\mathscr H)
                                  \quad\text{强收敛}.
           \quad}                                                   \tag{1}
$$

在两乘子各自右边乘常值酉不改变其值域，故 $w,-1/w$ 与 06 稿的 $w-1,1-1/w$ 相容。特殊取法为[主稿的横向推进](../strip.md#共向极限)，$d_{j,R}=\cosh(\log R)/(2R)\to1/4$。对外正则盘令 $U_R$ 为该稿条带乘子，按 06 的评价核公式得到

$$
    \boxed{\quad
       U_R(-i\pi/2)U_R(-i\pi/2)^*
                        \longrightarrow e^{-Q}
                                    \quad\text{强收敛}.
         \quad}                                                     \tag{2}
$$

确实 (1) 作用于一枚中点评价核后再作中点评价，除以标量评价核在中点的值即可。此处 $w=i$，$\Theta(-i\pi/2)=e^{-2dQ}$。式 (2) 没有自动给出无界逆的二次型收敛。

## 弱极限方向

各乘子是有界解析收缩，实边酉。其乘法及伴随均强收敛到同向的乘法及伴随，分别用实边支配收敛及评价核稠密，见 06 Hardy 稿末节。故任意有界 $f_R\in\mathscr S_R$ 的任一弱极限落在两个单独极限像的交中。此交恰是 $\Theta\mathscr H$。一个包含直接将同一个 $Q$ 的两份指数相乘。反向取
$f=e^{idwQ}f_1=e^{-idQ/w}f_2$，用 $E_j=\mathbf1_{[0,j]}(Q)$ 定义
$g_j=e^{-id(w-1/w)Q}E_j f$。在 $|w|\ge1$ 用 $g_j=e^{idQ/w}E_j f_1$，在 $|w|\le1$ 用 $g_j=e^{-idwQ}E_j f_2$，两份额外因子在所用半带均有上盖 $e^{dj}$。所以 $g_j\in\mathscr H$，边上等距，$\Theta g_j=E_j f$。像闭给出反向包含。

## 复方向曲线

取 $n$ 为基准。在 $SL_2(\mathbb R)$ 的实双覆盖用
$$
       L=\operatorname{diag}(1/2,-1/2),\quad
       a_T=\exp((\log T)L),\qquad
       R_\theta=\begin{pmatrix}
         \cos(\theta/2)&-\sin(\theta/2)\\
         \sin(\theta/2)&\cos(\theta/2)
       \end{pmatrix}.
$$

作用在 $\left(\begin{smallmatrix}v&y\\y&u\end{smallmatrix}\right)$ 上为 $X\mapsto gXg^t$，所以 $U(a_T)=e^{i\log T B}$，$B=B_n$，$U(R_\theta)QU(R_\theta)^*=Q_{R_\theta n}$。只在实群使用 $U$ 的酉表示。

令 $A$ 属于有限个紧含 $C_{n,d}$ 的小菱形生成的代数，$x=A\Omega$，$M=\max(\|A\Omega\|,\|A^*\Omega\|)$。由[邻向指数图 (3)](rotation.md#复推进的一小片)，在 $p=g\exp(itL)h^{-1}$，$0<t<\pi$，$g,h$ 实、$h$ 充分近单位时，定义全纯向量
$$
     \mathcal F(p)=U(g)e^{-tB}U(h^{-1})x,\qquad\|\mathcal F(p)\|\le M .
$$

左因子 $g$ 可取整个实群，且 $\mathcal F(g_0p)=U(g_0)\mathcal F(p)$。核对单值性。写 $C(p)=\bar p^{-1}p$，则
$$
       C(p)=h\exp(2itL)h^{-1},\quad
       \tfrac12\operatorname{tr}C(p)=\cos t,\quad
       \frac{C(p)-\cos t\,I}{i\sin t}=h(2L)h^{-1}.
$$
因此 $t$ 唯一，$h$ 在单位附近只差右乘实对角推进，它与 $e^{-tB}$ 对易。由此也能在不同实左因子坐标间拼接。

由定位真余量和 06 复旋转 (1) 的前两行，有 $d_*>d,\ \epsilon>0$ 及有限常数 $C$，使

$$
 \begin{gathered}
      \|p-\exp(i\beta L)\|\le\epsilon\sin^2\beta,\qquad 0<\beta<\pi\\
       \Longrightarrow\qquad
      \boxed{\quad \|e^{d_*\sin\beta\,Q}\mathcal F(p)\|\le C M.\quad}
 \end{gathered}                                                     \tag{3}
$$

确实将 $p\exp(-i\beta L)$ 送到三维复矩阵表示后，对数模为 $O(\epsilon\sin^2\beta)$，可用于 06 的 $\sin\beta$ 邻域。下文只取固定方向 $n$ 的指数，末节不用 06 复旋转稿另证 (3)。

以 $\theta_{j,R}\to0$ 表两个方向相对 $n$ 的实转角。令

$$
 \begin{gathered}
    H(w)=w-1/w+i,\qquad \zeta=(w-i)/(w+i),\\
    p_0(\zeta)=\tfrac12+\tfrac{15}{16}
                 \left(\zeta-\tfrac23\zeta^3+\tfrac15\zeta^5\right),
       \quad
    \theta_R(w)= p_0(\zeta)\theta_{1,R}+
                             (1-p_0(\zeta))\theta_{2,R},\\
    G_R(w)=R_{\theta_R(w)}\exp\big((\log H(w))L\big),\qquad
    F_R(w)=\mathcal F(G_R(w)).
 \end{gathered}                                                     \tag{4}
$$

$\arg H\in(0,\pi)$。$p_0(1)=1$，$p_0(-1)=0$，两端前两阶导数均为零。设 $T=|H|$，$\beta=\arg H$。$T\ge1$ 且 $T\sin\beta\ge1$。在 $|w|\ge1$ 取 $j=1$，在 $|w|\le1$ 取 $j=2$，等号处两种取法都可。因 $T\le3\max(|w|,1/|w|)$，有
$$
       |\theta_R(w)-\theta_{j,R}|
          \le C (|\theta_{1,R}|+|\theta_{2,R}|)\,T^{-3}.
$$
在 $G_R$ 左端剥去实旋转与实推进，
$$
    p=a_T^{-1} R_{-\theta_{j,R}}G_R(w)
          =a_T^{-1} R_{\theta_R(w)-\theta_{j,R}}
                         a_T\exp(i\beta L).
$$
转角误差至多放大 $T$ 倍，所得矩阵差为 $o_R(1)T^{-2}\le o_R(1)\sin^2\beta$。所以充分大 $R$ 时整条曲线都在全纯域，$\|F_R(w)\|\le M$。又由 (3) 及
$U(a_T)QU(a_T)^*=TQ$，
$$
   \|e^{d_*\Im H(w)\,Q_{j,R}}F_R(w)\|
               =\|e^{d_*\sin\beta\,Q}\mathcal F(p)\|\le CM .
                                                                    \tag{5}
$$

现在 $d_{j,R}\le d_*$，$\Im H(w)\ge\Im w$ 且 $\Im H(w)\ge\Im(-1/w)$。于是在各自半面有
$\|\Theta_{j,R}^{-1}F_R\|\le CM$。在另一半面要补的是参数模至多一的逆因子。先把 $Q_{j,R}$ 截至 $[0,N]$，得到整个上半面的有界全纯函数，在已处理的半面范数至多 $CM$，在其余实边也至多 $M$。在另一半面用最大模即得同界。具体地，$j=1$ 时在 $|w|\le1$ 的半圆上做，$w=0$ 的边界点不影响有界函数的上盖；$j=2$ 时先用 $w\mapsto-1/w$。也可在该端用半径趋零的小弧，未估计的因子上盖为 $e^{d_{j,R}N\,o(1)}$。去截断即得
$$
           \Theta_{j,R}^{-1}F_R
                  \text{ 在上半面全纯且范数至多 }CM\quad(j=1,2).
                                                                    \tag{6}
$$
全纯性先与紧谱测试配对，再用共同界。这里 (5) 只需在负责该因子奇异端的半面，另一方向的光荷可以任意大。

## 极限后的次序与稠密性

任取标量条带 Hardy 函数 $\psi$。由 (6)，$\psi(z)F_R(e^{-z})\in\mathscr S_R$。固定实边 $w\ne0$ 时，$H(w)$ 的虚部为一，由 (4) 及全纯坐标得到
$$
       F_R(w)\longrightarrow e^{i\log H(w) B}A\Omega .
$$
近此点可跨过边界延拓。两边用 $M|\psi|$ 支配，故上述向量在 Hardy 范数强收敛。

令 $x_0=e^{-idQ}A\Omega$。则 $x_0\in\operatorname{Dom}e^{-\pi B}$。由实推进的齐次性先在实 $\ell$ 上验证，再在 $0<\Im\ell<\pi$ 以同一边值延拓，得
$$
         e^{i\ell B}A\Omega=e^{id e^\ell Q} e^{i\ell B}x_0 .
$$
因此可得的强极限为
$$
          \Theta(z)\ e^{-dQ}\ e^{i\log H(w) B}x_0\ \psi(z).
                                                                    \tag{7}
$$
**$e^{-dQ}$ 始终在变参数推进的左边。** 不把它移到 $x_0$ 上，也不用逆 $e^{dQ}$。所有可由 $\mathscr S_R$ 强逼近的向量构成闭线性空间，取慢对角即可。由内菱形生成、Tomita 图逼近和截锥实空间的酉搬运，$x_0$ 在 $\operatorname{Dom} e^{-\pi B}$ 图稠密。式 (7) 中的变参数推进从此图到有界解析向量有界，由 $0<\Im\log H<\pi$ 和谱 Hölder 可见。故 (7) 对图域内任意 $x_0$ 都能强逼近。

取 $y\in E_{[-N,N]}(B)\mathcal H$。先在该紧谱空间上构造
$$
                    Y(z)=e^{-i\log H(w)B} y\,\psi(z).
$$
这是该空间值 Hardy 函数，范数至多 $e^{\pi N}\|y\|\,\|\psi\|$。按紧谱空间的 Hilbert 基截成有限张量和 $\sum x_j\psi_j(z)$，在 Hardy 范数收敛。每个 $x_j$ 都在上述图域内，且左乘 $e^{i\log H(w)B}$ 在这一紧谱空间上范数至多 $e^{\pi N}$，其余左因子是收缩。因此把有限和送入 (7) 后取极限，得到
$$
                    \Theta(z)e^{-dQ}y\,\psi(z).
$$
这里只消去了相邻的两次推进，不要求图核被任何有序的相异光荷乘积保持。$B$ 紧谱向量稠密，$e^{-dQ}$ 有稠密像，所以这些向量张成 $\Theta\mathscr H$ 的稠密子空间，完成强逼近方向。

结合第一节的弱极限方向，得到 (1)。确实对任意固定 $f$，$P(\mathscr S_R)f$ 的每一弱聚点都属于极限像，且由强逼近使 $f$ 减该聚点与极限像正交。因正交投影的范数平方等于与 $f$ 的配对，弱收敛同时给强收敛。

## 用一次截锥插值直接证角端点界

以下独立于 06 复旋转稿，只要求 (3) 的 $\sin^2\beta$ 宽度。若
$\|p-\exp(i\beta L)\|\le\epsilon\sin^2\beta$，则 $p=g\exp(itL)h^{-1}$ 的实坐标存在，且
$$
     |t-\beta|\le C\epsilon\sin\beta,\qquad
           \|g-I\|+\|h-I\|\le C\epsilon .
$$
确实 $\overline{C(p)}=C(p)^{-1}$，故迹实，离 $2\cos\beta$ 为 $O(\epsilon\sin^2\beta)$。这给所述反余弦估计且 $\sin t\asymp\sin\beta$。归一化迹零矩阵 $(C(p)-\cos t\,I)/(i\sin t)$ 为实，平方是一，离 $2L$ 为 $O(\epsilon)$，可用靠近单位的实行列式一的特征标架 $h$。由 $C(p)$ 公式 $g=ph\exp(-itL)$ 为实，并有相同小量。

先定 $D>d$ 和 $a>0$，使 $|u|\le a$ 时，$\exp(uL)$ 搬运后的定位仍紧含在 $C_{n,D}$，并为两端小实群扰动留下余量。令 $\omega$ 为 $0<\Im z<\pi$ 上实边区间 $[-a,a]$ 的调和测度。其余边值为零。对小 $t>0$，$\omega(it)\ge1-C_a t$，例如以 $e^z$ 搬到上半面，点 $e^{it}$ 的实部离区间 $[e^{-a},e^a]$ 的补集有固定距离即可。

取充分小的常数 $\tau>0$，置 $\alpha=\beta-\tau\sin\beta$。于是 $0<\alpha<\beta$，$\sin\alpha\ge(1-\tau)\sin\beta$。因 $0<\beta<\pi$，沿 $0\le u\le\alpha$ 有
$\sin(\beta-u)\ge c_0\tau\sin\beta$。
所以 (3) 中的 $\epsilon$ 足够小时，整条 $\exp(-iuL)p$ 落在上面全纯坐标内。确实其与 $\exp(i(\beta-u)L)$ 的距离不增，再用本节开头的坐标结论，误差参数至多 $C\epsilon/\tau^2$。特别末端可写作
$$
         \exp(-i\alpha L)p=g\exp(itL)h^{-1},
             \qquad 0<t\le 2\tau\sin\beta ,
$$
其中 $g,h$ 满足上述实群扰动余量。沿该曲线全纯延拓，用 $B$ 的紧谱测试识别，得到
$$
            e^{\alpha B}\mathcal F(p)
                 = f(it),\qquad f(z)=U(g)e^{izB}U(h^{-1})x .
$$

令 $T=K_{C_{n,D}}$。条带内 $\|f\|\le M$，实边 $|u|\le a$ 有 $\|e^{-\pi T}f(u)\|\le M$。使用[邻向指数图 (5)](rotation.md#恢复截锥的模图)的精确插值形式，
$$
                       \|e^{-\pi\omega(it)T}f(it)\|\le M .
$$
取实部是 $\omega$ 的全纯标量 $l$，对 $T$ 的紧谱截断 $P_j$ 考察 $e^{-\pi l(z)T}P_j f(z)$。它在条带有界，在两边几乎处处范数至多 $M$，用最大模再去截断即可。由 $\sin\beta\le\pi-\beta$，$\tau$ 足够小时
$\alpha\le \pi\omega(it)$，故谱 Hölder 给 $\|e^{-\alpha T} f(it)\|\le M$。此处对 $\beta\uparrow\pi$ 仍没有会爆炸的常数。

用单侧条带关系
$$
    \mathcal F(p)
      =e^{i(e^{i\alpha}-1)D Q}e^{-\alpha T} f(it)
$$
即得 (3)，甚至可取 $C=1$。具体先选择 $\tau$ 还满足 $(1-\tau)D>d$，取 $d_*=(1-\tau)D$，最后缩小 $\epsilon$。以上未把两方向的非交换指数相乘。

## 界限

只核对所用的复 Lorentz 坐标、角端点误差、调和测度常数、伸缩因子及 Hardy 张量逼近。式 (1) 未给两个真荷的谱投影之交在任一指定阈值的强收敛。应用于[磁点波包 (4)–(5)](../packet.md#用零平方的空间方向移动)还需区分 (2) 与无界逆的范数极限。
