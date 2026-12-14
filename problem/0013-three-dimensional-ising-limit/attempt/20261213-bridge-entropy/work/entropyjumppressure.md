# 短端低场的无限体积压力及球面似然的面积律

## 1　结论

沿用[局部作用 (1)–(7)](entropyjumpaction.md)的全部候选条件，包括实际切线非固定且局部伸缩信息有限。$Q=\mu_0$ 是选好磁单位的短端固定律，$1< k_a\le h<3/2$ 是有限初级表的能量。记 $\lambda_a(r)=c_a r^{3-k_a}/(3-k_a)$，$A_{r,D}=\sum_a\lambda_a(r)\mathcal O_a(\mathbf1_D)$。本稿给出两种指数积分估计，以及真实场与截断倾斜的边界代价，均为纸面候选。$K\ge1$ 任意固定。

在任意半径 $R\ge1$ 的球上有
$$
 \boxed{\quad \log E_Q e^{A_{r,B_R}}
        =-\tfrac13 c_0 r^3 |B_R|+O_K(R^2),\qquad 0\le r\le K .\quad}    \tag{1}
$$
这里 $-c_0>0$，由[体积相对熵 (2)](entropyjumpvolume.md)。对任意实有界源 $|f_a|\le M$，其合并支撑用 $N$ 个单位立方覆盖，有
$$
 \boxed{\qquad
       0\le\log E_Q\exp\left(\sum_a\mathcal O_a(f_a)\right)\le C_M N .
       \qquad}                                                       \tag{2}
$$
这些任意源只给上盖，(1) 中给出确切体积系数的源有限制。

在球面资料 $\mathcal S_R$ 上，两份实际律的双向对数似然有
$$
 \boxed{\quad
 \log E_{\mu_q}\exp\left(b
 \left|\log\frac{d\mu_q|_{\mathcal S_R}}{d\mu_r|_{\mathcal S_R}}\right|\right)
              \le C_{K,b} R^2,\qquad 0\le q,r\le K,\quad b>0 .
 \quad}                                                              \tag{3}
$$
再用[单面重建][single]及[固定缓冲赔率](whole.md)等输入，固定 $q\ne r$ 时球面相对熵有正的同阶下界。球内整体比较时的三维主项全来自显式作用，剩余项也有 (3) 型的指数控制。

## 2　估计任意实源

用[局部作用第 2 节](entropyjumpaction.md)的半径 $l$ 初级态预测，首项 $l=1$ 积分的绝对值至多 $C M N$。后续二幂相邻差按[有限信息 (3)](entropyjumpdensity.md)同样的分色，对第 $a$ 个场的每一档只有 $O(N l^{-3})$ 个小立方，次高斯范数至多 $C M\sqrt N\,l^{3/2-k_a}$。累加得到小尺度部分次高斯范数 $C M\sqrt N$。各次高斯余项均为中心化。取指数期望得 (2)，下界因初级场在 $Q$ 下中心化。

## 3　球面代价由贴壁一层控制

在 $B_R$ 内记 $L_{u,R}=d\mu_u/dQ$。用[局部作用 (5)–(7)](entropyjumpaction.md)的二次分数和球外预测
$$
  V_{u,R}=\partial_{\log u}\log L_{u,R}
      =T_u(\mathbf1_{B_R})+W_{u,R},\qquad
  V^\partial_{u,R}=E_{\mu_u}[V_{u,R}\mid\mathcal S_R].
$$
$W_{u,R}$ 及 $V^\partial_{u,R}$ 均为球面可测。$u>0$，记 $A=uR$，
$$
 d(A)=
 \begin{cases}
 A^2&A\ge1,\\
 A^\nu&A<1 ,
 \end{cases}
 \qquad
 g(A)=
 \begin{cases}
 A&A\ge1,\\
 A^{3-h}&A<1 ,
 \end{cases}
 \qquad 1<\nu<\min(3-h,d_-).
$$
$d_-$ 为偶传递下指数。对 $H_u=W_{u,R}$ 或 $V^\partial_{u,R}$，均有
$$
      \mu_u\{|H_u|>C(d(A)+v g(A))\}\le 2e^{-v^2}\quad(v\ge0).          \tag{4}
$$

确实换回 $\mu_1$ 和半径 $A$。$W$ 是球外迹积分的球面预测，$V^\partial$ 再加球内迹积分的球面预测。当 $A\ge1$，到球面的距离 $s\in[1,A]$ 的各点，先投到其自身半径 $s/2$ 的球面，给定原球面再投不改配对，故上确界至多 $C s^{-3}$。这里用[有限信息第 2 节](entropyjumpdensity.md)的预测。体积积分至多 $C A^2$。$s>A$ 的外端按二幂环求和，上盖是 $C(A/s)^{d_-} w(cs)$ 每档，$w$ 为迹的无量纲预测上盖，总和 $O(1)$。与 $A$ 同阶的少数档用普通定距预测即可。贴壁距离 $s<1$ 的部分先不取球面预测，直接对迹积分。其支撑能以 $O(A^2)$ 个单位立方覆盖，按第 2 节同一分色法，常尺度首项有确定性 $O(A^2)$ 上盖，后续项合计次高斯范数 $O(A)$，此处用实际迹在小尺度的 $C l^{-h}$ 预测。再投到球面不增两类上盖。若 $A<1$，用距离 $A$ 代替上面分割点 $1$，近部按[有限信息 (4)](entropyjumpdensity.md)给次高斯范数 $O(A^{3-h})$，远部用 $w(cs)\lesssim\min(1,s^{3-h})$ 求和为 $O(A^\nu)$。这就证明了 (4)。

对任一球面事件 $E$，记 $p(u)=\mu_u(E)$。在整个 $[0,K]$ 上零集相同，因为已知每个固定球的局部等价。对非零事件，由局部作用稿的绝对连续路径，有
$$
  |\partial_{\log u}\log p(u)|\le
      C\left(d(uR)+g(uR)\sqrt{\log(e/p(u))}\right)
$$
几乎处处成立，用 (4) 在事件上取条件均值。$p$ 连续至零，故 $M=\max_{[0,K]}\sqrt{\log(e/p)}$ 有限。两系数对 $du/u$ 积到 $K$ 分别至多 $C_K R^2,C_K R$。从任一 $q$ 积到最大点得
$M^2\le\log(e/p(q))+C_K R^2+C_K R M$。解二次式，故
$$
  \left|\sqrt{\log(e/\mu_q(E))}-\sqrt{\log(e/\mu_r(E))}\right|
                                               \le C_K R .          \tag{5}
$$
对球面似然的正对数超过 $z$ 的事件 $E$ 有 $\mu_r(E)\le e^{-z}\mu_q(E)$，故 $z\le C_K R^2+C_K R\sqrt{\log(e/\mu_q(E))}$。负尾换律，原律概率更小。积分得 (3)。

## 4　完整球的密度及压力

由 (4) 和 (5)，对 $p\ge1$，
$$
 \|W_{u,R}\|_{L^p(\mu_q)}
        \le C_K\left(d(uR)+g(uR)(R+\sqrt p)\right).
$$
实际用 (4) 时把 $v$ 取作足够大的 $C_K R$ 加上尾参数，再用 (5) 减去 $C_K R$ 即可。把此式对 $du/u$ 积分，得到
$$
 \begin{aligned}
  \log L_{r,R}
    &= \tfrac13 c_0 r^3 |B_R|+A_{r,B_R}+H_{r,R},\\
  H_{r,R}&=\int_0^r W_{u,R}\,\frac{du}u,\qquad
   \|H_{r,R}\|_{L^p(\mu_q)}\le C_K(R^2+R\sqrt p),\\
       \log E_{\mu_q}e^{b|H_{r,R}|}&\le C_{K,b}R^2
                                   \qquad(b>0).
 \end{aligned}                                                       \tag{6}
$$
路径取同[局部作用 (7)](entropyjumpaction.md)的可测版本。末式由矩上盖取 $p=v^2$ 先得 $C_K(R^2+Rv)$ 处尾概率至多 $e^{-v^2}$，$v\ge1$。式 (6) 同时给出[体积相对熵 (1)](entropyjumpvolume.md)中面积余项的另一个证明，可直接在 $\mu_q$ 下取两份对数密度的差的期望，无需该稿第 2–3 节的局部格壳逼近。

现在
$$
      \log E_Q e^{A_{r,B_R}}
        =-\tfrac13 c_0 r^3 |B_R|+\log E_{\mu_r} e^{-H_{r,R}} .
$$
最后一项由 (6) 从上控制，由 Jensen 从下控制，给 (1)。特别令 $\nu_{r,R}$ 为以 $e^{A_{r,B_R}}$ 对 $Q$ 作归一化倾斜的球内律，则 $\log(d\nu_{r,R}/d\mu_r)$ 全部可在球面上读取。其绝对值在 $\mu_r$ 及 $\nu_{r,R}$ 下的固定阶指数矩都至多 $\exp(C_{K,b} R^2)$，第二份以第一份换律即可。这里给的是整球所有精度的估计。

## 5　球面下界

这一节额外用[单面重建][single]的候选及其输入。固定 $q\ne r$，二者的整份磁律不同，由[体积相对熵 (2)](entropyjumpvolume.md)。故有一个固定大小的平面片及一个以该片光滑窗构成的有界连续磁柱 $F$，$|F|\le1$，两律期望差 $\delta>0$。把片沿法向投到大球面，窗按投影坐标积，期望差仍至少 $\delta/2$。确实图面趋于平面，在同一律下两窗差的二次矩由分离二点连续及 $C|x-y|^{-2\beta}$ 局部上盖趋零，$\beta<1$，用平面参数距离。球面移动、旋转不改估计。

取固定足够大的间距 $D$，放置 $\gtrsim_D R^2$ 份分离副本。按[固定缓冲赔率](whole.md)，每一份给定前面全部资料后的期望与无条件期望最多差 $C_F D^{-\alpha}$，在两律下各自成立。选 $D$ 使之小于 $\delta/8$。因球面边际等价，可同时比较每份给定相同历史的条件期望，差至少 $\delta/4$。逐份用 Pinsker 及链式法则，得到球面相对熵对足够大的 $R$ 至少 $c_{q,r}R^2$。反向同理。

这些结论说明在可积分支上，真实流动已有严格的无噪声面积和体积费用。尚未得到同一临界格模型沿不同尺度的费用总和上盖。

[single]: ../../20261211-tangent-uniqueness/fk/single.md
