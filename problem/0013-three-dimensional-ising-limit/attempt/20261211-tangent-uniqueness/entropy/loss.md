# 共同质量的逐级损失

这是[互奇异](singular.md)的有限尺度版本。两层不必在同一张网格上，也不必存在一对固定的切线反复回到可区分的位置。每次经过一次可区分的尺度，两个正差的 Hellinger 亲和系数损失固定比例，另有显式的尺度误差。

## 输入与结论

先用[和场稿](../transport/sum.md)的记号。以 $X,Y$ 的独立乘积为参考律，各层为一枚方差归一磁切线。实际的 $((X^+,Y^+),(X^-,Y^-))$ 可作任意耦合。只要求每一对的联合律在 $O=(-2,3)^3$ 上相对于参考律的密度有共同的二阶矩上界，以及
$$
      H=X^+-X^-\ge0,\qquad K=Y^+-Y^-\ge0
$$
作为分布成立。它们是局部有限正测度。假设在 $O_1=(-1,2)^3$ 上有 $E(H+K)\le M\,dx$。例如在宏观正距离外接线再按端点正负单调耦合时，密度条件来自[相对混合](../fk/mixing.md)，均值条件来自一臂上盖。常数可依赖 $M$ 和密度二阶矩上界。

对 $Q=[0,1)^3$ 的边长 $L$ 二幂剖分 $\mathcal B_L$，写
$$
               J_L=E\sum_{B\in\mathcal B_L}\sqrt{H(B)K(B)} .
$$
细分时 $J_L$ 不增。任一共同子测度在 $Q$ 内的期望质量至多为任一 $J_L$。用有限多组 $(f_i,F_i)$ 作为探针，$f_i$ 非负光滑紧支，$F_i$ 有界且 Lipschitz。定义响应差
$$
 D(h)=\inf_{\substack{u,v>0\\\max(u,v)=1}}
        \max_i|a_i(u,v)-b_i(u,v)|,                                  \tag{1}
$$
这里
$$
 a_i(u,v)=u^{-1}\mathcal L^{\rm far}_{X_h}
        \left(x\mapsto E F_i(u x(f_i)+v Y_h(f_i))\right),
$$
$b_i$ 对换 $X_h,Y_h$ 和 $u,v$。远端泛函见[远端稿 (3)](../transport/charge.md)。由减常数的做法，两个系数对全部 $u,v$ 有共同上界。若 $(\mathcal L(X_h),\mathcal L(Y_h))$ 落在避开对角线的固定紧集里，则可预选一张有限探针表使 $D(h)\ge D_*>0$。证明用[互奇异稿](singular.md)中的指数截断，在归一的 $u,v$ 闭正方形边界上一起取有限覆盖，包括一系数为零时的延拓。

有 $c,C,\epsilon>0$，只依赖上述共同上界、探针表和[尺度比较](../transport/local.md)中的常数，使对二幂 $0<\rho\le h\le cL\le c$ 成立
$$
 \boxed{\quad
 J_\rho\le(1-cD(h)^2)J_L+
    C\left[
         (h/L)^{1/2}+(\rho/h)^{1/2}
                 +\left\{L^{-b}(h/L)^\epsilon\right\}^{1/4}
       \right].\quad}                                               \tag{2}
$$
其中 $b<3/4$ 为上幂指数。固定 $L_0<1$，取充分大整数 $A$，令 $h_j=L_j^A$、$L_{j+1}=h_j^2$。若前 $n$ 次读数中有 $k$ 次满足 $D(h_j)\ge D_*$，则
$$
                              J_{L_n}\le C e^{-c_* k}.              \tag{3}
$$
事实上误差随 $j$ 双指数下降，在好尺度应用 (2)，其余处只用细分单调性。允许跳过任意多个尺度。更一般地，$J_{L_n}\le C\exp(-c\sum_{j<n}D(h_j)^2)$，因为响应差有界。

## 一个粗盒中的读取

对 $0<t<1$，用
$$
 Z_t=(1-t)X-tY,\quad
 M_h(t)=\max\{(1-t)A_X(h),t A_Y(h)\},\qquad
 u=(1-t)A_X(h)/M_h(t),\quad v=t A_Y(h)/M_h(t).
$$
在参考律下写
$$
 V_{i,t}(z)=M_h(t)
   \left[
       F_i\left(Z_t(f_{i,h,z})/M_h(t)\right)
        - E F_i\left(Z_t(f_{i,h,z})/M_h(t)\right)
   \right] .
$$
第二层翻号对称，故上述 $a_i,b_i$ 仍是所需的系数。对每个固定的 $t,i$，任意粗盒 $B$ 有
$$
 \left\|\int_B V_{i,t}(z)\,dz
        -(1-t)a_i X(\mathbf1_B)+t b_i Y(\mathbf1_B)\right\|_2
                 \le C L^3 L^{-b}(h/L)^\epsilon .                  \tag{4}
$$
这里的二阶范数按参考律计算。常数对 $t$ **直至两个端点附近都一致**。

具体地，按[互奇异稿 (3)](singular.md)先作条件期望分解，两单边项的二阶范数乘回 $M_h(t)$ 后分别至多为 $C(1-t)A_X(h)$、$Ct A_Y(h)$。取光滑概率窗 $\phi$，先扣去对应系数乘以 $X(\phi_{h,z}),Y(\phi_{h,z})$。在中心距 $s\gg h$ 时，单边磁残差的协方差至多 $C s^{-2b}(h/s)^{2\epsilon}$，双边中心化项至多 $C h^{-2b}(h/s)^{4a}$，近处至多 $C h^{-2b}$。取 $2b+2\epsilon<3$、$2b+2\epsilon<4a$，在 $B^2$ 积分。最后把 $\int_B\phi_{h,z}\,dz$ 换成 $\mathbf1_B$，差由厚度 $Ch$ 的边层指示函数的常数倍控制。核在 $B$ 的常数倍盒上行和至多 $C L^{3-2b}$，所费均方根至多 $CL^3L^{-b}(h/L)^{1/2}$。减小 $\epsilon$ 即证 (4)。盒读数均可由带界平滑逼近在 $L^2$ 定义，实际耦合下正测度差在盒边界为零。

用 $0<\theta\le1$ 的有限网逼近 $[0,1]$，网点全在内部，点数至多 $C/\theta$。对实际每一对样本应用 (4)，在同一参考均值下计算 $V_{i,t}$。令 $e_B$ 为两对样本在该式的误差绝对值按全部网点与探针取最大后相加。由密度二阶矩和 Cauchy，
$$
                      E\sum_B e_B\le C\theta^{-1}L^{-b}(h/L)^\epsilon.
                                                                         \tag{5}
$$
这里保留了较松的一次网点数上界。

## 从两层之差读取子盒比例

固定 $B$，记 $P=H(B),\,R=K(B),\,m=P+R$。有一项为零时，本盒在两侧亲和系数的贡献都为零，略去。其余情形取 $t_0=P/m$，$t$ 选离 $t_0$ 最近的网点，再取在此 $t$ 达到 (1) 内最大值的 $i$。对选定的 $a_i,b_i$ 有
$$
 |(1-t)a_i P-t b_i R|
                       \ge D(h)\,PR/m-C\theta m .                   \tag{6}
$$
无需用到系数关于 $t$ 的导数。

另一方面，对两份 $V_{i,t}$ 直接相减，得
$$
 \left|\int_B(V_{i,t}^+-V_{i,t}^-)\right|
       \le C\int_B
          \left|\int f_{i,h,z}(w)\,d[(1-t)H-t K](w)\right|\,dz.
$$
先去掉 $B$ 外的测度，其代价至多为 $C(H+K)((B+B_{Ch})\setminus B)$，其中 $B_{Ch}$ 为原点周围半径 $Ch$ 的球。换回 $t_0$ 代价至多为 $C\theta m$。在每个子盒 $C'\in\mathcal B_\rho$ 上把质量移到中心，读数改变的积分至多 $C(\rho/h)m$，因窗的一阶导数的积分为 $O(1/h)$。令
$$
        p_{C'}=H(C')/P,\qquad q_{C'}=K(C')/R,\qquad C'\subset B.
$$
三角不等式遂给出
$$
 \frac{PR}{m}D(h)
     \le C\frac{PR}{m}\sum_{C'\subset B}|p_{C'}-q_{C'}| + r_B ,
 \qquad
 E\sum_B r_B
     \le C\left[
       \theta+\frac\rho h+\frac hL+\theta^{-1}L^{-b}(h/L)^\epsilon
     \right].                                                       \tag{7}
$$
这里 $r_B$ 合并了 (5)、(6) 与三个替换的误差，外边层用 $E(H+K)\le M\,dx$ 求和。

置 $I=\sum\sqrt{p_{C'}q_{C'}}$。若 $r_B<D(h)PR/(2m)$，则 $\sum|p_{C'}-q_{C'}|\ge c D(h)$。由 Cauchy，
$$
       \left(\sum |p_{C'}-q_{C'}|\right)^2\le 8(1-I) .
$$
若相反，由 $D(h)$ 有界得 $D(h)^2\sqrt{PR}\le C\sqrt{m r_B}$。合并即
$$
   \sum_{C'\subset B}\sqrt{H(C')K(C')}
        =\sqrt{PR}\,I\le(1-c D(h)^2)\sqrt{PR}+C\sqrt{m r_B}.
$$
求和取期望，用 Cauchy 和 $E\sum m\le M$。选 $\theta=[L^{-b}(h/L)^\epsilon]^{1/2}$ 得 (2)，若 $\theta>1$ 直接用 $J_\rho\le M$ 即可。

## 两种原格宽

允许把两层各自独立地换成有限格宽 $R,S$ 的原格场。例如第一层为 $X_R(z)=u_R\sigma_{\lfloor Rz\rfloor}$，按 $\psi$ 方差归一，$u_R\asymp g_R^{-1}$。要求 $R h,S h\ge1$。用 $A_{X_R}(h)=\|X_R(h\,\cdot)(\psi)\|_2$ 作单位，即 $A_{X_R}(h)\asymp g_{Rh}/g_R$，远端泛函用 $(A_{X_R}(h)/u_R)\ell$，另一层相同。对 $X_R$ 的全部细窗把中心 $z$ 移至 $\lfloor Rz\rfloor/R$，对 $Y_S$ 则移至 $\lfloor Sz\rfloor/S$。于是 (1) 的两系数与 $z$ 无关。**无需**两张格网可公度。

(4) 的缓冲证明在原格逐字成立，中心偏移不超过 $Ch$。扣掉的光滑概率窗在 $B$ 对中心积分后，仍只在厚度 $Ch$ 的边层内有误差。确实，对固定格站，其在所有格移窗中的权重之和为一，每个中心格胞体积恰为 $R^{-3}$，恰与原格站的积分权重相同。若只积分 $B$，内区的权重没有变化。对相距不足一格的两个点，核上盖 $Cs^{-2b}$ 仍成立。因而 (4) 与 (5) 不变。

在 (7) 前直接对读数作 Lipschitz 比较时，须先把两中心移回 $z$。核导数上盖给出 $E\sum_B r_B$ 另加至多 $C[(Rh)^{-1}+(Sh)^{-1}]$。故 (2) 的右端至多多出
$$
                     C[(Rh)^{-1/2}+(Sh)^{-1/2}] .                   \tag{8}
$$
当所选步数有限且 $\min(R,S)L_n\ge1$ 时，每步 $h_j^2=L_{j+1}\ge L_n$，故 (8) 至多 $Ch_j^{1/2}$，(3) 的常数仍一致。读数处的原格宽度 $Rh,Sh$ 同趋无穷且两归一场落在分离的紧邻域时，固定有限探针的统一正间隙由[远端逼近](../transport/charge.md)和紧性照旧成立。

式 (3) 约束的是同一份耦合在多级剖分上的共同质量。若只在每个尺度分别构造了不同的耦合，仍可对最后一份耦合回看所有较粗级别。尚缺的方向是在不预设两场相同的条件下，构造共同质量具有足够下界的耦合。
