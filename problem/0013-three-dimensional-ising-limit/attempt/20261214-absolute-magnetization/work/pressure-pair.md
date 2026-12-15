# 窄高斯云的单步相关信号严格负

沿用[位置稿 (1)–(12)](pair.md)和[平滑稿 (1)–(4)](spread.md)的原格、无穷远磁荷 $q$、熵与点表。固定 $\mu=\sum_{i=1}^m w_i\delta_{z_i}$，$m\ge2$，各点互异，$w_i>0$，$\sum w_i=1$。记 $h=\mathcal H(w)$、$r=R\sqrt t$，$g_r^2=G(\lfloor r\rfloor e_1)$。本篇沿用所引两稿及[多团首项 (1)](cloud.md)的候选前提，尤其使用[有号首项 (2)](../../20261211-tangent-uniqueness/higher/signed.md)与多团稿所引的小偶部余量。

**结论。** 存在 $t_0>0,r_0<\infty$，使得在原格上同时有
$$
      \boxed{\quad
        -t H_R(\mu,t)\ \asymp_\mu\
        h-\Phi_R(\mu,t)\ \asymp_\mu\ g_R^2/g_r^2
                      \qquad(0<t\le t_0,\ R\sqrt t\ge r_0).
      \quad}                                                       \tag{1}
$$
因此 $0<t<bt\le t_0$，$R\sqrt t\ge r_0$ 时，
$$
          \Phi_R(\mu,t)-\Phi_R(\mu,bt)
               \asymp_\mu (1-1/b)\,[h-\Phi_R(\mu,bt)].              \tag{2}
$$
倍率 $b>1$ 可以任意接近一。由[位置稿 (9)–(11)](pair.md)传给任一实际切线，窄端也有 $-t H_X(\mu,t)\asymp_\mu h-\Phi_X(\mu,t)>0$ 和 (2)。以下估计对两个大参数一致，先取格距极限并非必要。

## 固定底半径，移动热宽

在时间 $t$ 附近取局部坐标 $u$，实际时间 $t e^u$，$|u|\le1$。$r=R\sqrt t$ 在此段内记作常数。令
$$
   v^i_k(u,a)=w_i r^{-3}\gamma_{e^u}((k-a-Rz_i)/r),\qquad
   Q_i(u,s,a)=g_r q\big((s/g_r)v^i(u,a)\big),\qquad
   d=g_R/g_r .
$$
$k$ 表示格站，$a\in[0,1)^3$。以 $Q_\Sigma$ 记对 $\sum_i v^i$ 作同样运算。由[位置稿 (12)](pair.md)，
$$
 \begin{aligned}
     D_R(u)&=h-\Phi_R(\mu,t e^u)
          =\int\!\int_0^\infty
                       \big[\textstyle\sum_i Q_i-Q_\Sigma\big]
                                      \frac{ds}{s^2}\,da,\\
     M_{ijk}(u)&=\int\!\int_0^\infty Q_i Q_j Q_k\,\frac{ds}{s^2}\,da .
 \end{aligned}                                                      \tag{3}
$$
允许 $i,j,k$ 重复。于 $s\le1$ 有 $Q_i\le C s$，$s\ge1$ 有 $Q_i\le C(1+\log s)^{3/4}$，与[平滑稿 (4) 后的截球估计](spread.md#窄云端)相同。$Q_\Sigma\le\sum_i Q_i$。这些上界也用于以下任意高斯截断。

## 多团三次首项全部同向

令 $x_i=\lfloor Rz_i\rfloor$，$G_{ij}=G(x_i-x_j)$，$U_{ijk}=-\partial_{x_i}\partial_{x_j}\partial_{x_k} q(0)$，偏导按站场取。对互异的下标有
$$
       G_{ij}\asymp_\mu g_R^2,\qquad
       0\le U_{ijk}\lesssim_\mu g_R^2 .
$$
分别用同题二点比较、GHS 及[多团首项 (1)](cloud.md)的系数上盖。这里不要求 $U_{ijk}$ 有下盖。存在 $\epsilon>0$ 使
$$
 \begin{aligned}
       D_R(u)&=d^2 B_R(u)+O_\mu(d^2 t^\epsilon),\\
       B_R(u)&=\sum_{i<j}\frac{G_{ij}}{g_R^2}
                      [M_{iij}(u)+M_{ijj}(u)]
                 +\sum_{i<j<k}\frac{U_{ijk}}{g_R^2}M_{ijk}(u).
 \end{aligned}                                                      \tag{4}
$$
特别地，第一项中有严格正的系数，第二项不会抵消第一项的正向变化。

证明时在每个 $x_i$ 附近截到半径 $l=Lr$，$L=2+|\log t|$，截断集与 $u$ 无关。略去的质量至多 $C e^{-a_0 L^2}$，$a_0>0$。因此 (3) 两式的误差至多 $C e^{-a_1 L^2}$，$a_1>0$。对 $D_R$ 用[位置稿 (12) 后的加回损失估计](pair.md#从离散点权出发的总和恒等式)。对 $M_{ijk}$，各 $Q_i$ 的变化至多 $C s e^{-a_0 L^2}$，先积到 $s=e^{a_0 L^2/2}$，再用 (3) 下方的强源上盖。这个截断误差估计适用于任意 $L\ge2$。

对截断表，按[多团稿 (1) 的条件期望分解](cloud.md#证明)，把各团均值一的指数权在外格面上的条件期望写为 $1+u_i+e_i$，其中 $u_i$ 奇，$e_i$ 偶且中心化。本段 $u_i$ 只指奇部。令 $b_i$ 为同一条件期望作用于 $\sigma_{x_i}$，$a_i=Q_i/g_r$，$w=\min(s,1)$，$\delta=L^{3/2}d w$。有
$$
 \begin{aligned}
         |a_i|g_R+\|u_i\|_\infty&\le C\delta,\qquad \ell(u_i)=a_i,\\
         \|u_i-a_i b_i\|_\infty&\le C\delta(l/R)^\eta,\qquad
         \|e_i\|_\infty\le C\delta^2(l/R)^\eta .
 \end{aligned}
$$
单团指数权奇部的一范数为 $O(w)$，弱源用截断前方差上盖 $O(g_r^2)$ 与 Wick，强源用 $|\sinh|\le\cosh$。故有号首项的误差至多 $C(g_R/g_l)w(l/R)^\eta$。偶部由多团稿所引的偶消息界和 $a_i\lesssim w/g_l$ 给出。已用 $g_r/g_l\lesssim L^{3/2}$。由滑动红外，$\delta\lesssim L^{3/2}t^{1/4}=o(1)$。

将远端读数展开为
$$
       \frac{\ell\big(\prod_i(1+u_i+e_i)\big)}
                  {E\prod_i(1+u_i+e_i)}.
$$
分母是 $1+\sum_{i<j}a_i a_jG_{ij}+O(\delta^2(l/R)^\eta+\delta^4)$。分子是
$$
       \sum_i a_i+
       \sum_{i<j<k}a_i a_j a_k\,\ell(\sigma_{x_i}\sigma_{x_j}\sigma_{x_k})
             +O\big((\delta^3(l/R)^\eta+\delta^5)/g_R\big).
$$
这里单团项保持精确，多重一次项用外格面条件独立性还原。含一奇一偶的项已由偶部余量支付。分子其余项用大盒上的远端一次范数界 $C/g_R$。展开分母的倒数，三枚不同下标的系数就是 $\sum G_{ij}-\ell(\sigma_{x_i}\sigma_{x_j}\sigma_{x_k})=U_{ijk}$，其中求和取三对。两枚下标的系数来自分母乘单团项。乘回 $g_r$ 并积分，$\int w^m ds/s^2<\infty$ 对 $m>1$ 成立，余项至多
$$
      C_\mu d^2\big[L^{9/2}(l/R)^\eta+L^{15/2}d^2\big].
$$
由 $l/R=L\sqrt t$、$c t^{3/2}\le d^2\le C\sqrt t$，减小正幂指数即可得 (4)。

## 相对余量可以求一次热导数

先证对任意固定正整数 $m$，
$$
         \sup_{|u|\le1/2}(|D_R^{(m)}(u)|+|M_{ijk}^{(m)}(u)|)
                           \le C_{m,\mu}.                           \tag{5}
$$
这里不需多团展开，只用热窗自身的正源解析性。先用任意固定 $L\ge2$ 作上述截断。在每个实 $u_0$ 附近的复圆盘 $|u-u_0|\le a_2 L^{-2}$，每个保留的格权与其实值的比介于以一为心、半径 $1/2$ 的圆盘内，$a_2$ 是统一小常数。

说明所用的半平面界。有限自由图的 Ising 配分在所有场实部正时非零，并且任一站磁化的实部非负。其直接证明是对每条边用半边变量写因子 $1+b(z+w)+zw$，其中 $b=e^{-2J}\le1$，在两个开单位圆盘内不消失，因为 $|b+z|\le|1+bz|$。同站的两个变量用 $A+Bz+Cw+Dzw\mapsto A+Dv$ 合并。固定其余变量，原多项式在双圆盘不消失，故 $|C+Dz|\le|A+Bz|$，交换两变量也有相同不等式。在单位圆上分别平方积分并相加即得 $|D|\le|A|$，合并保持非零。全部合并后取 $z_i=e^{-2h_i}$，即给非消失性，孤立站另乘 $1+z_i$。把配分按一站展开为 $A+Bz_i$，由 $|B|\le|A|$ 得磁化 $(A-Bz_i)/(A+Bz_i)$ 实部非负。无场站从小正场逼近。因此在上述复 $u$ 圆盘的半径一半内，对每个固定 $s>0$，
$$
                    |Q_i(u,s,a)|\le3 Q_i(u_0,s,a)
$$
及总源的同一界，由圆盘到右半平面的 Schwarz 估计得到。先在有限图、有限观察站使用，乘远端归一常数仍成立。对固定截断表，依次取自由耗尽和远端极限，由实轴收敛、上述局部有界性及解析唯一性传递。

在零强度端，$D_R$ 的被积量还需消去一次项。一团和总团在复圆盘中都由实部中心处的两倍非负源按绝对值逐项控制。指数分母即配分比 $Z$，分子为 $\ell(e^{\sigma\cdot h})$，幂级数系数都非负。实正源下高于一次的分子余项不超过一次项乘 $Z-1$，因为 $q(h)\le\sum_i h_i$。由 $O(g_r^2)$ 的方差上盖及 Wick，充分小 $s$ 时两倍实源的 $Z-1=O(s^2)$。故复圆盘内的 $Q$ 减去一次项为 $O(s^3)$，一次项相减正好消失。无穷端仍按 (3) 后的可积上盖。因此两种截断积分在半径 $a_2/(2L^2)$ 的复圆盘内都一致有界，Cauchy 给 $m$ 阶导数 $O_m(L^{2m})$。

去掉截断时，以整数 $L$ 的相邻差作望远镜。实段上相邻差的值为 $O(e^{-a_1 L^2})$，其 $2m$ 阶导数至多 $C_m L^{4m}$。在略小的内段作有限差分插值，即得 $m$ 阶导数至多 $C_m L^{2m} e^{-a_1 L^2/2}$。具体地，用长度 $b$ 的 $2m$ 点差商，误差与主项之和至多 $C_m(b^{-m}\|f\|_\infty+b^m\|f^{(2m)}\|_\infty)$，平衡两项即可。因此各阶导数可求和，得到 (5)。

现在对 (4) 的余项用同一个有限差分估计，取 $m$ 阶余项估计一阶导数。有
$$
           |D_R'(0)-d^2 B_R'(0)|
              \le C_{m,\mu}(d^2 t^\epsilon)^{1-1/m}
              \le C_{m,\mu}d^2 t^{\,\epsilon-(3/2+\epsilon)/m}.    \tag{6}
$$
选固定 $m>1+3/(2\epsilon)$，误差就是 $o(d^2)$。这里没有直接对多团首项中未给光滑性的误差求导。

## 单团热流使每个三次积分严格增长

对各组三个下标，当 $r$ 充分大时，
$$
                        c_\mu\le M_{ijk}'(0)\le C_\mu .             \tag{7}
$$
上盖为 (5)。证明下盖只需紧性和纯高斯熵斜率。令
$$
          Q_{r,\alpha}(u,s)=g_r q\left(
               \frac{s}{g_r} r^{-3}\gamma_{e^u}((\,\cdot-\alpha)/r)
                                      \right).
$$
它关于 $\alpha$ 逐格周期。由 $0\le\partial_i q\le1$ 及高斯的一阶导数上盖，改变格胞相位的误差至多 $C s/r$，对 $u,s$ 在紧段上一致 Lipschitz。因此从任意 $r\to\infty$ 可抽取局部一致极限 $Q(u,s)$，与相位无关。定义 (3) 中各 $Q_i$ 的极限就是 $Q(u,w_i s)$。沿所抽子列，$M_{ijk}$ 在实段有极限，且由 (5) 连一阶导数也收敛。

若 $u_2>u_1$，较宽的连续高斯是较窄者的平移平均。将等式采样到同一张格表，凹性给 $Q_{r,\alpha}(u_2,s)$ 至少为一批 $Q_{r,\alpha'}(u_1,s)$ 的平均。可先用有限平均再以格权的一范数逼近。送 $r\to\infty$ 即得
$$
                          Q(u_2,s)\ge Q(u_1,s).
$$
更强地，由[纯高斯严格余量 (1)](spread.md#高斯对的严格余量)和[位置稿 (2)、(10)](pair.md)，
$$
      \int_0^\infty [Q(u_2,s)-Q(u_1,s)]\,\frac{ds}{s^2}
                   \ge c_2 (u_2-u_1),\qquad |u_j|\le1/2 .           \tag{8}
$$
事实上先平均 $\alpha$，两份格表的平均质量都是一，积分差正好为 $F_r(\delta_0,e^{u_2})-F_r(\delta_0,e^{u_1})$，其 $u$ 导数为 $\Delta(r e^{u/2})/2$。

为使 (8) 中的严格增益留在一个固定的强度紧段，需控制两尾对 $u$ 的差商。小 $s$ 端在求平均后，$|\partial_u Q_{r,\alpha}|$ 去掉一次项只余 $O(s^3)$。可在前一节的实正源幂级数证明中逐项微分一次，用 $\gamma_{e^u}+|\partial_u\gamma_{e^u}|\le C\gamma_{2 e^u}$ 控制。该较宽窗仍有 $O(g_r^2)$ 的方差，幂级数中次数因子可由再将窗放大两倍支付。一次项的相位平均为 $s$，导数为零。大 $s$ 端在半径 $Lr$ 内用 $|\partial_u v|\le C L^2 v$，由凹性 $D q(h)[h]\le q(h)$，其外用 $0\le\partial_i q\le1$，得
$$
        |\partial_u Q_{r,\alpha}|
           \le C L^2 Q_{r,\alpha}+C s e^{-a_3 L^2}
           \le C(1+\log s)^{7/4}\quad(s\ge1),
$$
其中 $L$ 取 $\sqrt{1+\log s}$ 的充分大常数倍。上述估计可先用有限截断作差商，再送截断。因此 (8) 可限制在某个 $0<s_0<s_1<\infty$ 上，常数换为 $c_2/2$。对 $Q(u,w_i s)$ 可相应换元，常数再乘 $w_i$。

在这段换过元的紧段上，另外两项 $Q(u,w_j s),Q(u,w_k s)$ 一致有严格正下界，由单团线性下盖 $q(sv)\ge s(\sum v)\exp(-s^2 E(\sigma\cdot v)^2/2)$ 得到。整个乘积的增量至少是这两项的下盖乘第一项增量，紧段外的增量也非负。因此 $M_{ijk}$ 的每个极限在 $|u|\le1/2$ 上都有严格正下界的割线斜率。由导数收敛，得 (7)。注意这里未要求有限格距下不同格胞相位的乘积也满足热流单调性。

## 回到单步信号

由 (4)、(7) 及系数的正性，$B_R'(0)\asymp_\mu1$。将 (6) 代入 $D_R'(0)=-t H_R(\mu,t)/2$，再用[平滑稿 (3)](spread.md#窄云端)得到 (1)。于是 $h-\Phi_R(\mu,t)$ 对 $\log t$ 的对数导数落在固定正紧段内。积分并用 $1-b^{-a}\asymp_a1-1/b$，得到 (2)。这一推导没有给出宽端或中段的逐时刻符号，也没有比较两枚不同切线的 $H$ 谁大。
