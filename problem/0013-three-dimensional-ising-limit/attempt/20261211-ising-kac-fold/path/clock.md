# 真面能量密度的小时 Kato 估计

固定任一实际切线。记 $P_s=e^{-sA}$ 为物理时间传递，$P$ 为水平面。取
$$
               1<p<\min(p_{\rm wall},3/2),\qquad
               \rho=3-2p\in(0,1),\qquad \eta=1-\rho=2p-2>0.
$$
采用 05 [两段相乘 (7)–(10)][two]、[全记录影响 (1)][osc]、[真面随机测度 (1)–(5)][measure]，03 [局部质量 (1)–(3)][mass]，t16v [相对表 (4)][mix]、[整面强收敛][sharp]，07 [全局比较][form]与 [05 乘法稿 (5)][kato]。状态为条件证明。前两节不需联合闭型或交织。

## 结论

$H$ 取固定正高度紧支非负非零磁窗，$M=M^H$。用确定常数和几乎处处不等式书写时，$0<s\le1$ 有
$$
 \boxed{\begin{aligned}
   P_s M(dy)&\le C s^{-\rho}(1+|y|)^{-4p}\,d^2y,\\
   \left\|\int_0^t P_s M(P)\,ds\right\|_\infty&\le C t^\eta
                                                   \qquad(0<t\le1),\\
   \|P_s[(\int (1+|y|)^2M(dy))^n]\|_\infty
                  &\le C_n s^{-n\rho}\qquad(1\le n<\infty).
 \end{aligned}}                                                     \tag{1}
$$
第一式按每个固定 $s$ 的随机测度序，或等价地与任意非负有界面读数和非负确定位置权配对。$M$ 可换成任意 $M^{F,F}$，$F$ 有界紧支于正高度，常数允许依赖支撑几何与上确界。因为 $M^{F,F}=|b_F|^2 M$ 而 $b_F$ 在整面有确定上盖。预测的固定有限组有界光滑函数的平方场也适用。

在 (1) 第三行取 $n=1$ 并沿时间积分，令 $V=\int(1+|y|)^2 M(dy)$，由[乘法稿 (5)][kato]有
$$
 \boxed{\quad
         E_\pi[V|w|^2]\le C t^\eta
          \left(\|A^{1/2}w\|_2^2+t^{-1}\|w\|_2^2\right) ,
                   \qquad 0<t\le1 .
 \quad}                                                            \tag{2}
$$
例如 $w$ 有物理能量上界 $\mathcal E(w)\le L\|w\|_2^2$，取 $t=(1+L)^{-1}$ 后右边至多 $C(1+L)^\rho\|w\|_2^2$。对 $n\rho<1$ 的 $V^n$ 可同法把 $\eta$ 改成 $1-n\rho$。$(1)$ 不是零时的确定有界性。

## 给定一张距离为 $s$ 的整面

在原格先用固定小尺度 $l\ll s$。按[双点分段][two]和[局部质量 (2)][mass]，在 $y$ 处给出半宽 $c s$ 的半盒侧顶壁，$c$ 是充分小的固定数。令 $U_y(l,s)$ 为 $A_l^y$ 对该壁的预测振幅，归一和[两点核 (4)](../../20261211-ising-c4-05/energy/kernel.md)相同。$U_y$ 只读半宽 $c s$ 内的底面。距 $y$ 很远时也可以先按这一局部尺度切开。具体有
$$
 \begin{gathered}
        E U_y(l,s)^2\lesssim(l/s)^3,\qquad
        \Gamma_\xi(A_l^y,H)\le C U_y(l,s)\,
                             s^p(1+|y|)^{-2p}.                     \tag{3}
 \end{gathered}
$$
后一式在有界 $y$ 上由宽 $c s$ 至固定正高度的壁臂上界得到。若 $H$ 的高度小于一，$c$ 取到该高度的充分小倍。令 $R=1+|y|\gg1$，从 $c s$ 向 $c'R$ 及从 $H$ 的固定尺度向 $c'R$ 分别传递，各付 $(s/R)^p,R^{-p}$，得整面版。第一式在任意给定 $l,s$ 下先用足够细的原格，常数独立于 $l,s$。它也可直接从[质量稿 (2)][mass]中间量左右的非归一比较和改单位后的平方标定得到。

用 $P_s$ 表示给定另一张距该底面 $s$ 的完整平面；可将它放在下方。两张面在同一三维模型中取样。由[相对表 (4)][mix]，给定另一平面全部自旋后，上述局部 $U_y(l,s)^2$ 的均值至多为无条件均值的固定倍，因两距离比至少 $1/c$。从而
$$
       P_s\!\left[d_2(l)\Gamma_\xi(A_l^y,H)^2\right]
               \le C l^{-3}(l/s)^3 s^{2p}(1+|y|)^{-4p}
               = C s^{-\rho}(1+|y|)^{-4p}.                        \tag{4}
$$
不把完整的 $\Gamma_\xi$ 当成紧支读数。传连续极限时，先将此式配确定紧支非负位置窗及另一面上的有界非负连续柱。左边的固定尺度 $\Gamma_\xi$ 可用[整面强收敛][sharp]与清洁磁窗代表整体传递。$U_y$ 只用于原格上盖，未要求它自身有连续场极限。令 $l\downarrow0$，按[随机测度][measure]收敛得到 (1) 第一行。柱测试由单调类扩充，位置权可用可数决定族转为随机测度序。最后按非负配对时间积分即得第二行。

## 每个固定条件矩

取边长 $r=c_1s$ 的网格片 $B$，$c_1$ 充分小，片心 $o$。对 $M(B)$ 用宽度 $l\ll r$ 的近似，在 (3) 把内壁尺度改成 $r$ 的小固定倍。逐位置使用上盖，得
$$
       \int_B d_2(l)\Gamma_\xi(A_l^y,H)^2\,d^2y
         \le C r^{2p-1}(1+|o|)^{-4p}\, Z_{l,B},
 \qquad
       Z_{l,B}=r^{-2}\int_B
                  \frac{U_y(l,r)^2}{E U_y(l,r)^2}\,d^2y .
$$
原格积分按格胞。$Z_{l,B}$ 只读二倍片，$E Z_{l,B}^n\le C_n$，由[03 质量 (2)–(3)][mass]将全部位置变到片单位，再积其近邻图上盖。在原格上对固定 $r,l,n$ 只需一份格极限上界，正是该稿用于条件估计的中间量。给出另一面后仍有固定倍上盖，因 $c_1$ 充分小。配外层有界非负柱后先传固定 $l,r$ 的整面条件协方差，再用非负下极限或高矩收敛，得到
$$
      \left(P_s[M(B)^n]\right)^{1/n}
                   \le C_n r^{2p-1}(1+|o|)^{-4p}.                  \tag{5}
$$
按条件 Minkowski 求片和，右侧乘 $(1+|o|)^2$ 后的和至多 $C_n r^{2p-3}$，因为 $4p>4$。这证明 (1) 第三行，并给 (2) 的加权版本。

## $\sqrt k$ 的行和

这里另用[三标记正则稿 (3)–(4)](smooth.md)的逐记录比较。取
$$
        L_*=\sup_y\int (1+|z|)\sqrt{k(y,z)}\,M(dz) .
$$
可用可数有理点和先去掉小距离的核定义，按该稿的连续性与近档估计得到同一上确界。则
$$
              \boxed{\quad \|P_s L_*^n\|_\infty\le C_n s^{-n\rho}
                     \qquad(n\ge1,\ 0<s\le1).\quad}                \tag{6}
$$
确实对该稿的每个二幂网格片 $B$，$r$ 为其尺度，$M^B$ 取移到片心且高度同阶的参考。在以 $r$ 为单位的新切线上，$r M^B(B)$ 是固定尺度的质量，时间为 $s/r$。用 (1) 第三行，$s/r>1$ 时在时间一处再用保正压缩，得到
$$
              (P_s[(r M^B(B))^n])^{1/n}
                     \le C_n\max(1,(r/s)^\rho).
$$
同一族位置、尺度可在给定另一面后以任意高阶矩作并界。即对任意充分小 $\delta>0$，有共同随机上盖
$$
    rM^B(B)\le Z_{s,\delta}(1+r+r^{-1}+|o|)^\delta
                 \max(1,(r/s)^\rho),\qquad
                  P_s Z_{s,\delta}^n\le C_{n,\delta}.
$$
取左右两项之比的上确界，先用阶数 $m\ge n$ 且 $m\delta$ 足够大作求和即可。重复[正则稿 (3)][row]的环带估计，$s^{-\rho}$ 提出后，以前每档的代价至多再乘 $\max(1,r^\rho)$。小档仍可和。大档 $r\asymp 1+|z|$ 的费用是 $C r^{-p+\rho+\delta}$，按二幂可和，因为 $p-\rho=3(p-1)>0$。在近档 $r\ll 1+|y|=R$，$r\ge1$ 部分的费用和至多 $C R^{-p+\rho+\delta}$。于是 (6) 成立。

对任一固定预测 $u=u_F$，$V_0=\Gamma(u,u)=M^{F,F}(P)$，另有
$$
              \Gamma(V_0,V_0)\le C_F L_*^2\, V_0 .
$$
由[正则稿 (6)](smooth.md)，$D_zV_0=2\int c_F(y,z)b_F(y)M(dy)$。用 $|c_F|\le C_F\sqrt{k}$ 和对称核的两次 Cauchy 即得。这里 $L_*$ 有 (2) 型上盖，但在只有 $p>1$ 时不主张 $L_*^2$ 也有相同小时小量。

[two]: ../../20261211-ising-c4-05/second.md
[osc]: ../../20261211-ising-c4-05/oscillation.md
[measure]: ../../20261211-ising-c4-05/energy/measure.md
[mass]: ../../20261211-ising-c4-03-even-channel/mass.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[kato]: ../../20261211-ising-c4-05/boost/potential.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[row]: smooth.md
