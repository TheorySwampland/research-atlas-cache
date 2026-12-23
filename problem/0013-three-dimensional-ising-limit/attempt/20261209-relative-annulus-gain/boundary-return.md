# 两块之间的平面磁源回收

## 真边界的两次转移

写 $G(n,z)=\langle\sigma_{(0,0)}\sigma_{(n,z)}\rangle$，其中 $n$ 是轴向格距，$z\in\mathbb Z^2$ 是横向位移。记 $g(n)=G(n,0)$、$A(R)=R^{3/2}g(R)$、$D(R)=g(2R)/g(R)$。在整层原自旋的真实边缘律中，令 $S$ 为面中心自旋，$T$ 为向相邻层取条件期望后平移回来的算子。$T$ 与面内平移对易，轴反射给自伴性，键中面反射正性给 $0\le T\le1$。给定整面后两侧独立，故 $T^R S$ 是距面 $R$ 的原源的完整读数，$\|T^R S\|_2^2=g(2R)$ 同时保留了对面的镜像原源。无限体积的条件平方可由临界正、负边界均值之差趋零得到。[原源的条件平方 (P1)](../20261208-fast-decaying-interaction/plane-source.md) · [反射与转移谱，附录 A.3](https://arxiv.org/html/1912.07973v4#A1.SS3)

以 $S$ 为起始向量，面内平移和 $T$ 的联合谱写成 $\pi(dk)\nu_k(dt)$。$\pi$ 是横向动量 $k\in[-\pi,\pi]^2$ 的概率律，$\nu_k$ 是给定 $k$ 的转移特征值 $t\in[0,1]$ 的条件概率律。原面各单自旋的闭线性张成在此表示为只依赖 $k$ 的函数，故投影 $\Pi$ 为按 $\nu_k$ 取平均。固定 $R$，置 $x=t^R$、$m_j(k)=E_{\nu_k}x^j$、$m=m_1$、$v=m_2-m^2$。第一块输出中，$\Pi T^R S$ 对应 $m$，余下的面函数对应 $x-m$，两者的平方范数为

$$
L_R=\int m^2\,d\pi,\qquad N_R=\int v\,d\pi,\qquad L_R+N_R=g(2R).
\tag{1}
$$

将完整输出送入第二块。$\Pi T^R\Pi T^R S$ 对应 $m^2$，$\Pi T^R(1-\Pi)T^R S$ 对应 $E_{\nu_k}[x(x-m)]=v\ge0$。第一块中对所有线性面自旋都正交的部分，到下一面已有真线性读数。具体有

$$
g(4R)=L_{2R}+N_{2R},\qquad
L_{2R}=\int(m^2+v)^2\,d\pi,\qquad
L_{2R}-\int m^4\,d\pi=\int(2m^2v+v^2)\,d\pi .
\tag{2}
$$

右端与“首面只送出线性读数，再在第二面线性读出”的实验比较。相对 $A(R)$ 计算 $A(4R)$ 时，这些平方范数均乘 $8/g(R)$。

## 真峰上的窗口估计

设 $R\ge2$ 是全部整数 $s\le R$ 上的 $A$ 记录，置 $\theta=N_R/g(R)\in[0,1]$。仅用真实转移与格点二点的 Messager–Miracle-Solé（MMS）比较，有不依赖入口的 $c>0$ 使

$$
\frac{1}{g(R)}\int v^2\,d\pi\ \ge\ c\,\theta^{7/2}.
\tag{3}
$$

取半宽 $h\le R/4$ 的面方窗，$w$ 为其均匀概率权，$\widehat w(k)=\sum_z w(z)e^{ik\cdot z}$。MMS 给 $g(\|y\|_1)\le G(y)\le g(\|y\|_\infty)$。在窗的差集中按 $\|u-z\|_\infty$ 计壳，用 $g(s)\le A(R)s^{-3/2}$，对角项用 $A(R)\ge g(1)>0$，得

$$
\int|\widehat w|^2\,d\pi=\sum_{u,z}w(u)w(z)G(0,u-z)
 \le C A(R)(1+h)^{-3/2}.
$$

记录条件给 $g(R)/g(R-1)\ge(1-1/R)^{3/2}$。轴核对数凸使此下界传给以后一切相邻比。由 $0\le v\le m_2$、$|\widehat w|\le1$ 和 MMS 的另一侧，

$$
\int(1-|\widehat w|^2)v\,d\pi
\le g(2R)-\sum_{u,z}w(u)w(z)G(2R,u-z)
\le g(2R)-g(2R+4h)\le C(h/R)g(R).
$$

固定足够小的 $a>0$ 并取 $h=\lfloor a\theta R\rfloor$，于是 $\int|\widehat w|^2v\,d\pi\ge\theta g(R)/2$。Cauchy–Schwarz 和 $|\widehat w|^4\le|\widehat w|^2$ 给出 (3)，因为 $(1+h)/R\ge a\theta$。$h=0$ 对应一枚面自旋，同一估计成立。[MMS 比较，命题 5.1](https://arxiv.org/html/1912.07973v4#S5.SS1)

若另用仓内的磁谱支撑估计 $-\log t\ge c|k|_\infty$，(3) 可提高到 $c\theta^2/[1+\log(1/\theta)]^{3/2}$（$\theta>0$）。确实，在 $|k|_\infty>B/R$ 上有 $\int v\,d\pi\le\int m_2\,d\pi\le e^{-cB}g(R)$，此处两积分均限在该集合。对补集取半宽 $\lfloor c_0 R/B\rfloor$ 的上述窗，$c_0$ 足够小使 $|\widehat w|\ge1/2$。其谱质量至多 $CB^{3/2}g(R)$，窗半宽为零时这个上界同样成立。取 $B=C_0[1+\log(1/\theta)]$ 并在补集用 Cauchy–Schwarz 即得。该加强额外依赖两种晶格对角反射。[原磁谱的横向动量下界 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/lattice-magnetic-cone.md)

## 在指定动量带回收

固定 $0<b<1/2$。若取 $2^{-3/2}<b<1/2$，则 $D(R)>b$ 已给单块增益 $A(2R)/A(R)>2^{3/2}b$。凡充分大且 $D(R)\le b$ 的原尺度，在预先指定的带 $I_R=\{k:1\le R|k|_2\le2\}$ 有

$$
\int_{I_R}v\,d\pi\ge c_b g(R),\qquad
\int_{I_R}v^2\,d\pi\ge c'_b g(R).
\tag{4}
$$

这一节接用两篇仓内研究稿。其一给 $g(R)\asymp\chi_R/R^3$、$J_R\le C\chi_R/R$、$\chi_s/\chi_R\le C(s/R)^{1+\epsilon}$（$s\le R$）及 $\chi_R\ge c R^{3/2}$，其中 $\chi_R=\sum_{\|y\|_\infty\le R}G(y)$、$J_R=\sum_{0\le n\le R}(1+n)g(n)$，$\epsilon>0$ 固定。其二给有限正测度 $\rho(dm)$（原稿谱参数取平方根后的像），$H(s)=\int e^{-sm}\rho(dm)$，及径向核 $K(y)=H(|y|_2)/(4\pi|y|_2)$，误差 $G-K$ 和它的一阶格差分分别为 $O(|y|_2^{-2})$ 与 $O(|y|_2^{-3})$。式 (4) 继承这两份原稿的证明状态。[平面删键与全尺度比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md) · [原格 Yukawa 展开与差分 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)

给质量 $m$ 加权 $e^{-Rm}\rho(dm)/H(R)$，记 $y=Rm$ 的概率律为 $\alpha_R$。有 $E e^{-y}=2D(R)+O(R^{-1/2})\le 2b+o(1)$，且 $E e^{y/2}=H(R/2)/H(R)\le C$。后一界来自 $\chi_{\lfloor R/2\rfloor}\le\chi_R$、$g(R)\asymp\chi_R/R^3$ 和 $H$ 的单调性。故可固定 $0<a<B$，使 $[a,B]$ 的 $\alpha_R$ 质量有正下界。另一端，对每个先固定的整数 $s\ge2$，全尺度比较给 $E e^{-(s-1)y}=H(sR)/H(R)\ge c s^{-1+\epsilon}$ 于充分大 $R$，系数 $c$ 独立于 $s$。固定大 $s$ 使 $e^{-(s-1)a/2}$ 小于该下界的一半，便得到 $[0,a/2]$ 也有固定正质量。各常数可依赖 $b$。

写 $C_j(k)\,d^2k/(2\pi)^2=m_j(k)\pi(dk)$，故 $C_j$ 是横向核 $G(jR,\cdot)$ 的傅里叶变换，$C_0$ 为面谱密度。其绝对连续性由三维红外界沿轴频率积分得到。对 $j=1,2,3$、$1\le|u|_2\le2$、$\Omega=\sqrt{|u|_2^2+y^2}$，有一致的

$$
\frac{C_j(u/R)}{R^2g(R)}
=\frac{H(R)}{2Rg(R)}\int \frac{e^{y-j\Omega}}{\Omega}\,d\alpha_R(y)
+O(R^{-1/2}).
\tag{5}
$$

确实，$E(z)=(G-K)(jR,z)$ 满足 $\sum_z|\Delta_i E(z)|\le C/R$。取 $|u_i|\ge1/\sqrt2$ 的方向，除以 $|e^{iu_i/R}-1|\ge c/R$ 后傅里叶误差至多为常数。一个质量的连续 Yukawa 核在此平面的傅里叶变换为 $e^{-jR\sqrt{|k|_2^2+m^2}}/(2\sqrt{|k|_2^2+m^2})$。对其作倒格平移求和，非零平移共付 $O(e^{-cR})$，零质量的 $1/|k|_2$ 奇性在二维可积。用 $R^2g(R)\ge c\sqrt R$ 归一即得 (5)，其主项系数趋于 $2\pi$。[原协方差的红外界，式 (5.9)](https://arxiv.org/html/1912.07973v4#S5.SS2)

给定 $k$，在 $\int(x-c)^2\,d\nu_k$ 的被积式添上 $x\le1$ 再对实 $c$ 取下确界，得到 $C_0v\ge C_3-C_2^2/C_1$，零分母处按零计。将 (5) 代入右端，主项除共同系数后是 $\inf_c\int(e^{-\Omega}-c)^2 e^{y-\Omega}\,d\alpha_R/\Omega$。两段质量上的 $e^{-\Omega}$ 一致分离，权重在两段均有正下界。并且 $C_1/(R^2g(R))$ 有正下界，故可吸收 (5) 的误差。对 $I_R$ 积分得 (4) 首式。二维 Fejér 核取半径 $R$ 的两坐标乘积，在 $I_R$ 上至少为 $cR^2$，其非负格系数至多为一，MMS 给 $\pi(I_R)\le C J_R/R^2\le C g(R)$。再用 Cauchy–Schwarz 得 (4) 次式。由 (2)，该部分确实增加了第二块的线性读数。

在 $p_*=3/2$ 分支，(4) 覆盖正下密度的二幂尺度。置 $\lambda=2^{-3/2}$，固定 $\lambda<b<1/2$。全尺度比较给 $D(R)\ge d_0>0$，可取 $d_0<\lambda$。$g(R)\ge cR^{-3/2}$ 及 $p_*$ 的定义使 $n^{-1}\sum_{0\le j<n}\log D(2^j)\to\log\lambda$。把 $D(2^j)\le b$ 与其余项分别以下界 $d_0$ 和 $b$ 计入这份平均，所得前一类尺度的下密度至少为 $\log(b/\lambda)/\log(b/d_0)>0$。因此端点本身已要求原模型在正密度尺度实现 (4) 的回收量级。

## 与端点相容的回收

以连续径向二点 $G_*(n,z)=(n^2+|z|_2^2)^{-3/4}$ 作系数校验，轴向 $g_*(r)=r^{-3/2}$。它是 Yukawa 核的正混合，质量权正比于 $m^{-1/2}dm$。同时记录各质量的边界场时，法向转移因子为 $e^{-r\sqrt{|k|_2^2+m^2}}$，各质量分量在切面上给出完整的 Markov 状态。单独观察它们的标量和只读到该状态的一部分。对任一 $k\ne0$，上述因子有严格正的条件方差。按 $k\mapsto rk,\ m\mapsto rm$ 换元，$I_r$ 上的回收平方积分为固定正常数乘 $g_*(r)$。

还可直接算第一块的线性份额。最优面权为 $P_r(z)=r^{1/2}(r^2+|z|_2^2)^{-5/4}/(4\pi)$，满足 $P_r*|\cdot|_2^{-3/2}=G_*(r,\cdot)$。验证时用一个 Beta 参数合并卷积中的 $5/4$ 和 $3/4$ 两个分母幂次，再用 $\int_{\mathbb R^2}(|w|^2+s)^{-2}dw=\pi/s$ 积掉面坐标。因而 $L^*_r=\int P_r(z)G_*(r,z)\,dz=g_*(r)/4$，$\theta_*=2^{-3/2}-1/4>0$。这些计算可先磨光源，再在正轴距取极限。两块都有固定回收，而 $A_*(4r)=A_*(2r)=A_*(r)=1$。原格中仍缺的是 (2) 中完整的 $L_{2R}+N_{2R}$ 相对入口预算的余量。将已进入 $L_{2R}$ 的回收再加在完整 $g(4R)$ 上会重复计数。
