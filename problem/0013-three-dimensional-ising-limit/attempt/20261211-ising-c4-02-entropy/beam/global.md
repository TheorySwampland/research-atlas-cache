# 物理低质量投影的首项和一致余幂

Lacia，ising-max-02。固定题定临界自由态的任意实际磁切线 $X$，$K_X(1)=1$。采用[全角横带 (1)](belt.md)、[自由波数据 (1)](cauchy.md)及其候选输入。规范 $d^2p/E=db\,dk/b$，$E=(|p|^2+M^2)^{1/2}$，$p$ 为普通空间动量。设 $A$ 是零时面上以原点为心、半径 $r$ 菱形的局域元，允许两真空腿 $\xi=A\Omega,\ \xi^\#=A^*\Omega$ 的图闭包，$B_A=\max(\|\xi\|,\|\xi^\#\|)$。同一 $X$ 的磁截面为 $\Phi=J_X1$，写 $\rho_X$ 为内部单磁谱。令
$$
   F(p)=F_A(|p|,p/|p|)=\widehat u_A(p)+i|p|\widehat v_A(p),
       \qquad d\lambda(p)=d^2p/|p|.
$$
用复线性延拓，翻号偶部的 $F$ 为零。首项 $\Phi F(p)$ 只在低质量投影后读取。取 $P(u)=\mathbf1_{0<M\le u}$，包括所有静止自旋、重数、空间动量和能量。非真空零质量排除沿用 07 [能量稿末节](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)（Git blob 7bcef68ff2bf）。

## 结论

$0<ur\le1$，$\eta,\theta$ 取[横带稿](belt.md)的严格范围。分别有
$$
 \boxed{\begin{aligned}
  \text{奇}\quad
     \|P(u)(\xi-\Phi F)\|
       &\le C(ur)^\eta\frac{h_X(u)}{h_X(1/r)}B_A ,\\
  \text{偶}\quad
     \|P(u)\xi\|&\le C(ur)^\theta B_A .
 \end{aligned}}                                                       \tag{1}
$$
真空在 $P(u)$ 外。对奇部还得到
$$
 \boxed{\quad
 \left|\frac{\|P(u)\xi\|}{\sqrt{\rho_X((0,u])}}
                   -\|F\|_{L^2(d\lambda)}\right|
           \le \frac{C(ur)^\eta}{h_X(1/r)}B_A .
 \quad}                                                               \tag{2}
$$
因此两枚奇局域波在同盘时，低质量 Gram 阵除以磁质量累计后在两腿图范数上趋自由波 Gram 阵，误差为 $O((ur)^\eta/h_X(1/r)^2)$。对实标准子空间只付 $\|\xi\|$。允许共同空间平移。若整个菱形沿时间移了 $t$，(1) 可将移前的首项乘 $e^{itE}$。该因子和自由平移的 $e^{it|p|}$ 在带内差至多 $u|t|$。

## 把附近的轴移到同一光点

先取 $r=1$。有一非负函数 $U$，使
$$
 \|U\|_{L^2(d\lambda)}+\sup_{|p|\le 3}U(p)\le C B_A,\qquad
 |F(p)|\le U(p),\quad
 |F(q)-F(p)|\le |q-p| U(p)\quad (|q-p|\le 2).                         \tag{3}
$$
确实 $u_A,v_A$ 支在单位闭盘，物理空间乘一枚光滑紧平台不变。故 $\widehat u_A,\widehat v_A$ 及其一次导数是用相应 Schwartz 核对原函数作卷积，半径二的局部上确界也可用同一个快降模上盖。原函数在 $|p|\le4$ 的一次可积性由自由波数据的平方积分及二维 $|p|^{-1}$ 局部可积给出。该段贡献快降。外段对 $u_A$ 用权 $(1+|p|)^{-1}$，对 $v_A$ 用权 $1+|p|$ 的二次卷积界，在内段另用有界性。于是 $U$ 可取这四个局部上盖的和，其中 $v_A$ 及其导数再乘 $C(1+|p|)$。在零点用 $||q|-|p||\le|q-p|$。

在 $0<M\le u,\ |p|\ge 2u$，只看 $|n-p/|p||\le u/(2|p|)$。这段上 $|k|=|p\cdot n^\perp|\le u$，$b=(E+n\cdot p)/\sqrt2\asymp |p|$，且
$$
   \int_{\text{该段}} b\,dn\asymp u,\qquad
        |bn/\sqrt2-p|\le 2u .
$$
把横带稿 (1) 的正岸按物理联合谱积分，改回 $d^2p/E$ 就多出 $b$。单磁是标量，每个方向的 $e_u f_{A,n}(b)$ 在所选段恰为 $\Phi F(bn/\sqrt2)$。横带误差的平方与换回 $\Phi F(p)$ 的误差平方分别以上述 $R_u^2 B_A^2$ 及 $C u^3 h_X(u)^2 B_A^2$ 为界，后一个由 (3)。对角积分后除 $u$，已得 (1) 在此处的结论。一般重数只通过物理范数，只有单磁参考波需要辨认跨轴标架。

## 锥顶

余下正谱有 $E\le3u$。若 $u\ge 1/4$，(1) 直接由范数及自由波数据得出。否则分成 $v/2<E\le v$ 的二幂层，$v=3u,3u/2,\ldots$。每层仍交原来要读的质量段。用横带稿阈值 $v$，全部方向均有 $M,|k|\le v$。在 $n\cdot p\ge0$ 的半圆上 $\int b\,dn\asymp v$，$|bn/\sqrt2-p|\le 2v$。同前每层的物理范数代价在奇部为
$$
        C(v^\eta+v)h_X(v) B_A ,
$$
偶部为 $C v^\theta B_A$。所有层可平方求和，给 (1)。此步避免了 $b$ 有正下端的假设。

## 比较范数及换单位

对 $M\le u$，把 $d^2p/E$ 换为 $d\lambda$ 在 $|F|^2$ 积分上的误差至多 $C u B_A^2$。在单位盘用 (3) 及
$\int_0^1(1-t/\sqrt{t^2+M^2})\,dt\le M$，在外面用 $C u^2$ 倍原有自由波范数平方。因此 (2) 由三角不等式及 $\sqrt{\rho_X((0,u])}\asymp h_X(u)$。Gram 阵结论用同一估计或极化。

对任意 $r$，在 $X_r$ 用 $p'=rp,M'=rM$，
$F'(p')=\sqrt{K_X(r)} F(p'/r)$，
$h_{X_r}(ur)=h_X(u)/h_X(1/r)$。等距下 $\Phi' F'(p')$ 正是原来的 $\Phi F(p)$，磁质量累计的换算系数是 $1/(rK_X(r))$。故 (1)–(2) 不变。以上只确定低质量渐近，并未把 $\Phi$ 当作一枚普通 Hilbert 向量，也未证明同一实际切线的刚性。
