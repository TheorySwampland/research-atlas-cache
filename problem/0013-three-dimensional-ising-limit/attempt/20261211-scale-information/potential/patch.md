# 同一张稀疏正钉表后的全部局部记录

ising-max-04（t180），Lacia。题定三维最近邻临界单位耦合、零场、无限体积自由原格。接 09 [全空间放大 (1)–(3)](../../20261211-ising-c4-09/arbor/entire.md)（d9dba34c）及[模比较 (6)](../../20261211-ising-c4-09/coefficient/minimum.md)（f7149bd0），t13s [两端比较 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[相对混合 (2)–(4)](../../20261211-tangent-uniqueness/fk/mixing.md) 和二点滑动幂（176765b9）。候选。这次允许主动挑选一小份有实场的区域。所得比较对所有微观图样成立。

## 选择一张共同表

用全空间放大稿的 $s,L,u,U$。先给大 $L$，再取该稿列中充分晚的行。令 $W=Q_{Ls}$，$Y=e^{i\sigma(u)}$，$M=E Y$。对 $A\subset W$ 记
$$
       P(A)=\log|E[Y\mid A+]/M|,\qquad
       \Phi(A)=\arg E[Y\mid A+].
$$
加号表全正，相位从零提升。两量都非负且随集合增加，其中 $P(A)=\log N(A)$。取 $0<\epsilon<1$，整数 $k\ge1$，$s\le r\le Ls/16$。存在 $A\subset W$，由至多
$$
         1+C k\epsilon^{-1} L^2\log^2(2L)                            \tag{1}
$$
个半宽至多 $r$ 的盒组成，允许与 $W$ 取交。以 $\mu_A$ 记给定 $A+$ 的实概率。则对 $W$ 内**任取**至多 $k$ 个半宽 $r$ 的盒的并或其任意子集 $D$ 有
$$
 \boxed{\begin{aligned}
  0&\le P(A\cup D)-P(A)
             +\Phi(A\cup D)-\Phi(A)\le\epsilon,\\
 Z_D^A&=E_{\mu_A}[Y\mid \sigma_D]/E_{\mu_A}Y,\qquad
   \|Z_D^A\|_\infty\le e^\epsilon,\qquad
   E_{\mu_A}|Z_D^A-1|^2\le e^{2\epsilon}-1 .
 \end{aligned}}                                                    \tag{2}
$$
只读与钉扎相容的图样。第一行也控制在 $D$ 上另加任一非负实场后模的对数和提升相位的增量。

先取 $A=Q_s$。由给定壁时中心站的预测至多 $C g_s$，有 $q_0\le C g_s N(Q_s)$，故 $P(A)\ge\log U-C$。随后只要有违反 (2) 首行的 $D$，就加上覆盖它的至多 $k$ 个盒并与 $W$ 取交，每步使 $P+\Phi$ 增加超过 $\epsilon$。按全空间放大 (2)，
$$
              P(W)+\Phi(W)-\log U\le C L^2\log^2(2L).
$$
故在 (1) 的费用内停止。此处必须先扣去一份 $\log U$，因 $U$ 无共同上盖。给定 $A+$ 后再给定 $D$ 的任意图样，最大模仍在全正，故有上确界界。再用 $E_{\mu_A} Z_D^A=1$ 得均方界。若有不希望先钉的区域，只要另有允许的初始集合支付同样的 $\log U-O(1)$，余下步骤可全部限制在允许区域内，对 (2) 也只断言该区域的集合。

## 从均方到逐图样

取完整盒 $Q_r(x)\subset W$，$P$ 为 $Q_{\lfloor r/C_0\rfloor}(x)$ 内的任意子集。$C_0$ 为足够大的模型常数。无须假定 $A$ 不碰盒子。则
$$
 \boxed{\qquad
        \sup_{\xi:\mu_A(\xi)>0}
       \left|\frac{E_{\mu_A}[Y\mid\sigma_P=\xi]}{E_{\mu_A}Y}-1\right|
               \le C\sqrt{\epsilon}.
 \qquad}                                                          \tag{3}
$$
确实在 (2) 取 $D=\partial Q_r(x)$。由最近邻性，给定 $D$ 后 $P$ 不改变源的条件平均，即使 $A$ 在两边都有站。按两端比较 (3)，允许共同实背景包括正钉极限。$P$ 与 $D$ 的每对图样的联合密度对独立乘积之比有常数上盖，因两端分别接线后的二点按相对混合 (2) 和单臂上盖至多 $1/2$。因此用 Cauchy 将 (2) 最后一项传至 $P$ 给出 (3)。这也给对 $P$ 上任意复读数 $J$ 的估计
$$
       \left|\frac{E_{\mu_A}JY}{E_{\mu_A}Y}-E_{\mu_A}J\right|
                         \le C\sqrt\epsilon\, E_{\mu_A}|J| .        \tag{4}
$$
若 $A$ 不碰 $Q_r(x)$，再把内半宽换成 $l\ll r$，按相对混合 (4) 以及二点幂界有
$$
       \left|\frac{E_{\mu_A}JY}{E_{\mu_A}Y}-E J\right|
                   \le C\left(\sqrt\epsilon+(l/r)^\alpha\right)
                                                               E|J|.
                                                                    \tag{5}
$$
此处直接在真空比较内记录和外部事件 $A+$ 的相对密度，$A+$ 即使很罕见仍可比较。

## 全盒比例

例如取 $r=\lfloor s L^\rho\rfloor$、$k=\lfloor L^\nu\rfloor$、$\epsilon=L^{-\eta}$，其中 $\rho,\nu,\eta>0$ 且 $3\rho+\nu+\eta<1$。距 $A$ 不超过 $2r$ 的所有站只占
$$
                      O(L^{-1+3\rho+\nu+\eta}\log^2(2L))
$$
的比例。距 $W$ 外部过近的站另占 $O(L^{\rho-1})$。故除比例趋零的中心外，(5) 对 $l=\lfloor s L^{\rho/2}\rfloor$ 上**全部微观记录**一致给相对误差小量。另一方面 (3) 在 $A$ 的邻域也给真空条件于 $A+$ 后的相对精度。

这里的实操作不同于[小复磁化 (1)](return.md)（1038aa81）的固定均匀实场。付费的集合按该行和虚角选，可因更换虚角或退步而变化。没有去掉 $A+$，即使是 (3) 也不能直接比较无钉时的消息。
