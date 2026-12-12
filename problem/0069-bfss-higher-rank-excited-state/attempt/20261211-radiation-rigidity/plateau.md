# 达到固定尺度后保持常数的相空间权

[入口](ATTEMPT.md) · Lacia · atlas-69

在[短根坐标](thin.md)上取 $T$ 为实相中心酉 Gaussian，$z=x-i\xi$，$Z=(x,\xi)$，$\Phi_0=|\operatorname{Im}z|^2/2$，其中 $x=(X,Y)$ 已是截面位置。将 $t=|z|^2/2$，固定小的 $\sigma>0$，取增益函数
$$
 F(t)=\int_0^t \sigma(1-2s/r^2)_+^3\,ds,\qquad
 S_0=F(r^2/2)=\sigma r^2/8,\qquad D=S_0-F .
\tag{1}
$$
常数 $\sigma$ 独立于 $\epsilon$。在 $|Z|\le r$，$0\le D\le C\sigma(r-|Z|)^4/r^2$，在球外恒零。取 $r=\epsilon^{13/4}$。下面证明权 $e^{F/h}$ 在 $|Z|<r$ 不能有来自非中心的最大指数。

## 内部检验

使用[原微分最大点](contacttest.md)的 $S=0,\ L=I$ 变换及权 $\Phi=\Phi_0-F$。记 $\alpha=F'(t)$。在任何内部点 $0<|Z|<r$，主式检验的位置动量为
$$
 (x',\xi')=\big((1-\alpha)x-i\alpha\xi,\ (1-\alpha)\xi+i\alpha x\big).
\tag{2}
$$
先看 $T$。设 $Q_T=p_T''(0)/2$ 为二次型。令 $\mathbb J(x,\xi)=(\xi,-x)$，则 $Q_T(\mathbb J Z)\lesssim Q_T(Z)$ 的常数一致，因为[二次尺度 (4)](thin.md)的两种尺度各自在正则对上。故取小 $\sigma$ 时，
$$
 \operatorname{Re}p_T(x',\xi')
  \ge (1-\alpha)^2 Q_T(Z)-\alpha^2 Q_T(\mathbb J Z)
       -C\epsilon^{-3/2}|Z|^3
  \ge c\epsilon|Z|^2>0.
$$
余量由 $r=o(\epsilon^{5/2})$ 支付。

若存在零主式，只能有一条短根单边 $p_N$ 取零。记
$$
 a(z,\zeta)=p_N(z+i\zeta,\zeta),\qquad
 V=a_\zeta,\quad B=a_z
$$
在 (2) 计算，加下标零时表示在自然图计算。由[导数界 (5)](thin.md)，
$$
 |V_0|\asymp\epsilon^{-1/2},\quad
 |B_0|\lesssim\epsilon^{-1/2},\quad
 |V-V_0|+|B-B_0|\lesssim\alpha r\epsilon^{-2}.
$$
实 Hamilton 性给 $\operatorname{Re}(-i B_0\cdot V_0)=\operatorname{Hess}_{\mathbb R}\Phi_0[V_0,V_0]$，亦即[自然图恒等式](touch.md)。这里 $V_0=p_{N,\xi}+i p_{N,x}$，作为 $z$ 的实切向量恰给自然图上的流。在 $a=0$ 处对 (2) 展开虚部，
$$
 0=\alpha H_{p_N} t+O(\alpha^2 r^2\epsilon^{-2}),\qquad
 |dt[V]|\le C\alpha r^2\epsilon^{-2}.
\tag{3}
$$
因此，即使 $\alpha$ 在球缘降到零，仍有
$$
 \begin{aligned}
 \operatorname{Re}(-i B\cdot V)-\operatorname{Hess}_{\mathbb R}\Phi[V,V]
 &\ge \alpha |V|^2
      -C\sigma r^{-2}|dt[V]|^2-C\alpha r\epsilon^{-5/2}\\
 &\ge c\alpha\epsilon^{-1}>0 .
 \end{aligned}
\tag{4}
$$
确实 (3) 使第一项相对损失至多 $C\sigma\alpha r^2\epsilon^{-3}$，第二项相对损失为 $O(r\epsilon^{-3/2})$。故[二阶必要条件 (4)](contacttest.md)不成立。这个论证利用了取零主式的**虚部**，不能直接断言 (1) 的增益在整个球内凸。

## 全局归一

给出要估计的准确量。以 $u_h$ 为原物理场的最高磁副本，归一化范数一。按有序代表和两个循环角取截面，取实位置缓冲、快法门后的场 $f_h$。实缓冲支撑在 $c\epsilon^{3/2}$ 的小片上，中心至 $c_0\epsilon^{3/2}/4$ 恒一，包含 $20r$ 球，法门选在真实正交管的严格内侧。各置换取对应片，交叠副本按有序覆盖处理。令 $\chi_{\rm out}$ 在每个井片内的 $|x|\le 4r$ 且法门内侧为零，在 $|x|\ge5r$ 或法门之外以及其它全部物理位置为一，过渡区光滑。沿两循环角延拓，按置换对称选择。各个真实极小位置的轨道都包含在这些片内，因为使用的是最高磁副本，角矩阵为指定 Cartan 值。令 $D_{\rm ext}=\langle |X_{\rm phys}|/n^{2/3}\rangle^{-3/2}$，定义
$$
 \mathcal N_h^2=
  e^{2S_0/h}\|D_{\rm ext}\chi_{\rm out}u_h\|^2+
   \sum_{\rm 片}\int e^{2F(t)/h}
                   \|Tf_h(Z)\|_{\mathcal V_h}^2\,dZ .
\tag{5}
$$
目标是 $\limsup h\log\mathcal N_h\le0$。只需反设沿一列 $h\log\mathcal N_h\to a>0$，$a\le S_0$。把真实场乘 $e^{S_0/h}/\mathcal N_h$，记作 $U_h$，对应的局部场记 $v_h$。则
$$
 \|D_{\rm ext}\chi_{\rm out}U_h\|^2+
 \sum_{\rm 片}\int e^{-2D/h}\|Tv_h\|_{\mathcal V_h}^2=1 .
\tag{6}
$$
完整场的增长率至多 $S_0$。局部全纯变换的增长率至多 $\Phi_0+D$，因为全纯平均值可在半径 $h$ 上用。若在 $|Z|<r$ 有一点达到此值，则对 $\Phi=\Phi_0+D$ 取得非负最大值。中心不可能，因在那里原场亚指数，归一给 $a>0$ 的严格差。其它内点被 (2)–(4) 排除，增加常数 $S_0$ 不改变这些检验。核对[最大点缓冲](contacttest.md)，可在 $|Z|\le 3r$ 上以小正二次式使目标点严格，并在域外用实际全局增长率及自然权的二次界；离目标至少 $r$ 能支付整个 $S_0$。二次式系数最后可趋零。因此 (6) 的加权积分在 $|Z|<r$ 的每个固定紧片都指数小。

剩下的问题是 $|Z|\ge r$ 和物理外区。不能直接用未放大过的原场在那里已有的某个指数余量，因为该常数可能很小。[球缘和外区](flat.md)将从 (6) 的局部范数、同一个 $D$ 的四次平坦性与真方程推出那里也是 $o(1)$，由此完成 (5)。
