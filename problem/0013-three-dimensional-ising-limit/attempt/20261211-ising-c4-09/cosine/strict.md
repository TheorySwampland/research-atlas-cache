# 实际切线上的严格差窗比较与任意双首根正配对

采用[一般余弦锥](cone.md)、[差窗模比较](difference.md)、[t13s 严格 Rayleigh 稿][ray] 的有限图估计 (2) 和删根公式 (10)、[单根碰小盒界 (4)][hit]、[接线磁化界 (3)][pin]、[内点 Harnack][local]、[全尺度滑动幂][power]、[热混合 (2)–(3)][mix] 以及 [t13w 二次插入严格性 (4)][mark]。以下均为这些输入下的候选推导，未独立复核上游。

## 定理

$X$ 为题定三维最近邻单位耦合、精确临界零场自由态的任一实际磁切线。下文
$$
 M(w)=E e^{\mathrm i X(w)},\quad
 R_w(p,q)=DM(w)[p]DM(w)[q]-M(w)D^2 M(w)[p,q].
$$
取非负非零光滑紧支窗 $x,y$，各在首根前或恰在第一正根，允许支撑不交。则

$$
 \boxed{\begin{aligned}
     M(x-y)&>|M(x+y)|,\\
     \operatorname{Cov}(\cos X(x),\cos X(y))&>0,\\
     E[\sin X(x)\sin X(y)]&>0 .
 \end{aligned}}                                                    \tag{1}
$$

重要中间结论是 $L=R_{x-y}-R_{x+y}$ 逐项严格正。在任意给定的分离紧集 $P,Q$ 上，存在 $c>0$，使非负光滑窗 $p,q$ 分别支在 $P,Q$ 时有

$$
                 L(p,q)\ge c\int p\int q .                         \tag{2}
$$

(2) 不声称 $L$ 半正定。若 (1) 第一行取等，由实背景的模比较会得到半正定，正是下文排除的情形。

## 删根后的差

先在有限自由图 $G$ 计算，$a,b$ 为站。按 [Rayleigh 稿 (10)][ray]，$\mu_{ab}$ 为 $ab,\varnothing$ 双流的带端完整分量 $K$ 的律乘二点 $G_G(a,b)$。令 $D=G-K$，沿用全图两枚站窗，删站直接丢弃。则
$$
 L(e_a,e_b)=\int\left[M_D(x-y)^2-M_D(x+y)^2\right]d\mu_{ab}
            =4\int C_D S_D\,d\mu_{ab} ,                            \tag{3}
$$
其中 $U=\sigma_D(x), V=\sigma_D(y)$，$C_D=E_D[\cos U\cos V]$，$S_D=E_D[\sin U\sin V]$。因删站保持首根前范围，[有限图余弦锥](cone.md) 给 $C_D,S_D\ge0$。

若 $E_D(U^2+V^2)\le1/2$，则 $C_D\ge 1-E_D(U^2+V^2)/2\ge3/4$，并有
$$
 S_D\ge E_D UV-\tfrac16 E_D[U^3V+UV^3]
       \ge \left(1-\tfrac12 E_D(U^2+V^2)\right) E_D UV.              \tag{4}
$$
第一步对 $UV-\sin U\sin V$ 的期望分两项作比较。若 $|f'|\le F'$ 且 $|g'|\le G'$，则 $F\pm f,G\pm g$ 非减，分别用 FKG 并相加即得 $|\operatorname{Cov}(f(U),g(V))|\le\operatorname{Cov}(F(U),G(V))$。对 $u-\sin u$ 用 $F(u)=u^3/6$，对 $\sin u$ 用 $F(u)=u$，所有函数奇故均值为零。第二步用零场 Wick 上界及非负窗。

## 在删根外保留一条细管

按 [Rayleigh 稿][ray] 的格宽 $R$ 和定标记号，$q_R$ 是全格轴距 $R$ 的二点，$g_R=\sqrt{q_R}$。两枚格窗按各自连续窗采样乘 $A_R^{-1}\asymp R^{-3}/g_R$，切线再换固定单位只改变常数。若目标窗在首根，先同时乘 $s\in[1/2,1)$，使沿取切线的列充分晚时有限宿主在各自首根前。以下常数与 $s$ 无关。

选 [Rayleigh 稿 (2)][ray] 的正包络支配两窗之和，取其中方差门槛 $1/2$。由 GKS，删图上两份方差之和不超过包络方差。于是对 $a/R\in P,b/R\in Q$，总质量至少 $c_0 q_R$ 的记录满足 (4) 的条件。

为每组端点选两枚互离的小球，分别落在 $x,y$ 正区，再选一条连接球心的有限折线，整条线与 $a/R,b/R$ 保持正距。正区开且非空，故可避开这两个点。端点稍变时原选择仍有效，按 $P\times Q$ 的紧性只须有限套，长度、间距、正平台及下述常数可统一。把线的 $\delta R$ 邻域用 $O(\delta^{-1})$ 枚半径 $O(\delta R)$ 的格盒覆盖。对每枚格盒 $W$，由 [单根命中界 (4)][hit]、[小盒磁化 (3)][pin] 和 [滑动幂][power]，
$$
   \mu_{ab}(K\cap W\ne\varnothing)
        \le m_W(a)m_W(b)
        \le C q_R^2/q_{\delta R}
        \le C q_R\delta^{2\alpha},\qquad \alpha>1/2 .                \tag{5}
$$
这里先定 $\delta$ 再增大格宽，小盒臂在全部尺度适用。合计至多 $Cq_R\delta^{2\alpha-1}$，故可选固定 $\delta$ 使其中至多损失 $c_0q_R/2$。无需假设小方差与避管独立。

在剩下的记录上 $D$ 包含整个管。取管端的更小正平台球，各有 $\asymp R^3$ 站。两端任意点间删图二点至少 $c_\delta q_R$，由 [内点 Harnack][local] 沿管内固定盒链，正如 [Rayleigh 稿 (7)][ray] 的管内下盖。故 $E_D UV\ge c'_\delta>0$。代入 (3)–(4) 即得 $L(e_a,e_b)\ge c q_R$。按非负窗权求和，先自由耗尽再取切线，最后 $s\uparrow1$，由矩收敛得 (2)。

## 磨光点平方的中心化配对一致趋零

取 $p_{z,l}$ 为中心 $z$、半径 $l$ 的光滑非负概率窗，由同一模板平移缩放。对任一固定实光滑紧支 $w$，
$$
 \sup_z\left|\operatorname{Cov}(X(p_{z,l})^2,\cos X(w))\right|\longrightarrow0 .
                                                                    \tag{6}
$$
下面给出逐中心证明。记 $g(d)^2$ 为切线距离 $d$ 的二点，$g(d)\le C d^{-\beta}$ 对 $d\le1$ 成立，$\beta<3/4$。有 $E X(p_{z,l})^2\le C g(l)^2$。若 $H$ 只读距 $z$ 至少 $d$ 的场且 $d\ge C_0 l$，则由 [热混合 (2)–(3)][mix]，
$$
 |\operatorname{Cov}(X(p_{z,l})^2,H)|
           \le C (l/d)^\eta g(d)^2 E|H| .
$$
此处对固定 $l,d$ 在原格应用后传极限，$g(l)^2$ 被原格二点比消去，常数与 $l,d,z$ 无关。只需对光滑窗的有界柱函数使用。可减小 $\eta>0$ 使 $\eta<3-3\beta$。

对余弦的源 $w$ 先删去半径一球附近的部分，再按二幂尺度 $d\downarrow C_0 l$ 逐层补回，用径向光滑截断。每一步两读数之差只读距中心至少 $d$ 的资料，且一次范数由 Lipschitz 和二点行和上盖为 $C d^3 g(d)$，因为源差支在半径 $O(d)$ 的球且振幅有界。初始部分费用 $O(l^\eta)$，各步合计费用
$$
 C l^\eta\sum_d d^{3-\eta}g(d)^3\le C' l^\eta .
$$
最后半径 $O(l)$ 的尾用 Cauchy 和 Wick，上盖为 $C l^3 g(l)^3$。得到 (6)，对 $\cos X(x)\cos X(y)$ 及 $\sin X(x)\sin X(y)$ 也成立，因它们是两枚余弦的线性组合。

## 等号的矛盾

若 (1) 首行取等，由[任意实背景的差窗模比较](difference.md)，对任一有号实窗 $p$，
$$
  |E e^{tX(p)+\mathrm iX(x-y)}|^2
      - |E e^{tX(p)+\mathrm iX(x+y)}|^2
$$
在实 $t$ 上非负且在零处取零。其二次项恰为 $L(p,p)$，所以 $L$ 半正定。任选包含两窗支撑的固定紧盒再加一层缓冲，取固定外侧分离的非负光滑概率窗 $q$。由 (2) 和半正定性，
$$
             L(p_{z,l},p_{z,l})\ge c^2/L(q,q)>0                     \tag{7}
$$
对该盒内全部中心及小 $l$ 一致成立。分母若为零，Cauchy 已与 (2) 矛盾。

记 $C=E[\cos X(x)\cos X(y)]$，$S=E[\sin X(x)\sin X(y)]$。等号意味着 $CS=0$。两项都非负。若 $C=0$，取 $N=C$，否则取 $N=S$。必有 $x,y$ 都在首根。对余弦，若至少一枚在首根前，则 [重叠稿第一节](overlap.md) 已证严格协方差。对正弦，若 $x$ 在根前，则 $S(sx,y)/M(sx)$ 随 $s$ 非减，由[正弦导数配对](cone.md)。它在零点的导数为 $-DM(y)[x]>0$，根上由严格 Rayleigh 法向，根前由逐系数磁化与严格二点。因此 $S>0$。交换两端亦然。

两端都在根且 $N=0$ 时，$N(sx,y)/M(sx)$ 在 $s<1$ 非减且小正 $s$ 时严格正，余弦用[重叠稿](overlap.md)的二次项。由根简单，令 $s\uparrow1$ 得
$$
                        D_xN[x]<0,\qquad D_yN[y]<0 .                 \tag{8}
$$
用 $M(x-y)=C+S,M(x+y)=C-S$ 展开 $L$。因 $N=0$，由 (6) 得
$$
 L(p_{z,l},p_{z,l})
          =-4D_xN[p_{z,l}]D_yN[p_{z,l}]+o(1)                      \tag{9}
$$
对中心一致。具体在 $C=0$ 时两项一阶导数平方之差为 $-4D_x C[p]D_y C[p]$，其余项为 $2S E[X(p)^2\cos X(x)\cos X(y)]$；在 $S=0$ 时平方差为 $-4D_x S[p]D_y S[p]$，其余项为 $2C E[X(p)^2\sin X(x)\sin X(y)]$。

由 (7)–(9)，对每个充分小而固定的 $l$，两份点导数随中心连续，在整个连通盒中严格异号。一份恒正，一份恒负。但对中心分别用 $x(z),y(z)$ 作权积分，极限是 (8) 的两项，因为磨光卷积趋于原窗。两积分都必须为负，矛盾。这排除等号，再结合余弦单端严格性，完成 (1)。

没有得到尺度无关的正下界。特别当两窗处于相隔无界的尺度时，固定形状的严格性不控制扣去热方向后的余项。

[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[hit]: ../../20261211-tangent-uniqueness/scale/boundary.md
[pin]: ../../20261211-tangent-uniqueness/core/hit.md
[local]: ../../20261211-tangent-uniqueness/harnack/local.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[mix]: ../../20261211-tangent-uniqueness/thermal/even.md
[mark]: ../../20261211-scale-rigidity/zero/strict.md
