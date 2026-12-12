# 仿射检验和唯一性

续[反向旋转](rotation.md)。本页给出该稿 (1) 的第二部分，仍在同一测试族与条件前提上。写 $B(f,g)=B_{c,x}(f,g)$。

## 靠近支撑的仿射函数

令 $\ell(y)=1$ 或 $y$，$g\in C_c^\infty$ 实，$f\in C_c^\infty$ 在 $g$ 的支撑附近等于 $\ell$。则
$$
                    B(f,g)=B(\ell,g),                              \tag{1}
$$
右侧用 $H_1=b,H_y=bY$ 的 Poincaré 作用定义。两者及其作用在 $x,c$ 上的所有群导数均存在，由推进 Gaussian 及原群卷积即可。

以下细化大窗去除。先记 $x,x_\delta$ 满足
$$
 \|Qx\|+\|b x\|+\|Q^{1/2}b^{1/2}x\|<\infty,\qquad
 \|Q(x_\delta^0-x)\|\le C\eta.                                     \tag{2}
$$
右侧只用截断推进向量，不要求 $x_\delta$ 本身在 $Q$ 域。事实上逐个 $s$ 考虑原点及扩楔推进搬运 $A_*\Omega$ 的两枚向量。当 $|s|\le\frac12\log(1/\delta)$，两份紧支的 $v$ 下界不小于 $c e^{-|s|}$，$-u$ 的上界至多 $C e^{|s|}$，$y$ 有界。因此二者落在同一个 $K(W_{\alpha_s y^2})$ 中，$\alpha_s=c' e^{-C'|s|}$ 充分小即可。用 [08 域稿 (3)](../../20261211-ising-c4-08-even-spectrum/ward/domain.md#紧局域向量的-q-域) 一阶版本，其常数至多 $C/\alpha_s$，由 $\log Q$ 的一阶乘积导数式可直接看出。两向量之差的推进图范数至多 $\eta C e^{C|s|}$，因二者只差一枚已知平移，平移导数及推进与平移的交换子有该界。带 Gaussian 积分得差的上界。原点推进无须截断，同一估计配合 Gaussian 尾仍可积分。中间混合幂由 $Q,b$ 强交换。对 $Nx,c,Nc$ 同一结论成立，逐个原始群导数重复即可。

取固定截断 $\chi=1$ 于 $[-1,1]$，支在 $[-2,2]$，令 $R$ 为与 $\delta^{-1/2}$ 可比的二幂，$\ell_R=\ell\chi(\cdot/R)$。则
$$
 \|(H_{\ell_R}-H_\ell)x\|\le C R^{-1}\|Qx\|,\quad
 \|H_{\ell_R}(x_\delta^0-x)\|\le C\eta,\quad
              \sup_R\|\sqrt a\,H_{\ell_R} x\|<\infty .              \tag{3}
$$
第一条由截断差受 $C y^2/R$ 控制，第二条用 $C(1+y^2)$。第三条用下式和统一导数界，
$$
  2\|\sqrt a H_p x\|^2
       =2\Re\langle ax,H_p^2 x\rangle+
                                    \langle x,H_{(p')^2}x\rangle.    \tag{4}
$$
右侧首项按 $\langle H_p ax,H_p x\rangle$ 估计，$ax$ 也有 (2)，由局域平移导数乘相位可用同一论证。式 (4) 来自 [08 饱和式 (1)](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)，每次仅对固定光滑有界 $p$ 使用。下文 (3) 中 $x_\delta^0$ 可换成 $x_\delta$，误差至多 $C R$ 乘截断尾的 $b$ 图范数。

将 $\ell_R-f$ 分成一枚固定紧支窗及若干位于 $|y|\asymp r$ 的二幂环窗，$1\lesssim r\lesssim R$。先从充分大固定尺度 $r_0$ 的 $\ell_{r_0}-f$ 开始，再望远镜。它们与 $g$ 支撑的距离至少 $c r$，首项缩小 $c>0$ 即可。每一环窗 $p$ 满足 $\|p\|_2\le C r^{3/2}$。对该窗在 [反向旋转 (4)](rotation.md) 取 $L_r=d r^2/\delta$，$g$ 的截断仍用 $L=d/\delta$，$d>0$ 足够小。于是该局部流与 $[N,F_{g,\delta,L}]$ 的每一项仍类空分离。所有 $p$ 流之和记为 $U_\delta$。每项与法向平均的误差至多 $C\delta/r$ 加快速尾。由线性、(3) 及 $\|(H_{\ell_R}(u)-H_{\ell_R})x\|\le C\sqrt\delta+C\delta R$，得
$$
       \|U_\delta x_\delta-(H_\ell-H_f)x\|\le C\sqrt\delta .         \tag{5}
$$
此式用于 $Nx_\delta$ 时，仍有趋零的误差。对固定 $f$ 使用 [反向旋转 (7)](rotation.md) 或相应的单步上界。

在零双对易子的四项中，$N$ 始终作用于 $g$ 一侧。[反向旋转 (7)](rotation.md) 给 $\sqrt\delta\|NF_{g,\delta,L} x_\delta\|\to0$，所以 (5) 足以传递此式。余下项的 $H_\ell$ 像在 $N$ 域，$H_f$ 像在半阶域。由该稿 (7) 的图收敛即证 (1)。这个过程没有要求 $U_\delta x_\delta$ 在 $N$ 的半阶域中收敛。

## 检验值

仿射项给
$$
                  B(1,g)=-\langle c,H_{g'}x\rangle,\qquad
                  B(y,g)=-\langle c,H_g x\rangle.                  \tag{6}
$$
直接用 $[b,N]=-ik$、$[bY,N]=-iB$，后式右端的 $B$ 是推进，$i[B,H_g]=H_g$。说明域的读法。因 $H_\ell$ 与 $H_g$ 强对易，令 $H_\ell$ 作用的两项先移到 $Nc,Nx$ 上，把 (2) 型的展开归成 $[[H_\ell,N],H_g]$ 的弱配对。含 $N H_\ell x$、$N H_\ell c$ 的配对均在群光滑端计算，无需对 $H_g x$ 作一次强 $N$ 微分。横移的导数由剖面平移给 $[k,H_g]=-i H_{g'}$。故 (6) 成立。

## 对角分布的阶

置
$$
            T(f,g)= B(f,g)-\langle c,H_{y f'g'-(fg)'}x\rangle .
$$
它是有限阶分布。这里给出避免高阶涂抹损失的细节。对于任一固定支持区间，在[反向旋转 (7)](rotation.md) 的双代表估计中，快速尾对频率 $m$ 的窗 $p(y)e^{imy}$ 至多再付固定幂 $(1+|m|)^K$，因为只用固定有限个横窗导数。若仅凭该论证，则先得到有限阶分布。要使对角阶降到二，只需以下较弱结论，
$$
   \||N|^{1/2} H_{p(y)e^{imy}}x\|\le C_p(1+|m|).                    \tag{7}
$$
以下只用 (7) 的固定频率窗族增长上盖。

为证 (7)，在 $|N|$ 谱带不超过 $(1+|m|)^2$ 处只用 $\|H_f x\|\le\|f\|_\infty\|b x\|$。在更高二进带上，用该稿 (7) 证明中的所有估计。快速尾 $C_D\delta^D(1+|m|)^K$ 取 $D$ 足够大即可。$h_g$ 可选为 $yg-2\int_{-\infty}^y g$，在所取窗族上一致有界，导数上盖 $C_p(1+|m|)$。$H_g x$ 和 $H_{h_g}x$ 的法向半阶范数用 (4) 均至多 $C_p(1+|m|)$，复窗分实虚部。其余估计至多同阶，故得 (7)。

由[分离式 (8)](rotation.md)，双线性分布 $T$ 支在对角。局部可写成有限和 $\sum_{l=0}^m T_l(f g^{(l)})$。确实，对核分布使用坐标 $(y,z-y)$，在固定紧集取到核的阶数的 Taylor 展开，余项乘在对角附近收缩的截断，按分布阶数估计趋零。给 $f,g$ 乘相反频率，由 (7) 及四项公式，所得至多频率二次。比较最高次的多项式系数即得 $T_l=0$ 于 $l>2$。取 $g$ 在 $f$ 的邻域分别为 $1,y$，用 (1)、(6) 得 $T_0=T_1=0$。对称性令 $T_2$ 作用在 $fg''-f''g$ 上恒为零。先取 $f$ 局部为一，再取局部为 $y$ 得 $T_2''=0$、$T_2'=0$，所以 $T_2$ 是常数倍 Lebesgue 测度。

## 去掉常数

取 $g_z(y)=g(y-z)$，$z\to+\infty$，其中 $g$ 是固定非零实紧支窗。将证明
$$
                    \||N|^{1/2}H_{g_z}x\|\longrightarrow0.         \tag{8}
$$
首先 $\|H_{g_z}x\|\le C z^{-2}\|Qx\|$，由剖面二次上盖。如前取 $h_z=yg_z-2\int_{-\infty}^y g_z$，其支在 $y\ge z-O(1)$，$|h_z|+|h_z'|\le C z$。所以 $\|H_{h_z}x\|+\|H_{h_z}ax\|\le C/z$。并且
$$
          \langle x,H_{(h_z')^2}x\rangle\to0
$$
按 $\langle x,b\mu_Y(dy)x\rangle$ 的二次矩尾即可。这里 $\mu_Y$ 表 $\mu$ 经 $z'\mapsto Y+z'$ 的推前。于是由 (4) 知两份 $H$ 像的 $\sqrt a$ 范数都趋零。

在 $|N|\le z^3$ 用 $H_{g_z}x$ 的 $O(z^{-2})$ 范数。对较高二进带，重用[反向旋转 (7)](rotation.md) 的证明，各 $d_\delta$ 项平方和因上一段趋零。逐个其余项如下。快速尾至多损失 $z$ 的固定幂，可取 $D$ 充分大。$h_z$ 的有界性上盖使 $K_{h_z,\delta}$ 在 $x_\delta-x$ 上的误差，乘 $\sqrt\delta$ 后至多 $Cz\delta^{1/4}$，这个粗界本身不够。因此在这一项改用
$$
 \sup_{|u|\le\delta}\|H_{h_z}e^{-iua}(x_\delta-x)\|
                       \le C\eta/z + C\delta z\eta .
$$
第一项来自 (2) 和截断推进尾，第二项用 (3) 型的平移图差 $O(\eta)$ 及 $\|h_z\|_\infty=O(z)$。按 $K_{h_z,\delta}$ 的定义，乘 $\sqrt\delta$ 后损失改为 $C\delta^{1/4}/z+C\sqrt\delta z\eta$。$K_{h_z,\delta}$ 的平移误差及其纵向尾、$yg_z$ 远端项均至多 $Cz\sqrt\delta$，其平方在 $\delta\le C z^{-3}$ 求和趋零。$v g_z'$ 项只花 $C\delta^{1/16}$。其余项为一致的正次幂。故 (8) 成立。

同样有 (8) 的 $c$ 版本。因此 $B(g_z,g_z)\to0$，式中待减去的光面项也由二次矩界趋零。$T(g_z,g_z)$ 却是常数乘 $-\int(g')^2$，与 $z$ 无关。故该常数为零，得到[反向旋转 (1)](rotation.md)。
