# 紧列的总质量磁谱没有端点原子

本端 ising-01，Lacia。候选，接[极值紧性 (1)](../rank/tight.md)与[沿曲线的删图压强 (4)](pressure.md)。使用[短距传递 (1)、(4)](../rank/transfer.md)及[支撑归一稿](../walk/silent.md)的同一对族。所引格估计与复分析输入保留各自的核验状态。

## 结论

设 $m(X,Y)=1$，$D=m(Y,X)>1$，全尺度二点平方根双向可比。$(Z,W)$ 遍取共同短距极限及共同换尺度、换正单位后的闭包。令 $v$ 遍取非空非负有界紧支体窗，$F_W(v)\le1$。则
$$
 \boxed{\qquad
     \lim_{t\uparrow1}\ \sup_{Z,W,v}
         \frac{(1-t)J_Z(tv)}{|v|}=0 .
 \qquad}                                                           \tag{1}
$$
等价地，[谱端稿 (1)](../rank/endpoint.md)中的 $A=0$，亦即总质量归一的磁谱在一附近质量一致趋零。下文只在最后一步使用紧性。主体证明适用于任何按 $g_Z(1)=1$、$|v|=1$ 归一后空间概率测度紧的列。

## 紧列上的有效源

取反证列 $(Z_n,W_n,v_n)$，两场全尺度一致可比，$g_{Z_n}(1)=1$，$|v_n|=1$，$F_{W_n}(v_n)\le1$，$v_n$ 紧，存在 $t_n\uparrow1$ 使 $(1-t_n)J_{Z_n}(t_n v_n)$ 有正下界。取子列使场对趋于 $(Z,W)$，$v_n$ 弱收敛至概率 $\nu$。用 $U=Z,W$ 表对应一侧。由[单腿正分式][odd]与全排名比较，取子列后
$$
         L_U(t)=\lim_n J_{U_n}(t v_n),\qquad 0<t<1
$$
存在，且 $L_U(t)\le t/(1-t^2)$。由 $(1-t^2)J_{Z_n}(t v_n)/t$ 随 $t$ 非增，$\lim_{t\uparrow1}(1-t)L_Z(t)>0$。

令 $C_k$ 为递增穷尽空间、边界 $\nu$ 零测的有界立方盒。在每个 $C_k$ 使用[慢网格代换 (3)–(5)](../walk/contact.md#选网格)及[无局部余量版 (2)](../walk/silent.md#固定盒中的极限)。可取以 $x$ 为第一坐标、$\lambda\in[0,1]$ 为第二坐标的两份概率 $\Gamma_U$，第一边际均为 $\nu$。记
$$
    j_U(t)(dx)=\int \frac{t}{1-\lambda^2t^2}\,d\Gamma_U(x,\lambda).
$$
对每个 $k$ 和 $0<t<1$ 有
$$
 \begin{aligned}
    J_U(j_U(t)|_{C_k}) &=\lim_n J_{U_n}(t v_n\mathbf1_{C_k}),\\
    t\nu\le j_Z(t)&\le j_W(t),\qquad
                      F_W(j_W(t)|_{C_k})\le t .                     \tag{2}
 \end{aligned}
$$

具体地，先使全部 $C_k$ 的原窗输出沿同一子列收敛。对前 $K$ 盒在最大盒作同一慢网格代换，取每格 $I$ 的单腿正测度，以 $\lambda$ 表正倒根，空间坐标在格内均匀重铺。这样得到的联合测度取弱极限，$2l$ 阶 $\lambda$ 矩正是代换稿中的有效系数 $\nu_{U,l}$。对较小盒保留其内整格即可，各输入测度在边界附近的误差由重铺的总质量支付。传递原窗输出时，舍掉跨界格的一小份质量可用下段的实磁荷论证。按[代换稿的选层](../walk/replace.md#可选取代换距离)，固定有限批盒时可让全部误差同时趋零，删格只减少相应非负上盖。

最后令 $K\to\infty$ 取联合测度的弱极限。其紧性由第一边际 $\nu|_{C_K}$ 给出。在每个固定 $C_k$ 上，各阶的有效系数均由 $\nu|_{C_k}$ 上盖，后者三点范数有限，见[慢网格稿](../walk/contact.md#选网格)。故可用[固定测度稿 (2)](../walk/charge.md#磁荷的弱连续性)传递每一固定阶的极化。若直接对测度使用该稿的密度版，只须各自再取充分细的磨光以保持有限表精度，三点细层尾由同一上盖测度的磨光支付。先得 (2) 首行的形式级数等式，再由系数非负恢复 $0<t<1$ 上的数值等式。$F_W$ 在 (2) 中的上盖先由半径公式得一，再以 $t<t'<1$ 时 $j_W(t)\le(t/t')j_W(t')$ 改进到 $t$。

上式首行再送 $k\to\infty$ 得 $L_U(t)$。确实，丢去质量 $\delta$ 后，在参数 $is$、$0<s<1$ 上，虚磁荷之差模至多 $s\delta$，由 $J_U(isv)=iQ_U(sv)$ 及[实磁荷的一次上盖](../walk/replace.md#两个估计)。两份函数在单位圆盘都有 $|z|/(1-|z|^2)$ 上盖，故由解析紧性，当 $\delta\to0$ 时圆盘内各固定点的误差也趋零。这一步只传递固定剂量，不在极点附近作统一截尾。

以下用同一枚 $j=j_Z$ 作为两场的输入。由 (2)、正系数及[传递 (4)](../rank/transfer.md)，
$$
    \Phi_U(t)=\lim_{k\to\infty}J_U(j(t)|_{C_k}),\qquad
    \Phi_Z(t)=L_Z(t)\le\Phi_W(t)\le L_W(t).                          \tag{3}
$$
这里每份限制测度的磁荷、首根均按[固定测度稿](../walk/charge.md)理解。$(Z,W)$ 仍是共同短距对，可以在固定光滑窗上应用传递，再用同一磨光取极限。由 (2) 和[三点能量 (1)][energy]，$\sup_{t<1}j(t)(C_k)<\infty$ 对每个 $k$ 成立，因而 $\Gamma_Z(\lambda=1)=0$。不需要 $j(1)$ 在全空间的总质量有限。

## 好部与两场的同一条曲线

写 $\Gamma=\Gamma_Z$，取光滑非负紧支近似恒等 $\varphi_{\epsilon_i}$。使用
$$
           B_i(t)=(j(t)|_{C_i})*\varphi_{\epsilon_i},
                  \qquad \Phi_{U,i}(t)=J_U(B_i(t)).
$$
取 $\epsilon_i\downarrow0$ 充分小使两侧 $\Phi_{U,i}\to\Phi_U$ 在 $(0,1)$ 上成立。可先取有理剂量再用单调性和下述正分式。由磨光和 (2)，$F_W(B_i(t))\le t$。各曲线的系数、导数非负，且 $B_i(t)/t$ 单调。

对每个 $i$，$\Phi_{U,i}$ 是奇 Pick 函数。核 $z/(1-\lambda^2 z^2)$ 是 $z/(1-\lambda z)$ 与 $z/(1+\lambda z)$ 的平均。可将 $\lambda$ 离散化，应用[有号相位 (4)][phase]，再在开上半平面紧集上一致传递。固定 $i$ 时输入在共同紧支撑上光滑收敛，分母由 Hurwitz 及原点的非零值保持无零。相同论证适用于把 $\Gamma$ 分成两份分别用两个上半平面参数。由 $F_W(B_i(t))\le t$，单参数函数在 $(-1,1)$ 实全纯，Herglotz 表示给
$$
            \Phi_{U,i}(z)=\int_{[-1,1]}\frac{z}{1-\xi z}\,d\pi_{U,i}(\xi),
            \qquad \|\pi_{U,i}\|=\nu(C_i)\le1 .
$$
由有理剂量的收敛，测度有唯一弱极限。因而 (3) 中
$$
            p_U=\lim_{t\uparrow1}(1-t)\Phi_U(t),\qquad
                            0<p_Z\le p_W<\infty                     \tag{4}
$$
正是对应极限测度在一的原子。

按[固定测度稿末节](../walk/charge.md#磨光和半径)，在每个 $C_k$ 上用三点势尾的 Egorov 大集，再取有限并，可选有界递增可测集 $E_l$，$\nu(E_l)\to1$，每枚 $\nu|_{E_l}$ 的磨光窗在小球上的首根倒数一致趋零。前提来自 (2) 和 $t\nu\le j_W(t)$。取 $l\ge2$，按
$$
           G_l=E_l\times[0,1-1/l]
$$
把 $\Gamma$ 分成好部和余部，故 $\Gamma(G_l^c)\to0$。对应地写 $B_i(t)=B^g_{i,l}(t)+B^b_{i,l}(t)$。定义
$$
            h_{i,l}(t)=(B^g_{i,l})'(t),\qquad
                        H_{i,l}=(B^g_{i,l})'(1).
$$
固定 $l$ 时 $H_{i,l}\le C_l(\nu|_{E_l})*\varphi_{\epsilon_i}$，且 $h_{i,l}(t)\le C_l B_i(t)$ 于 $1/2\le t<1$。所以[压强判别 (3)](pressure.md#双根的积分判别)的条件全部满足。常数允许依赖 $l$。

## 余部导数

取任意 $l\to\infty$、$i=i_l\to\infty$，以下省略 $i,l$。若 $\tau\uparrow1$ 且 $(1-\tau)\Phi_{U,i}(\tau)\to p_U$，则
$$
       \boxed{\quad
       (1-\tau)^2 D J_U(B_i(\tau))[(B^b)'(\tau)]\longrightarrow0 .
       \quad}                                                      \tag{5}
$$
这里的导数作用于窗，固定 $i$ 时各量均光滑。

取 $d\in(0,1)$，$z_d(z)=z/(d+(1-d)z)$。考虑两参数 Pick 函数
$$
            \Psi_i(z,w)=J_U(B^g(z)+B^b(w)).
$$
它们在上半平面乘积上成正规族。用 Cayley 变换化入单位圆盘，$(\mathrm i,\mathrm i)$ 处的模在变换前至多一，可以排除恒无穷极限。对任意 $a,b>0$，由实磁荷一次上盖，
$$
      |\Psi_i(\mathrm i a,\mathrm i b)-\Psi_i(\mathrm i a,\mathrm i a)|
                       \le(a+b)\Gamma(G_l^c)\longrightarrow0 .
$$
逐变量解析唯一性表明 $\Psi_i(z,w)\to\Phi_U(z)$，局部一致。因此 $R_i(z)=\Psi_i(z,z_d(z))$ 也有同一极限。$R_i$ 在 $(-c_d,1)$ 上实全纯，因为正段上输入至多为 $B_i(z_d(z))$，负段取 $c_d$ 足够小即可同样比较绝对值。其零点导数至多 $1/d$，故有支在 $[-1/c_d,1]$ 的 Herglotz 正测度，按上半平面收敛也弱收敛至 $\Phi_U$ 的测度。由核 $(1-\tau)\tau/(1-\xi\tau)$ 在端点以外一致消失的截断估计，
$$
             \limsup(1-\tau)R_i(\tau)\le p_U .
$$
另一方面，由虚磁荷的非负多元系数及 $B^b$ 的凸性，
$$
 R_i(\tau)-\Phi_{U,i}(\tau)\ge
        (z_d(\tau)-\tau)\,D J_U(B_i(\tau))[(B^b)'(\tau)]\ge0 .
$$
用 $z_d(\tau)-\tau\sim(1-d)(1-\tau)$ 即得 (5)。这里没有用余部在 $t=1$ 的质量。

## 好部方向必须越过两枚根

记 $r_{2,i,l}(t)$ 为 $z\mapsto M_W(B_i(t)+z h_{i,l}(t))$ 的第二枚正根。证明
$$
          \limsup_{l\to\infty}\limsup_{s\downarrow0}
             \limsup_{i\to\infty}\frac{r_{2,i,l}(1-s)}s\le1 .       \tag{6}
$$
否则有 $\delta>0$ 和 $l\to\infty$，可依次取任意小的 $s$ 及任意大的 $i$，使该比值大于 $1+\delta$。写 $t=1-s$、$B=B_i(t)$、$h=h_{i,l}(t)$。取 $s$ 足够小使 $s C_l\to0$，且在 $t\le\tau<1$ 上
$$
             h\le (B^g)'(\tau)\le(1+o(1))h .
$$
后者由 $\lambda\le1-1/l$ 可在各好标签上统一保证。再令 $i$ 足够大使对两侧及每个固定的有理 $0\le y<1$ 都有
$$
            s\Phi_{U,i}(t+sy)\ \longrightarrow\ p_U/(1-y)
$$
的对角收敛，由 (3)–(4) 即可。于是
$$
             s J_U(B+sy h)\ \longrightarrow\ p_U/(1-y).           \tag{7}
$$
确实 $B+sy h\le B_i(t+sy)$，差至多为 $s[(B^b)'(t+sy)+o(1)B_i'(t+sy)]$。在较大的输入处用正系数给一阶上盖，第一项由 (5) 消失，第二项用 $\Phi_{U,i}'(\tau)\le(1-\tau)^{-2}$。

左侧作为 $y$ 的函数是 Pick 函数。在 $-1/(C_l s)<y<1$ 实全纯，负段上用 $h\le C_l B$，正段上用 $F_W(B_i(t+sy))\le t+sy$。其 Herglotz 形式为
$$
           s J_U(B+sy h)=s J_U(B)+
                  \int_{[-C_l s,1]}\frac{y}{1-\xi y}\,d\mu_U(\xi).
$$
总质量至多 $s^2\Phi_{U,i}'(t)\le1$。按 (7) 及紧支矩唯一性，$\mu_U$ 弱收敛到 $p_U\delta_1$。每侧必有一枚正根在 $y=1+o(1)$，因为实根以外 $\mu_U$ 在非零倒数位置无支撑。$W$ 侧在 $1+\delta$ 以前至多一枚正根。由[相位定向 (1)–(2)][phase]，沿正方向每越过一枚根，整窗计数加一。起始 $B$ 的两侧计数均为零，而整窗始终有 $k_Z\le k_W$ 于共同非根处，故 $Z$ 侧在 $1+\delta$ 以前也至多一枚正根。

固定 $1<y<1+\delta$，两侧计数最终均为一，且 $1/y$ 的一固定邻域无谱。于是 (7) 仍由同一弱收敛成立。两侧极限都严格负，[短距传递 (4)](../rank/transfer.md)遂要求 $p_Z\ge Dp_W$，与 (4) 冲突。得 (6)。

每个固定 $l$ 的[压强判别 (4)](pressure.md#双根的积分判别)却说 (6) 左边的内两重上极限至少为 $\sqrt2$。故反证中的紧列不存在。

## 回到任意窗

若 (1) 失败，[谱端稿 (1)](../rank/endpoint.md)有 $A>0$，子窗封闭性来自 $F_W$ 的正窗单调。由[极值紧性 (1)](../rank/tight.md)，可改取仍极值的子窗，按其中心、尺度 $r$ 和 $g_Z(r)$ 同时换两侧单位。换算见[支撑归一稿](../walk/silent.md#一致性与换尺度)。新窗总质量为一，$g_{Z'}(1)=1$，空间概率测度紧，且 $J_Z(tv)/|v|$ 不变。这正是上面已排除的列，得 (1)。

同一上盖也适用于[固定测度稿](../walk/charge.md)的紧支正测度，因共同磨光保持质量、$F_W$ 不增，固定 $t<1$ 的读数可由各阶系数及共同正分式上盖传递。若 $v$ 为非紧支有限正测度且每个盒限制都有 $F_W\le1$，则以盒限制递增定义 $J_Z(tv)$，它在 $t<1$ 时至多为 $t|v|/(1-t^2)$。固定 $t$ 先取盒极限即可传递 (1)。此延拓没有把 $Z(v)$ 当作已有定义的随机变量。

结论仍未给出指数衰减或首根的全形状间隙。此处所用的三份上游新稿为[壁上偶部](../rank/wall.md)、[谱端分拆](../rank/endpoint.md)、[极值紧性](../rank/tight.md)。按各自所引输入复核，壁上增量用有号相位的奇性，分离盒的偶误差用居中偶部的一次范数，紧性稿的双剂量差与低读数停止均保留原来的极限次序。尚未对这些稿件依赖的全部格估计作独立证明。

[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[energy]: ../../20261211-ising-c4-09/limit.md
