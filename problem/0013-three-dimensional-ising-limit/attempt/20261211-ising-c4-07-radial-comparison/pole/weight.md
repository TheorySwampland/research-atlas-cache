# 能量截断保留四分之五以上的位置权

ising-07，Lacia。固定题定原格模型的任一实际磁切线。采用 t16y [标记热核交换子 (1)–(5)][spread]、t16v [点距离 (2)][prop]、[位置乘子 (3)][axis]、[径向比较 (3) 及后两段][radial]、05 [平方标定 (1)、(8)][square]和各自上游。这里要控制经任意**固定形状**物理能带截断后的低水平动量和角宽，输入由一枚有界欧氏小球读数给出。

## 标记空间

写 $K$ 为标记生成元，$S_u=e^{-uK}$，$w(y)=(1+|y|^2)^{1/2}$，$\mathfrak h(H)=\|\sqrt K H\|^2$，$\mathcal N(H)^2=\|H\|^2+\mathfrak h(H)$。取严格壁臂指数 $1<p_*<3/2$，$\tau=1-2p_*/3<1/3$。以下选定
$$
                 5/4<d<4/3< 2-2\tau .
$$
对每个 $g\in C_c^\infty(\mathbb R)$ 有
$$
             \boxed{\quad \|w^d g(S_1)G\|
                     \le C_g\|w^d G\| . \quad}                     \tag{1}
$$
常数只花 $g$ 的固定有限阶 Schwartz 半范数，切线一致。

先有 $0<u\le1$ 时
$$
            \mathcal N(w S_u G)\le C u^{-1/2}\|wG\| .             \tag{2}
$$
确实[点距离 (2)][prop]给 $\|w S_u G\|+u\|w K S_u G\|\le C\|wG\|$。按[径向比较 (3)][radial]后面的跳型恒等式，对 $w_N=(1+\min(|y|,N)^2)^{1/2}$ 有
$$
 \mathfrak h(w_N v)\le C\left(
      |\langle w_N v,w_N K v\rangle|+\|w_N v\|^2\right).
$$
该处的吸收只用全标记型的比值估计及乘法，适用于 $v\in\operatorname{Dom} K$，无需是梯度。取 $v=S_uG$ 后下半连续即得 (2)。

令 $f=\min(w^d,n)$。证明
$$
                  \|[f,S_1]G\|\le C\|wG\|                        \tag{3}
$$
一致于 $n$。对 $F_{1-u}=S_{1-u}F$ 和 $G_u=S_uG$ 如[交换子 (5)][spread]微分 $\langle F_{1-u},f G_u\rangle$。暂记 $B=F_{1-u}$，$H=wG_u$。须以 $C\mathcal N(B)\mathcal N(H)$ 上盖跳项。距离至多一时，用
$$
 \bar B_y(G_u)_z-\bar B_z(G_u)_y
   =(\bar B_yH_z-\bar B_zH_y)/w_z
            +\bar B_z H_y(1/w_z-1/w_y).
$$
此处 $|f_y-f_z|\le C w_z^{d-1}|y-z|$。第一项按同稿 (5) 的近段用跳差与平方跳率各作一次 Cauchy。第二项多出 $|y-z|$，直接用同一平方跳率和 Cauchy。均给所需上盖，因相邻 $w_y,w_z$ 同阶且 $d<2$。

对二幂 $R\ge1$ 的距离 $[R,2R)$，利用对称性只需估 $|B_z H_y|\, |f_y-f_z|/w_y$。在 $w_y\ge R$ 时比值不超过 $C R^{d-1}$，由交换子 (2) 付 $C R^{d-2+\tau}$ 倍。在 $1\le w_y<R$ 上按 $w_y\asymp l$ 作二幂分割。比值不超过 $C R^d/l$。对 $l\ll R$ 用交换子 (3) 的单端限定版，对 $l\asymp R$ 用其 (2)，费用至多
$$
           C R^d l^{-1} R^{-1+\tau}(l/R)^{1-\tau}
                        = C R^{d-2+2\tau}l^{-\tau}.
$$
两重和有限，尖截断只置于绝对值核内。由 (2) 和谱演算，$\mathcal N(B)\mathcal N(H)$ 由 $C[u(1-u)]^{-1/2}\|F\|\,\|wG\|$ 支配。在内段积分后送至端点，得 (3)。

由[交换子 (1)][spread]对两个坐标及[实幂稿 (3)][cutoff]同一积分论证，
$$
       \|w e^{itS_1}G\|\le C(1+|t|)^{1/(1-\tau)}\|wG\| .
$$
因 $S_1$ 在一次权图有界，可先在该图展开指数。于是以 (3) 作 Duhamel 积分，在 $n\to\infty$ 得
$$
      \|w^d e^{itS_1}G\|
         \le \|w^dG\|+ C(1+|t|)^{1+1/(1-\tau)}\|wG\|.
$$
对 $g$ 反演即证 (1)。

## 物理能带及角宽

令 $A=D^*D$，$\mathbf P$ 为两维物理水平动量，$\mathcal R$ 为其整份转动的无穷小生成元。若
$$
       \sum_{z=z_0,\mathcal R z_0}
                    (\|z\|+\|w^d D z\|)\le B ,
$$
则 $z_1=l(A,\mathbf P)z_0$ 满足同一界，右侧改为 $C_l B$，其中 $l$ 支在固定紧盒且光滑，$C_l$ 只读有限阶导数。事实上 $D e^{-A}=S_1D$，$l$ 在该谱上可写作 $g(e^{-A},\mathbf P)$，$g$ 光滑紧支。对水平变量 Fourier 反演，水平平移使权至多多付 $C(1+|\mathbf x|)^d$，可由足够多次导数吸收。另加角导数的公式只多一项乘子的转动微分。若 $z_0$ 是固定半径、正高度离零有余量的有界欧氏插入及其水平转动导数，二者都以同区有界代表给出，假设左侧由代表的上确界控制。这是[平方标定 (8)][square]的 $C(1+|y|)^{-6}$ 密度界与总能量界，取 $2d<4$。有界代表只需对留缝外侧等效，因真面预测已经相同。若取水平导数同时转动整个小球，代表可用外部条件投影，转动导数在外部测试上识别。

写 $p=|\mathbf p|,\ \varphi=\arg\mathbf p$，$\widehat{D z_1}=F$，$\nabla_{\mathbf p} F=G$。对 $l_0\le1,\ H\ge1$ 有
$$
 \boxed{\quad
 \|\mathbf1_{p\le l_0}F\|_2\le C_l B l_0,\qquad
 \|e^{-cHp\varphi^2} G\|_2\le C_{l,c} B H^{-1/4} .\quad}           \tag{4}
$$
首项因 $w^{-d}\in L^2(\mathbb R^2)$。次项按 t16y [全角宽 (2)][cone]，在固定标架 $\int(1+p^{-1/2})\|G\|^2d^2\mathbf p\le C_l B^2$。具体地，真位置乘一次后尚有 $d-1>1/4$ 阶矩，故在动量的二维 Sobolev 嵌入给某个 $s>8/3$ 的 $L^s$ 范数，在单位盘用 Hölder 即可。$\mathcal R z_1$ 同界。在协变转动回去的标架上用圆周一次 Sobolev 得 $\sup_\varphi\int p^{1/2}\|G(p,\varphi)\|^2 dp\le C_l B^2$，以 $\int e^{-2cHp\varphi^2}d\varphi\le C_c(Hp)^{-1/2}$ 或逐半径的角上盖积分即得第二式。严格说，后一用法先逐 $p$ 在角上取上确界，$\int p^{1/2}\sup_\varphi\|G(p,\varphi)\|^2dp$ 仍由同一 Sobolev 证明上盖。

[spread]: ../../20261211-scale-rigidity/sphere/spread.md
[prop]: ../../20261211-tangent-uniqueness/harnack/rotation/propagation.md
[axis]: ../../20261211-tangent-uniqueness/harnack/rotation/axis.md
[radial]: ../../20261211-tangent-uniqueness/harnack/rotation/radial.md
[square]: ../../20261211-ising-c4-05/energy/square.md
[cutoff]: ../../20261211-scale-rigidity/sphere/cutoff.md
[cone]: ../../20261211-scale-rigidity/sphere/cone.md
