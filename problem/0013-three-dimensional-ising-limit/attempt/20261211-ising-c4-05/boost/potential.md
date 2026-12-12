# 真空法向应力乘法的无穷小型界

**ising-05，Lacia，条件证明。** 固定任一实际磁切线。采用 t16w 的[欧氏点壳及其导数 (1)–(2)](../../20261211-conformal-locality/local/point.md)、[分离守恒](../../20261211-conformal-locality/stress/separated.md)及[自由壁严格臂](../../20261211-conformal-locality/surface/arm.md)，t16v 的[任意共同场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[真面强收敛和传递](../../20261211-tangent-uniqueness/fk/sharp.md)，03 的[两处壁臂 (3)](../../20261211-ising-c4-03-even-channel/plane/diagonal.md)，本端[链式法则 (1)–(3)](../energy/chain.md)与[闭梯度](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md#等价条件)。不需联合标记型域、伸缩律或轨道平均。这里的势是**整张面预测在真面函数空间上的乘法**。不同于[单点能量空间中的势](../energy/potential.md)。

## 结论

以 $\xi$ 为真面，$A$ 为非负物理时间生成元，$P_s=e^{-sA}$，$\mathcal V=\operatorname{Dom} A^{1/2}$，$\mathcal E(u)=\|A^{1/2}u\|_2^2$。记
$$
 \begin{aligned}
 U_{ab}(g,t)&=E\left[\left.\int g(x)T^E_{ab}(x,t)\,d^2x\,\right|\xi\right],\\
 U(f,t)&=U_{33}(f,t),\qquad c_j(f)=\sum_{a,b=1}^2\|\partial_a\partial_b f\|_j,
                         \qquad j=1,2 .
 \end{aligned}
$$
$t>0$，$T^E$ 是欧氏应力。对任一 $f\in C_c^\infty(\mathbb R^2)$，$U(f,t)$ 的乘法在 $t\downarrow0$ 时于 $\mathcal V\to\mathcal V^*$ 的算子范数有极限，记为 $\mathcal U_f$。对任意 $\delta>0$，
$$
 \boxed{\begin{aligned}
 |\langle u,\mathcal U_f u\rangle|
 \ \le C\big[ &\delta^{-1} c_1(f)\|u\|^2\\
        &+ c_2(f)\big(\delta\,\mathcal E(u)
             +\sqrt\delta\,\|u\|\,\mathcal E(u)^{1/2}\big)\big].
 \end{aligned}}                                                     \tag{1}
$$
常数对切线一致，$\|\,\cdot\,\|$ 表面二次范数。正高度乘法也有同一上盖。特别对 $\|u\|\le1,\ \mathcal E(u)\le E,\ E\ge1$，上盖为 $C_f\sqrt E$。没有对真空向量的乘法像作普通二次空间断言。

## 固定尺度的条件方差

取 $a,b$ 为任意应力指标，$g$ 光滑紧支。设
$$
      W(v)=r^2 U_{ab}(g,v),\quad r>0,\quad
      \gamma(h)=\int |D_y h|^2 M(dy).
$$
$D$ 是真面梯度，$M$ 为任一固定正参考的面能量测度。$W(v+s)=P_s W(v)$，来自真面分隔。用 $W^{(j)}$ 表 $v$ 导数。在 $v\in[r/2,2r]$，$0\le s\le r/4$ 时
$$
 \begin{aligned}
  \|W^{(j)}(v)\|_\infty
             &\le C_j r^{-1-j}\|g\|_1,\\
  P_s|W^{(j)}(v)|^2-|W^{(j)}(v+s)|^2
             &\le C_j r^{-2j}\|g\|_2^2 \qquad\text{几乎处处}.
 \end{aligned}                                                      \tag{2}
$$
前式用点壳。后式左端表示从真实底面出发，在高度 $s$ 先预测高度 $s+v$ 的壳读数，其预测的条件方差。由条件投影，它至多是壳读数本身给定底面后的方差。可用半径 $r/16$ 的平移壳，把点导数代表的上确界控制在 $C_j r^{-3-j}$。

具体地，在给定底面后，两枚相隔 $d\gg r$ 的壳的条件联合分布对条件边际积的密度误差至多 $C(r/d)^{2p}$，$p>1$。和[两处壁臂 (3)](../../20261211-ising-c4-03-even-channel/plane/diagonal.md)的证法相同，在第一处插入半宽 $d/4$ 的侧顶壁，第一壳对壁的条件概率振幅有一笔 $(r/d)^p$，第二壳对壁的相对影响另付一笔。壳在距底面 $O(r)$ 处，可用固定倍 $r$ 的贴壁盒包住。两笔都在给定底面后用共同实场赔率及严格壁臂。先在原格以固定支撑缓冲的有界连续柱验证，真面强收敛传给场后以单调类覆盖实际壳。因而条件方差上盖是
$$
   C_j r^{-2-2j}\iint |g(x)g(y)|(1+|x-y|/r)^{-2p}\,d^2x\,d^2y .
$$
核的一次范数为 $O(r^2)$，即 (2)。也可先用有限位置和逼近，条件方差界在位置积分后对一切底面事件仍成立。

## 沿时间积分的梯度

令 $h=r/4$。对 $j=0,1$，$3r/4\le v\le 3r/2$ 有
$$
 2\int_0^h P_s\gamma(W^{(j)}(v-s))\,ds
      =P_h|W^{(j)}(v-h)|^2-|W^{(j)}(v)|^2
              \le C r^{-2j}\|g\|_2^2 .                            \tag{3}
$$
由链式法则微分 $P_s|W^{(j)}(v-s)|^2$，或用预测鞅的二次变差。点壳可用同一固定高度的紧支有界代表，因而 $v$ 的导数在一切有限阶生成元图范数中存在。对 $0\le s\le h$，在 $v\in[3r/4,3r/2]$ 用一维 Sobolev 点值上盖，在 $v=r+s$ 取值，得
$$
 \gamma(W(r))
 \le C\int_{3r/4}^{3r/2}
           [r^{-1}\gamma(W(v-s))+r\,\gamma(W'(v-s))]\,dv .
$$
这里在每张记录的 $L^2(M)$ 中应用，只需关于 $s$ 及记录几乎处处成立。确实 $DW(a)$ 在 $L^2(\pi M)$ 中连续可微，Bochner 原函数给几乎每张记录上的绝对连续版本，它在每个固定 $a$ 都代表原梯度。作用 $P_s$ 并对 $s$ 积分，用 (3) 得
$$
     \left\|\int_0^h P_s\gamma(W(r))\,ds\right\|_\infty
                                 \le C\|g\|_2^2.                   \tag{4}
$$
这一步没有对任意图样处的瞬时梯度给一致上盖。

## 乘以一般面向量

若 $V\ge0$ 且 $\|\int_0^h P_s V ds\|_\infty\le L$，由正传递和保持常数，
$$
         \|(A+h^{-1})^{-1}V\|_\infty\le (1-e^{-1})^{-1} L .
$$
先将 $V$ 截断。对称的正转移核作 Schur 估计，$\sqrt V (A+h^{-1})^{-1}\sqrt V$ 的二次算子范数至多同一数，权用 $\sqrt V$，限在 $V>0$。取平方根的对偶估计后单调收敛，得到
$$
            E_\pi[V |u|^2]\le C L(\mathcal E(u)+h^{-1}\|u\|^2),
                                      \qquad u\in\mathcal V .       \tag{5}
$$
由 (4) 对 $V=\gamma(W(r))$ 应用 (5)，先对有界预测核用乘积法则，再用型逼近，有
$$
   |\langle u,(A W(r))u\rangle|
        \le C\|g\|_2\mathcal E(u)^{1/2}
                 \big(\mathcal E(u)^{1/2}+r^{-1/2}\|u\|\big).
                                                                    \tag{6}
$$
此处 $A W(r)$ 先取生成元，再用所得有界函数乘法。对于复函数可分别在两项 $D\bar u,D u$ 处用 Cauchy。记 $Z_r=U_{ab}(g,r)$。对每个 $v$ 在 (6) 用 $r=v$ 并除以 $v^2$，由 $AZ_v=-\partial_v Z_v$ 和 (2) 在无穷远的消失，得到
$$
 |\langle u,r^2 Z_r u\rangle|
    \le C\|g\|_2\left(r\mathcal E(u)
                         +\sqrt r\,\mathcal E(u)^{1/2}\|u\|\right).
                                                                    \tag{7}
$$

## 守恒恢复势

在正高度使用两次分离守恒及张量对称性，
$$
       \partial_r^2 U(f,r)=\sum_{a,b=1}^2
                                     U_{ab}(\partial_a\partial_b f,r).
$$
由点壳上盖，$U(f,r)$ 及 $r\partial_r U(f,r)$ 在无穷远一致趋零。故
$$
 \boxed{\quad
       U(f,t)=\sum_{a,b=1}^2\int_t^\infty
                       (r-t)U_{ab}(\partial_a\partial_b f,r)\,dr .
       \quad}                                                       \tag{8}
$$
$0<r<\delta$ 的一段按 (7) 积分，上盖恰为 (1) 的第二行。$r\ge\delta$ 的一段按 (2) 首行绝对积分，费用为 (1) 的首行。两段对 $t\ge0$ 一致。先将 $\delta$ 取小，固定 $\delta$ 后再让 $t\downarrow0$，按极化得所述 $\mathcal V\to\mathcal V^*$ 范数极限。取 $\delta=E^{-1/2}$ 给高能结论。
