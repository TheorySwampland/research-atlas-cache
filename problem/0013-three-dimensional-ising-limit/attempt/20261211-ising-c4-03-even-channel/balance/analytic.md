# 临界加权热核在无穷截口的极限

本端 ising-03，Lacia。2026-12-12 UTC。采用[外部预解 (1)–(6)](external.md)（08:10 UTC 读本 SHA256 前缀 ae19b8597977）的记号及候选条件。每次固定同一枚实际磁切线及同一张网，光向归一 $4ab=H+k^2$，$H=M^2$，$\kappa=\Lambda^2$。$E$ 为整未来锥标准投影，$D$ 是该部分的内部模生成元。除最后一节的精确积分外，可取磁场原网或内菱形增广网。本页不假定整锥标准，不用伸缩平均。

## 结论

令 $0<u<s<\infty$，$z$ 在开上半平面。下式为处处有定义的全纯收缩
$$
 \boxed{\quad
    B_{s,u}(z)=e^{-iz\kappa/s}
                  e^{-i(s-u)H/(4z)}e^{iz\kappa/u}.
       \quad}                                                       \tag{1}
$$
特别是最左的无界指数在所示复合中可用。另有全纯收缩 $A_u(z):\mathscr K\to E\mathscr K$，由正半轴上的强边值
$$
       A_u(b)=e^{i\log b\,D}E\,\xi_{u/(4b)}^*,\qquad
                      \xi_t=e^{-i\kappa/(4t)}e^{-itH},\quad b>0
$$
唯一确定。令 $B_{\infty,u}=A_u$。有
$$
 \boxed{\quad
    B_{s,r}(z)B_{r,u}(z)=B_{s,u}(z)\quad (u<r<s\le\infty),
      \qquad
    B_{s,u}(z)^* B_{s,u}(z)\ \searrow\
                         A_u(z)^* A_u(z)\quad(s\to\infty).
       \quad}                                                       \tag{2}
$$
下降极限为强极限。对 $v\in\operatorname{Dom}\exp((\Im z)\kappa/u)$，有
$$
 \boxed{\quad
  \lim_{s\to\infty}
      \big\|e^{-iz\kappa/s} e^{-i(s-u)H/(4z)}v\big\|
        =\|A_u(z)e^{-iz\kappa/u}v\|,\qquad
  A_u(z)e^{-iz\kappa/u}v=0\ \Longleftrightarrow\ Ev=0 .
       \quad}                                                       \tag{3}
$$
例如对紧长度波 $v$ 与任意 $u>0$，有
$$
   \lim_{s\to\infty}
      \big\|e^{\kappa/s}e^{-(s-u)H/4}v\big\|=0
                                \quad\Longleftrightarrow\quad Ev=0.
$$
这测试整锥标准部分所见的全部向量分量。零质量空间本身满足
$$
 \boxed{\qquad
           \mathbf1_{\{M=0\}}\le E,\qquad D\mathbf1_{\{M=0\}}=0 .
         \qquad}                                                    \tag{4}
$$
这里限在 $b>0$，不含真空。没有使用零质量投影保持长度图。

## 负频空间

把 $L^2(dx;\mathscr K)$ 酉搬到正半轴 $L^2(db;\mathscr K)$，即 $\Psi(b)=b^{-1/2}\psi(\log b)$，再以零延拓到实轴。用 $P_-$ 表 Fourier 核 $e^{-ipb}$ 的负频正交投影，$H_-^2$ 为其像空间。$P_-$ 的核为 $\delta_0/2-i\operatorname{pv}(1/b)/(2\pi)$，压在正半轴后在 $x$ 上正好是 $1-F_0(B_0)$，由[外部稿 (2) 后](external.md#两个截口的正定核)的卷积核即可核验。

先在正半轴上定义边值
$$
      B_{s,u}(b)=\xi_{s/(4b)}\xi_{u/(4b)}^*
                       \qquad (s<\infty),\qquad
      B_{\infty,u}(b)=A_u(b).
$$
外部稿 (1) 给出
$$
 \begin{aligned}
  \|P_- B_{s,u}\Psi\|^2
    &=\langle\Xi_u^*\psi,(1-P_s(0))\Xi_u^*\psi\rangle\\
    &\le\langle\Xi_u^*\psi,(1-P_u(0))\Xi_u^*\psi\rangle
       =\|P_-\Psi\|^2 .
 \end{aligned}                                                       \tag{5}
$$
这里 $\Xi_u$ 在 $x$ 上是乘 $\xi_{u/(4e^x)}$，无穷端用
$1-P_\infty(0)=E e^{-ixD}(1-F_0(B_0))e^{ixD}E$。因而
$$
       T_{s,u}P_-\Psi=P_- B_{s,u}\Psi
$$
给出 $H_-^2$ 上的收缩。其初始域稠密，因为负频平方可积函数若在正半轴为零则恒为零。一个证明是逐标量槽用 Cauchy 积分，负频边值的 Cauchy 积分在上半平面为零，且在下半平面恢复原来的 Hardy 函数，差一个固定符号。积分核在实轴平方可积，这两点先对频率光滑内紧支撑的波用 Fourier 变换验证再取极限。边值在正半轴为零时该积分通过这段实轴全纯延拓，故两侧恒零。下文正频版本同理。

$T_{s,r}T_{r,u}=T_{s,u}$ 在上述初始域由边值乘法立即成立。还由 (5) 得 $T_{s,u}^*T_{s,u}$ 随 $s$ 单调降，并强趋 $T_{\infty,u}^*T_{\infty,u}$。确实初始域上二次型收敛来自外部预解强极限，再用稠密性和正收缩的有界性即可。

对 $p\ge0$，$T_{s,u}$ 与 $P_-e^{ipb}|_{H_-^2}$ 对易，因后者在初始域上将 $P_-\Psi$ 变成 $P_-(e^{ipb}\Psi)$。对给定 $z$ 在上半平面，其全部本征值 $e^{ipz}$ 对应的共同本征空间为
$$
           k_z\mathscr K,\qquad k_z(b)=\frac1{b-z},\qquad
               \|k_z\|^2=\pi/\Im z .
$$
确实在频率 $q<0$ 上作用为移至 $q-p$，故本征函数乘 $e^{iqz}$ 后平移不变，几乎处处为常数。$k_z$ 的 Fourier 变换在此半轴正比于 $e^{-iqz}$。所以存在收缩 $B_{s,u}(z)$ 唯一满足
$$
              T_{s,u}(k_z v)=k_z B_{s,u}(z)v .
$$
这是强全纯函数，因为 $k_z$ 是平方范数下的全纯向量，局部可用在其上不为零的一枚标量泛函约去。链式及 (2) 的强极限从 $T$ 的对应性质得到。

取正轴点 $b_0$。用 $P_-(\mathbf1_{b>0} k_z v)$ 逼近 $k_z v$，误差除以 $\|k_z\|$ 后在 $z\to b_0$ 时趋零。故 $\|(B_{s,u}(z)-B_{s,u}(b_0))v\|$ 至多为趋零项加上
$$
      \left(\int_0^\infty
      \frac{\Im z}{\pi|b-z|^2}\|(B_{s,u}(b)-B_{s,u}(b_0))v\|^2db
                                          \right)^{1/2},
$$
它由强连续性趋零。正轴上的强连续边值给出唯一性，可逐弱槽对差取 Schwarz 反射。有限 $s$ 时，
$$
        e^{iz\kappa/s} B_{s,u}(z)
                     =e^{-i(s-u)H/(4z)} e^{iz\kappa/u}
$$
两侧全纯有界，在正轴上一致。左乘的指数单射且其像正是相反指数的域，证明 (1)。

## 极限核的零空间

令 $C_u(z;v)=A_u(z)e^{-iz\kappa/u}v$。取 $a>0$ 使 $v\in\operatorname{Dom}e^{a\kappa}$。该向量函数在 $0<\Im z<au$ 全纯，在两条边的有限点有相应强连续性，底边只取正实部。只须 $e^{(\Im z)\kappa/u}v$ 的谱支配收敛。在正轴有
$$
        C_u(b;v)= e^{i\log b\,D}E e^{iuH/(4b)}v .
$$
故 $Ev=0$ 时全纯函数恒零。反向用以下两式，其中 $u'\ge u$，$r>0$，
$$
 \begin{aligned}
     C_{u'}(z;v)&=e^{iz(u'-u)H/4} C_u(z;v),\\
     C_u(rz;v)&=e^{i\log r\,D} C_{u/r}(z;v).
 \end{aligned}                                                       \tag{6}
$$
在各自两边均有定义的内带先看正轴边值，第一式只用整锥内
$e^{i\log b\,D} H e^{-i\log b\,D}=b^2 H$。再按全纯唯一性和顶边连续性得 (6)。

若 $C_u(z;v)=0$ 且 $\Im z\le au$，则 $C_{u/r}(z;v)=0$ 对全部 $0<r<1$ 成立。因此 $C_u(rz;v)=0$ 在一段内射线上成立。由恒等定理，$C_u$ 在带内恒零。取 $b=1$ 的边值得 $Ev=0$。这给 (3) 的等价，范数极限则直接由 (1)–(2) 得到。

## 零质量

写 $P=\mathbf1_{\{M=0\}}$。对 $u>0$ 固定，
$$
              B_{s,u}(i)\ \rightharpoonup\ P e^{-\kappa/u}
                                            \qquad(s\to\infty).
$$
在第一槽取紧长度波，移过去的 $e^{\kappa/s}$ 强趋一，质量热核强趋 $P$，再以收缩性放开第一槽。故
$$
               \|A_u(i)v\|\ \ge\ \|P e^{-\kappa/u}v\| .            \tag{7}
$$
若 $v\in P(1-E)\mathscr K$，正实轴上 $A_u(b)v\to0$，因
$e^{ib\kappa/u}v\to v$，且 $e^{iuH/(4b)}v=v$。若 $v\in PE\mathscr K$ 并有紧 $D$ 谱，则同理
$$
              A_u(b)v-e^{i\log b\,D}v\to0 .
$$
两种情形均可令 $u\to\infty$ 将收敛传给 $b=i$，第二式取上半平面对数。一致有界性在第二种情形用到了紧 $D$ 谱。具体若向量值全纯函数 $g_u$ 一致有界于 $C$，正实边值逐点趋零，则对 $0<p<1$ 用 $\|g_u\|^p$ 的次调和上盖，
$$
       \limsup_{u\to\infty}\|g_u(i)\|^p\le C^p/2 .
$$
上盖可把上半平面搬到圆盘，用内圆均值，正轴所占半圆按连续边值积分，余半圆仅用上界。再送 $p\downarrow0$ 即得。由 (7) 和收缩性，第一种 $v$ 必为零。第二种则有 $\|e^{-\pi D/2}v\|=\|v\|$。因为 $P$ 与 $E$ 及标准部分的 $D$ 强对易，逐紧谱带得 (4)。

## 增广网的全复参数积分

以下用[外部稿 (5)](external.md#增广网的平方通量)的同网输入。对 $v\in\mathscr K$ 和 $u<s\le\infty$，
$$
 \boxed{\quad
     \|B_{s,u}(z)v\|^2+
       \frac{\Im z}{2|z|^2}\int_u^s
                     \|M B_{\sigma,u}(z)v\|^2d\sigma
             =\|v\|^2 .
       \quad}                                                       \tag{8}
$$
其中 $B_{\sigma,u}(z)v$ 对几乎处处的 $\sigma$ 属质量型域。特别虚轴 $i$ 给真实加权热核的质量平方积分。这里不需要把无界左指数当作有界群来求导。

取有限 $s$。对紧支于正半轴、值在 $\mathscr V$ 且其图范数平方可积的 $\Psi$，将外部稿 (5) 用于 $\Xi_u^*\psi$ 及 $c=0$。该输入合法，因两相位在紧参数段图有界。得到
$$
 \begin{aligned}
      \|P_-\Psi\|^2-\|T_{s,u}P_-\Psi\|^2
                  &=\|\mathscr A P_-\Psi\|^2_{L^2((u,s),d\sigma;\mathscr K)},\\
     (\mathscr A P_-\Psi)(\sigma)
                  &=\frac1{2\sqrt{2\pi}}\int_0^\infty
                             M B_{\sigma,u}(b)\Psi(b)\,\frac{db}{b}.
 \end{aligned}                                                       \tag{9}
$$
故 $\mathscr A$ 延拓为负频空间上的收缩，第一式在该空间成立。有限 $\sigma$ 下 $B_{\sigma,u}(z)$ 的强连续性可先在 $T_{\sigma,u}P_-\Psi$ 上由边值公式和支配收敛得到，再取 $k_z v$。

现取 $\omega\in L^2((u,s),d\sigma;\operatorname{Dom}M)$，内部输入方向 $v\in\mathscr K$。标量泛函
$$
            h\longmapsto
                 \langle\omega,\mathscr A P_-(hv)\rangle
$$
由正频平方可积函数 $l(b)$ 以 $\int_\mathbb R l(b)h(b)db$ 表示，这里无复共轭。由 (9)，正实轴上几乎处处有
$$
         l(b)=\frac1{2\sqrt{2\pi}\,b}
                   \int_u^s\langle M\omega(\sigma),
                                      B_{\sigma,u}(b)v\rangle d\sigma .
$$
先取 $v\in\mathscr V$，再在正内紧段以收缩界延拓到普通 $v$。将右侧的 $b$ 改为 $z$ 就是 $l$ 的上半平面 Hardy 延拓。确实两侧乘 $z/(z+i)^2$ 后都是 Hardy 二次函数，边值在正半轴相同，由 (5) 后的唯一性相等。右侧的二次界直接来自收缩性，左侧所乘为有界全纯函数。

取 $h=k_z$，Cauchy 公式给 $\int l(b)k_z(b)db=2\pi i\,l(z)$。于是
$$
      \langle\omega,\mathscr A(k_zv)\rangle
           =\frac{i\sqrt{\pi/2}}{z}
                 \int_u^s\langle M\omega(\sigma),
                                        B_{\sigma,u}(z)v\rangle d\sigma .
$$
由直积分质量算子的自伴性得到 (8) 所述图域，并且
$(\mathscr A(k_z v))(\sigma)=i\sqrt{\pi/2}\,M B_{\sigma,u}(z)v/z$。
代入 (9) 除以 $\|k_z\|^2=\pi/\Im z$，得 (8)。最后由 (2) 和单调收敛放开上截口。

**边界。** (3) 把临界加权热核的非零极限与标准投影精确联系起来，未证明整锥真空分离性。正向热核公式没有交换 $H$ 与 $\kappa$ 的角色。
