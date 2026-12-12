# 分离的两份法向生成元有低阶交换差

采用[贴面偶块高矩 (1)–(2)](replica.md)、[小时条件矩 (1)](clock.md)、[局部加权 (1)](localized.md)，t16y [共同代数 (1)–(2)][common]、[预测单腿 (1)–(2)][leg]，本端[物理能带 (1)][weight]，以及 05 [带外权 (1)、(3)–(4)][block]和 t16w [应力通量守恒 (4)–(5)][flux]等候选前提。全在一条实际切线上工作。取
$$
          1<p<\min(3/2,p_{\rm wall}),\qquad
          \rho=3-2p\in(0,1),\qquad r_0=2-p=(1+\rho)/2 .
$$
[偶块稿](replica.md)的 $\kappa$ 可独立取小，不要求 $p=1+\kappa$。这里 $s$ 表**物理**平移高度，$t$ 表应力端距面的高度。

## 结论

$E$ 为一枚紧片，实光滑紧支面权 $g$ 与 $E$ 距离严格正。取固定的参考磁窗 $H$、$M=M^H$、$\mu=\pi M$。记
$$
       T_g(t)=\int g(z)T_{33}(z,t)d^2z,\qquad
                    Z_{g,t}(y)=D_y u_{T_g(t)}.
$$
这里只在 $E$ 上读该梯度。存在 $Z_g$ 使 $Z_{g,t}\to Z_g$ 于 $L^2(\mathbf1_E\mu)$。令 $Y_g=\int_E |Z_g(y)|^2 M(dy)$，则
$$
 \boxed{\qquad
     \|P_s Y_g^n\|_\infty^{1/n}
                 \le C_{n,E,g}\,s^{-1-2\rho}\qquad
                         (n\ge1,\ 0<s\le1) .
 \qquad}                                                           \tag{1}
$$
对足够小的 $t>0$，以 $Z_{g,t}$ 代 $Z_g$ 也有相同上盖。这个量在 $g$ 的支撑内部未被控制。

取实光滑紧支 $f,g$，两者支撑互隔。$L_f=D^* f D$，真面算子为 $A$，$P_s=e^{-sA}$。在 $u=P_s v$，$v\in L^2(\pi)$ 上，弱交换差
$$
    \langle w,C_{f,g}u\rangle
       =\langle L_g w,L_f u\rangle-\langle L_f w,L_g u\rangle
                    \qquad (w\text{ 为正高度预测})
$$
具有一个二次空间代表。对每一 $\delta>0$，
$$
 \boxed{\begin{aligned}
       C_{f,g}u
            &=2\int [f(y) Z_g(y)-g(y) Z_f(y)]\, D_yu\, M(dy),\\
       \|C_{f,g}P_s\|_{2\to2}
            &\le C_{f,g,\delta}\,s^{-1-\rho-\delta}
                                         &&(0<s\le1),\\
       \|C_{f,g}\mathbf1_{[0,N]}(A)\|_{2\to2}
            &\le C_{f,g,\delta}\,N^{1+\rho+\delta}
                                         &&(N\ge1).
 \end{aligned}}                                                     \tag{2}
$$
复内积右槽线性。取 $\delta<1-\rho$，阶数严格低于两次物理能量。这里给的是交换差的真实向量，不把两份未交换的乘积分别置于算子域。

## 以小块处理应力的一层

先给一个局部估计。取 $\ell=c_0s$，$c_0$ 依固定支撑几何充分小。$q$ 是 $g$ 的支撑邻域中一枚半宽 $\ell$ 小片上的有界确定面权，$\|q\|_\infty\le1$。$T_{ab}(q,t)$ 为 $\int q(z)T_{ab}(z,t)d^2z$，$a,b$ 任意分量。令 $Z(q,t;y)=D_y u_{T_{ab}(q,t)}$，$0<t<c_1\ell$。则
$$
 \boxed{\quad
 \left\| P_s\!\left[\left(\int_E |Z(q,t;y)|^2 M(dy)\right)^n\right]
     \right\|_\infty^{1/(2n)}
       \le C_{n,E}\,t^{-1}(t/\ell)^\kappa\,\ell^p s^{-\rho/2} .
 \quad}                                                            \tag{3}
$$
证明先取整数 $n$，一般 $n$ 用条件 Hölder。以下与 05 [外部权下的单层][block]的区别是保留 $y$ 端的归一及距底面 $s$ 的任意额外测试。用 $l$ 表 $y$ 处的短窗宽度，在 (3) 内暂取
$$
 \begin{gathered}
   Z_l(q,t;y)=
       \frac{\Gamma_\xi(A_l^y,T_{ab}(q,t))}
                    {\Gamma_\xi(A_l^y,H)},\qquad
   dM_l(y)=d_2(l)\Gamma_\xi(A_l^y,H)^2\,d^2y .
 \end{gathered}
$$
将第 $n$ 次幂展开，在固定的 $y_1,\dots,y_n\in E$ 处验证上盖，再积分。标签间不要求彼此分离。令 $U_j$ 为第 $j$ 枚短窗在半宽固定小常数侧顶壁上的预测振幅。半径小于两片距离及 $H$ 的高度的小固定倍，所以 $\Gamma_\xi(A_l^{y_j},H)\asymp U_j$。所有 $U_j$ 都只读远离 $q$ 的局部底面记录。先在原格作这些估计，再按固定尺度传递。

给 $q$ 的片套一层半宽 $K'\ell$ 的侧顶壁，使 $K'$ 足够大而 $K'\ell$ 仍远小于两片间隙。把 $A_l^{y_j}$ 先给其自己的壁，再给 $q$ 的放大壁作条件预测。给定底面后第一份振幅至多 $U_j$，第二份至多 $C U_j \ell^p$，由 [全记录影响 (1)][osc] 及贴壁上盖。后者作为壁函数不读 $q$ 附近底面。减去最小值并除以 $U_j\ell^p$ 的固定倍，得上确界至多一的 $J_j$，只读放大壁和更远底面。故
$$
         |Z_l(q,t;y_j)|\le C\ell^p
                      |\Gamma_\xi(T_{ab}(q,t),J_j)|.
$$
此步并未要求同一个 $J_j$ 适合其它标签。

在 $q$ 片内将应力层按水平宽度为 $t$ 的充分小固定倍分格，每格用有界翻号偶壳代表，面积积分的上确界至多 $C/t$，按固定组数染色。由[偶块高矩 (1)](replica.md)，若 $W\ge0$ 只读 $q$ 放大固定倍以外的底面，则
$$
          E[W\,|Z_l(q,t;y_j)|^{2n}]
              \le C_n [\ell^p t^{-1}(t/\ell)^\kappa]^{2n}\, E W .
                                                                    \tag{4}
$$
这里在偶块估计中用的是 $J_j$ 距应力片 $\gtrsim\ell$ 的版本。$\ell^p$ 来自原磁端到放大壁的传递，不使用偶块的 $\kappa$ 来支付这一幂。

## 允许另一面上的任意非负测试

对任意有界非负的另一面测试 $\Phi$，把 $W$ 选成
$$
     d_2(l)^n \prod_j U_j^2\,
       E[P_s\Phi\mid q\text{ 片的大固定倍以外底面}] .
$$
它只读允许区域。并且 $W$ 与 $(P_s\Phi)\prod_j d_2(l)\Gamma_\xi(A_l^{y_j},H)^2$ 逐记录在固定倍之间。为核对此点，改变 $q$ 片大固定倍以内底面，给出稍大的侧顶壁，壁外的条件律相同。$\Phi$ 所在平面在距该片 $s$ 处。按[全记录影响 (1)][osc]，任意两种壁记录给 $\Phi$ 的预测差至多 $C c_0^p$ 倍的完整预测均值，故取 $c_0$ 充分小即可比较所有内部底面和它们的混合。此处须把另一面取在上方，用 $P_s$ 的反射对称性；只比较其给定底面的预测，未将它和同侧应力代表作为两个独立样本。

以相同的 $W$ 对各个 $j$ 的 (4) 使用 Hölder，再对标签表积分，得到
$$
 \begin{aligned}
  &E_\pi\!\left[(P_s\Phi)
       \left(\int_E |Z_l(q,t;y)|^2 M_l(dy)\right)^n\right]\\
  &\qquad\le C_n\big[\ell^p t^{-1}(t/\ell)^\kappa\big]^{2n}
                      E_\pi[(P_s\Phi) M_l(E)^n] .
 \end{aligned}                                                      \tag{5}
$$
操作次序可先在原格对任意有界翻号偶小块和有界非负柱测试完成。传到切线时，固定 $s,t,l$，两边只保留条件协方差与有界代表。应力壳允许先用等上界的有缓冲连续柱逼近，取翻号偶部；在共同壳上积分后再逼近。细节同 05 [单层传递][block]。固定 $l$ 的分母有确定正下盖，也可先约去该分母。$\Phi$ 先取连续局部柱再单调类延拓。位置限制 $E$ 可先略为放大取有限个方片，保证边界不取质量。(5) 右边的 $M_l(E)^n$ 有高阶矩收敛，见 03 [局部质量 (1)–(3)][mass]；左边可用非负下极限，按单端梯度与测度收敛得到 $Z(q,t;y)$ 的表达式。于是由自伴性和[小时条件矩 (1)](clock.md)即得 (3)。

## 沿高度积分

写 $\|Z\|_{s,n}$ 为 (3) 左侧的范数。可先按给定另一面后的 $L^{2n}$ 及记录内 $L^2(M|_E)$ 依次使用 Minkowski，再取上确界。对于任意固定光滑权 $q_0$，支撑限于与 $E$ 隔开的固定紧集，先用一个固定小高度 $t_0$。$0<t\le t_0$ 时逐记录有
$$
                    |Z(q_0,t;y)|\le C\,t^{p-3},\qquad y\in E .    \tag{6}
$$
确实将应力按 $O(t^{-2})$ 个小格分开，各格面积上确界 $C/t$。从外磁端预测至格附近的壁多一个 $t^p$，正是 (4) 前 $\ell$ 取 $t$ 的大固定倍时的确定振幅估计。按 (1) 的质量界得 $\|Z(q_0,t)\|_{s,n}\le C t^{p-3}s^{-\rho/2}$。此处只使用 $M(E)$ 的条件矩，不使用尚在证明的 $Z_g$。

对 $t<c_1\ell$，用 $O(s^{-2})$ 张片分割 $q_0$，不微分这些小片截断，(3) 给出
$$
            \|Z(q_0,t)\|_{s,n}
                \le C\,s^{p-2-\rho/2}t^{-1}(t/\ell)^\kappa .       \tag{7}
$$
将应力守恒
$$
      \partial_t T_{33}(g,t)=\sum_{a=1}^2 T_{a3}(\partial_a g,t)
$$
在正高度预测后取梯度。对固定正紧时间段，等式在联合二次空间成立，可由同一固定壳代表微分并留正高度余量。对 $[c_1\ell,t_0]$ 用 (6)，积分费用 $C s^{p-2-\rho/2}$。对 $(0,c_1\ell)$ 用 (7)，积分仍至多此数，且 $t\downarrow0$ 的固定 $s$ 尾趋零。最后 $Z_{g,t_0}$ 固定有界，故 $Z_{g,t}$ 的极限在 $L^2(\mathbf1_E\mu)$ 存在且
$$
               \|Z_g\|_{s,n}\le C s^{p-2-\rho/2}
                              =C s^{-(1+2\rho)/2}.
$$
这就是 (1)。对固定 $s$，也可将差 $Z_{g,t}-Z_g$ 代入此结论，右边多 $(t/s)^\kappa$，$t$ 足够小时成立。

## 从应力读数到交换差

对 $u$ 为有界正高度紧支预测时，t16y [共同代数 (1)–(2)][common]中 $g\nabla f-f\nabla g=0$，两个变量的权为 $g(y)f(z)-f(y)g(z)$，无近对角档。故由[预测单腿 (2)][leg]得到 (2) 第一行。其符号为 $[L_g,L_f]$。固定正时间的 $Z_{g,t}$ 可以用刚得的极限替换，亦可用 $D u$ 有界和 $M$ 高矩。

对 $u=P_s v$，$v\in L^2(\pi)$，取 $E$ 包含 $f$ 支撑且离 $g$ 正距。逐记录 Cauchy 给
$$
     \left|\int f Z_g D u\,dM\right|^2
                         \le \|f\|_\infty^2 Y_g\,\Gamma_E(u).
$$
[紧片加权 (1)](localized.md)配 (1)，所得二次范数平方至多 $C_m s^{-2-2\rho-2/m}\|v\|_2^2$。交换两片同样处理。$v$ 以有界紧支面柱二次逼近后，$P_s v$ 就是上段使用的预测。两份 $L$ 都连续地把 $P_s L^2(\pi)$ 送入二次空间，按[能带估计 (1)][weight]分二幂谱段，指数衰减压住一次能量即可。因此弱交换差及其向量表示均传极限。取 $s=1/N$ 给 (2) 的最后一行。在有界能带的两槽上也可同时使用此式，先按相同的正时间逼近移走测试限制。

特别在 $A\le C/\tau$ 的推进输入上，$\tau^2 C_{f,g}$ 的算子范数为 $O(\tau^{1-\rho-\delta})$，不另需给输出作低能投影。两片相交时尚有切向通量和近对角贡献，本页未给相交情形的这一结论。

[common]: ../../20261211-scale-rigidity/traceprobe/common.md
[leg]: ../../20261211-scale-rigidity/traceprobe/prediction.md
[weight]: ../mirror/weight.md
[block]: ../../20261211-ising-c4-05/energy/block.md
[flux]: ../../20261211-conformal-locality/choice/comparison/flux.md
[osc]: ../../20261211-ising-c4-05/oscillation.md
[mass]: ../../20261211-ising-c4-03-even-channel/mass.md
