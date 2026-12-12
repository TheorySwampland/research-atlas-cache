# 可随时终止的矩阵字实现正交联络

本节处理第七批中 $p$ 阶内部矩阵 $C=(C_1,\ldots,C_9)$ 和两个已标记的 $p\times q$ 复矩形 $Z_2,Z_3$。合成
$$
 Z=\sigma[Z_2,Z_3]\in M_{p,2q},\qquad
 |(H,U)|^2=\sum_i\|H_i\|_2^2+2\|U\|_2^2 .
$$
$H=\dot C,\ U=\dot Z$，$\sigma=s^{-1}$ 如[法向嵌入](../relative/lift.md)。此度量对应实际横跨块在上下两处同时出现。设
$$
 \begin{aligned}
 \mathcal L(T)&=\tfrac12\sum_i[C_i,[C_i,T]],\qquad D=ZZ^*,\\
 \mathcal M(T)&=\mathcal L(T)+\tfrac12(D T+T D),\\
 O K&=([K,C_i]_{i=1}^9,K Z),\qquad K\in\mathfrak u(p).
 \end{aligned}
\tag{1}
$$
在反 Hermitian 实空间上 $O^*O=2\mathcal M$。在所有矩阵上，$e^{-u\mathcal M}$ 为完全正、保序、次保单位的映射，见下文。先在 $\mathcal M>0$ 的开集上工作，记 $\mathcal R=\mathcal M^{-1}$。

## 终止字

存在到固定可分 Hilbert 空间的光滑等距
$$
 W=W(C,Z):\mathbb C^p\to\mathscr D,\qquad
 W(g Cg^*,g Z)=W(C,Z)g^* ,
\tag{2}
$$
满足
$$
 W^* dW[H,U]=-(O^*O)^{-1}O^*(H,U).
\tag{3}
$$
当实方向 $h=(H,U)$ 与 $\operatorname{ran}O$ 正交时，有
$$
 (dW[h])^*dW[h]=\mathcal R\left(\sum_i H_i^2+U U^*\right).
\tag{4}
$$
尤其对水平空间的任意正交归一基 $(h_a)$，
$$
 \sum_a (dW[h_a])^* dW[h_a]\le C p\,\mathcal R(I).
\tag{5}
$$
对任意竖直方向 $OK$ 则 $dW[OK]=-WK$。此处水平、竖直分别指群轨道的正交补与轨道方向，不同于法向管的两个方向。

**证明。** 取 $B=(\sum_i C_i^2+D)/2$。对 $l\ge0$、符号 $i_1,\ldots,i_l$ 及实数 $u_0,\ldots,u_l\ge0$ 定义
$$
 (Wv)_{i_1\ldots i_l}(u_0,\ldots,u_l)
 =Z^* e^{-u_l B} C_{i_l}\cdots C_{i_1} e^{-u_0 B}v ,
\tag{6}
$$
其中每两个相邻 $C$ 之间都有对应的 $e^{-u_j B}$，以下按这一约定作字乘积。$l=0$ 就是 $Z^*e^{-u_0 B}v$。$\mathscr D$ 以这些指标作正交直和，对各非负 $u_j$ 用 Lebesgue 测度，值在 $\mathbb C^{2q}$。每一项到第一次出现 $Z^*$ 时终止。

对另一组输入加撇号，将
$$
 \mathcal M_{12}(T)=B T+T B'-\sum_i C_i T C_i'
$$
作为混合生成元。由指数的 Duhamel 展开，$e^{-u\mathcal M}$ 等于所有总等待时间为 $u$、尚未终止的字在 $T$ 两侧的共轭和。对固定 $u$ 级数按指数级数绝对收敛。这说明完全正性。因 $\mathcal M I=D$，
$$
 \int_0^b e^{-u\mathcal M}(D)\,du
        =I-e^{-b\mathcal M}(I)\ \uparrow\ I.
$$
于是次保单位且 $W^*W=I$。同样的双线性展开及 Cauchy–Schwarz 给
$$
 W(C,Z)^* W(C',Z')=\mathcal M_{12}^{-1}(Z Z'^*)
\tag{7}
$$
当两输入足够接近时成立，此时混合生成元的 Hermitian 部仍严格正。核 (7) 在对角线附近光滑，故 $W$ 在 Hilbert 范数中光滑。具体地，任两次差商的内积可对该核两侧分别作差商，由核的混合微分连续性知差商为 Cauchy 列，对更高微分逐次重复。式 (2) 从 (6) 得到。

对 (7) 右变量微分，
$$
 \begin{aligned}
 \mathcal M(W^*dW)&=ZU^*-\dot B+\sum_i C_i H_i\\
 &=\tfrac12\Big(\sum_i[C_i,H_i]+Z U^*-U Z^*\Big)=-O^*h/2 .
 \end{aligned}
$$
这证明 (3)。再分别对两变量沿同一水平方向各微分一次，两项一次核导数均为零，只剩
$\mathcal M((dW)^*dW)=UU^*+\sum H_i^2$，证得 (4)。将基扩大到全实空间，由完全正性和 $\sum t_a^2=pI$、矩形实正交基平方和 $2qI$（度量系数二已计入），即得 (5)。竖直方向直接对 (2) 求导。

## 在实际变量上控制终止时间

仍用[固定小比例的参数](../relative/scale.md)，先固定 $\theta$。下文常数 $C_\theta$ 可以很大，但与 $p$ 和 $|C|$ 无关。要求[相位好支](../relative/phase.md)的 $g(C)\ge\gamma=s^{-346}/2$。则
$$
 \mathcal L|_{\operatorname{Tr}=0}\ge c\gamma .
\tag{8}
$$
对 Hermitian $T$ 在其本征基上写出酉通道的能量，等于酉对易子 HS 平方均值的一半。对有界化的两组矩阵，沿 $e^{\mathrm i rT}$ 作共轭微分，前后对易子由 HS Lipschitz 性控制，酉指数同样适用。于是该能量至多 $C\sum\|[C_i,T]\|_2^2$，证得 (8)，复化不变。

在已有 $C,Z_2$ 的状态上加独立 $Z_3$，圆复高斯元素方差 $1/p$。对足够大的常数 $C_1$，取 $v=C\gamma^{-1}\log(e/\theta)$ 使得在 (8) 下
$$
 \Pr_{Z_3}\!\left\{
   \|e^{-v\mathcal L}(Z_3Z_3^*/b)-I\|>1/8
           \text{ 或 }\|Z_3\|>C_1\right\}\le e^{-c_\theta p},
 \qquad b=q/p.
\tag{9}
$$
证明与[第七批式 (8)](../relative/scale.md)相同。$e^{-v\mathcal L}$ 完全正、自伴且保迹保单位，作用于秩一单位投影后算符范数至多 $1/p+e^{-c\gamma v}$，足够在单位球上取网。对 $Z_2$ 只另要求 $\|Z_2\|\le C_1$，由前述 $X,Z_2$ 边缘支配，其补集总概率同样指数小，不需给定 $C$ 后的条件概率。

用实标量乘子将这三项各在一倍阈值取一、到两倍阈值截为零。乘子具有 $C_\theta$ 的总梯度界。说明其中随 $C$ 变动的热算符。令 $dT=([C_i,T]/\sqrt2)_i$，$\mathcal L=d^*d$。对 HS 单位 $H$，$\dot d(T)=([H_i,T]/\sqrt2)_i$。微分指数并配对 $T_0=zz^*$、$|z|=1$ 与 $Q=Z_3Z_3^*/b$。两个积分分别含
$$
 \langle d e^{-(v-u)\mathcal L}T_0,\dot d e^{-u\mathcal L}Q\rangle,\qquad
 \langle \dot d e^{-(v-u)\mathcal L}T_0,d e^{-u\mathcal L}Q\rangle .
$$
第一项用 $\|\dot d e^{-u\mathcal L} Q\|_2\le C\|Q\|$ 和 $\|d e^{-r\mathcal L}\|_{2\to2}\le C/\sqrt r$。第二项可如下处理。对正的 $T=e^{-(v-u)\mathcal L}T_0$，$\operatorname{Tr}T=1$，令 $Q_u=e^{-u\mathcal L}Q$。对每个 $i$ 把 $[H_i,T]$ 中的 $T$ 分到内积两边，用 HS Cauchy–Schwarz，得绝对值至多
$$
 C \left(\sum_i\operatorname{Tr}T\, [C_i,Q_u]^*[C_i,Q_u]\right)^{1/2}.
$$
因 $Q$ 自伴，左右的平方对易子相同。对 $u$ 积分用
$$
 \frac{d}{du}\operatorname{Tr}\!\left(e^{-(v-u)\mathcal L}T_0\right)Q_u^2
 =-\sum_i\operatorname{Tr}T\, [C_i,Q_u]^*[C_i,Q_u].
$$
此式在迹内对两因子同时求导，由 $\mathcal L(Q_u^2)-(\mathcal L Q_u)Q_u-Q_u\mathcal L Q_u=-\sum_i[C_i,Q_u]^*[C_i,Q_u]$ 得出。积分后至多 $C\sqrt v\|Q\|$。对 $Z_3$ 的导数直接由算符范数收缩控制。这给出所需的 Lipschitz 界。

在该支撑内，$\|D\|\le C_\theta$，且 $e^{-u\mathcal L}(D)\ge c_\theta I$ 对 $v\le u\le 2v$ 成立。声称
$$
 \mathcal M>0,\qquad \|\mathcal R(I)\|\le C_\theta .
\tag{10}
$$
对任一初始纯态 $T_0$，置 $T_u=e^{-u\mathcal M}T_0$，$\delta=1-\operatorname{Tr}T_{2v}$。有 $\delta=\int_0^{2v}\operatorname{Tr} D T_u\,du$，且
$$
 \|e^{-u\mathcal L}T_0-T_u\|_1\le
 \int_0^u \tfrac12\|DT_r+T_rD\|_1\,dr
 \le \sqrt{2v\,\|D\|\,\delta}\qquad(0\le u\le2v).
$$
第一步用保迹正映射的迹范数收缩，第二步用 $DT_r=D\sqrt{T_r}\sqrt{T_r}$。无终止时 $\int_v^{2v}\operatorname{Tr} D e^{-u\mathcal L}T_0\,du\ge v c_\theta$，代入上式给 $\delta\ge c_\theta'>0$。故 $e^{-2v\mathcal M}I\le(1-c_\theta')I$，分段积分级数即得 (10)，自伴半正定的 $\mathcal M$ 不可能有零模。

以上构造只对已有的相位好支作另一次截断，两支可取正余弦，未归一化动能平方增量 $O_\theta(1)$。坏质量指数小，好支的熵及归一化按[原来的选择](../relative/phase.md#好分支)处理。两个 $Z$ 的额外截断均不改变中心作用平凡及总电荷分布的上界。
