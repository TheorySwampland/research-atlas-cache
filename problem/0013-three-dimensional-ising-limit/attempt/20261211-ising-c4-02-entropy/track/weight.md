# 在真横向二次矩图上截断

Lacia，ising-max-02。用[纵窗 (1)–(5)](cut.md)、[平均 (1)–(5)](average.md)及其候选前提。记 $Z=(1+Q)^{1/2}$，$Q=H_{y^2}$ 为真实荷，$a$ 为法向能量。以下 $\chi$ 是固定光滑紧支平台，取值于 $[0,1]$。所有截断乘子都取实值。取
$$
    A=N^d,\qquad D=A^{3/4},\qquad 0<d<d_0/4 ,
$$
允许进一步取小。固定一个 $b$ 上界 $B$，$J_B=\mathbf1_{b\le B}$，$U_A=\chi(a/A)$，$p_A=U_A J_B$。令 $C_x$ 为平均稿的 $u$ 磨光型，$\widetilde C_x$ 为按纵窗稿 (3) 后另限 $|\Delta b|\le W^{-1/2}$、$|\Delta a|\le A^{7/8}$ 的光滑转移截断，取偶平台，仍自伴。记
$$
                       K_x=p_A\widetilde C_x p_A .
$$
允许 $\chi$ 在任意固定倍的区间上为一。$K_x$ 是有界算子，$\|K_x\|\le C_B$，来自纵窗稿 (2) 及卷积核一次范数。

## 结论

$K_x$ 及 $U_A$ 在 $\operatorname{Dom}Z$ 内保持图，有
$$
 \boxed{\qquad
   \|[Z,U_A]\|\le C A^{-1/2},\qquad
   \|[Z,K_x]\|\le C_B A^{-1/4}.
 \qquad}                                                            \tag{1}
$$
常数不读 $x$。没有把二次矩在超积里的弱极限与真实二次矩认同。

先以有界光滑的 $Z_l=\vartheta_l(Q)$ 正则化，$\vartheta_l(s)\to\sqrt{1+s}$，$\vartheta_l$ 在 $s\ge4l^2$ 为常数，$l\ge1$，$|\vartheta_l'|\le C/\sqrt{1+s}$。先证一致型界
$$
 |\langle v,[a,Z_l]w\rangle|
  \le C(\|\sqrt a v\|\|w\|+\|v\|\|\sqrt a w\|).                     \tag{2}
$$
由[速度等号](../review/local.md)的型演算，$\Gamma_a(Q)=2Q$，故 $\Gamma_a(Z_l)\le C$。可先用 $H_{y^2/(1+y^2/r^2)}$ 替代 $Q$。其梯度同有 $2$ 倍该荷的上盖，型估计在固定 $b$ 带成立。具体对 $e^{itZ_l}$ 的二次式以 $a\ge0$ 取判别式，极化得 (2)。在一阶型域内 $Z_l$ 保图，对有界近似可直接用 $e^{it Z_l}$ 及 Fourier 演算，或由恒等式
$$
   \|\sqrt a Z_l w\|^2
     =\operatorname{Re}\langle a w,Z_l^2 w\rangle+
                                      \langle w,\Gamma_a(Z_l)w\rangle
$$
先在算子域取极限，保图的有界性由相位公式。固定 $l$ 先用有界荷逼近时，可在 $\vartheta_l$ 减去最终常数后作一元 Fourier 演算，或仿照 t16w [真荷 (2)][true]用有界光滑平台的梯度上盖。$Z_l$ 与 $b$ 强对易，最后穷尽 $b$ 带即有 (2)。

由 (2)，跨 $a\asymp V\gg A$ 和 $a\le C A$ 两带有
$$
                 \|\mathbf1_{a\asymp V} Z_l \mathbf1_{a\le C A}\|
                               \le C' V^{-1/2}.                     \tag{3}
$$
对交换子求谱隙逆。在 $a\le C'A$ 同带用 Duhamel 及 (2) 得
$\|\mathbf1_{a\le C'A}[Z_l,e^{ita}]\mathbf1_{a\le C'A}\|\le C\sqrt A\,|t|$。求和及光滑 Fourier 演算即得 (1) 首式，对 $Z_l$ 一致。

## 未移位的真荷交换

在固定 $B$ 和 $a\le C A$ 两端，有
$$
             \|P_{C A,B}[Z_l,T_x] P_{C A,B}\|
                       \le C_B L^2/W .                              \tag{4}
$$
说明各槽的读法。先用 t16w 真荷稿的远剖面，$Q=Q_{\rm far}+H_{\rm near}$，$Q_{\rm far}$ 非负且所用剖面在 $g_L$ 支撑附近为零，$H_{\rm near}$ 的剖面模至多 $C L^2$。对于 $Q_{\rm far}$ 的光滑紧谱乘子，按该稿 (2) 后的原网论证与 $T_x$ 精确型交换，证法用纵窗稿 (1) 的 $3/7<1/2$，不需纵上端。再以完整 $Q$ 的有界近似 $H_{\rm near}+H_{d_R}$ 作计算，$d_R$ 同真荷稿，$|d_R'|^2\le C d_R$。可在构造 $H_{\rm near}$ 时用平方分割，亦使其导数平方至多自身常数倍。慢窗 (3) 给共轭时 $f_x(v)$ 换为 $f_x(v-t y^2)$。对 $|t|L^2\le W$，两端带上差至多 $C_B |t|L^2/W$，较大 $t$ 可用有限阶多项式乘该费用。确实在归一的 $(v/W,y/L)$ 上对差取有限阶导数，再分离为绝对可和张量窗。长段可分单位段，常数至多按 $1+|t|L^2/W$ 多项式增长。半线的纵尾先截后送远，其差为趋零的宽窗。

为使常数不依 $l$，在 $s\sim 2^j$ 上将 $\vartheta_l(s)$ 分成 $O(2^{j/2})$ 倍的统一光滑倍率窗，含首段，末端恒常部分可在 $s\ge 4l^2$ 用同一倍率的上行平台，常数项不计。取通常的平滑截平 $\vartheta_l(s)=l \vartheta(\sqrt{1+s}/l)$，$\vartheta$ 在零附近为恒等。各尺度的 Fourier 核一次绝对矩为 $O(2^{-j/2})$，更高矩更小，故可和。这样得到 (4)。撤 $R$ 时在两紧带夹取下，$Z_l$ 的近似有共同 $\sqrt a$ 图上盖，$T_x$ 的高槽由 (1) 可按二幂撤，故 (4) 保留。

## 加回时间和谱截断

在 $b\le B$、$a\le C A$ 的两槽将 $T_x$ 作 $\alpha_t$。算 $[Z_l,\alpha_t T_x]$，除 (4) 外，两项各有一份 $[Z_l,e^{ita}]$。以 $a\le C'A$ 为中间带，用 (2) 及纵窗稿 (2) 付 $C_B\sqrt A |t|$。在更高二幂带用 (3)，求和至 $N^\tau$ 的费用 $C_B A^{-1/2}$，其上用纵窗稿 (1) 及 $3/7<1/2$，费用仍至多 $C_B A^{-1/2}$。转移截断相当于再作两平移的卷积，$b$ 与 $Z_l$ 强对易，$a$ 平移参数的一次绝对矩为 $O(D^{-1}+A^{-7/8})$。因此连同两端 $p_A$ 的交换子，代价至多
$$
                 C_B\left(L^2/W+A^{-1/2}+\sqrt A/D\right).
$$
这里处理外层 $[Z_l,p_A]$ 时 $\widetilde C_x$ 另一端已经截带，转移有限，故只读固定倍带。同一结论也适用于在 $b$ 上改用固定平滑平台。最后对 $Z_l$ 取极限，由一致交换子界及闭性给 (1)。

[true]: ../../20261211-conformal-locality/horizon/true.md
