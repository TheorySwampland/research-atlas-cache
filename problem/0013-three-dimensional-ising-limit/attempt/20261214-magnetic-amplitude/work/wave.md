# 有号后验协方差的全部固定频率

沿用[不留空带的有号极限](signed.md)及其候选前提。在该稿的 $X,Y_h,\mathcal H_h$ 下定义
$$
    V_h(f,g)=H(X(f)X(g))
                  -\mathcal H_h(M_h X(f)\cdot M_h X(g)).
$$
$f,g$ 是实光滑紧支窗。由同稿 (2)，这就是有号平均条件协方差。用同一记号表示卷积核，先按分布理解。采用 $dk_*=d^3k/(2\pi)^3$。

## 结果

对于充分小的固定 $h_0$，$0\le h\le h_0$，核的 Fourier 变换有光滑代表，且对每个多指标 $\alpha$，
$$
 \boxed{\begin{aligned}
      |\partial^\alpha\widehat V_h(k)|&\le C_{\alpha,H}(1+|k|)^{-p},\\
       \partial^\alpha \widehat V_h
                     &\longrightarrow\partial^\alpha \widehat V_0
                        \qquad\text{紧集上一致}.
 \end{aligned}}                                                       \tag{1}
$$
也可将第二行升级到任意权 $(1+|k|)^s,\ s<p$ 下的全空间一致收敛。常数随 $\alpha$ 而变。

令 $\widetilde V_u$ 为单位跳长、强度 $u$ 的相应核。取 $h=u^{3/p}$。以 $x\mapsto hx$ 向前推定义 $\widetilde V_u(dx/h)$，则
$$
       V_h(dx)=h^{3+p}\widetilde V_u(dx/h),\qquad
       h^{3+p}\widehat{\widetilde V}_u(hk)\to\widehat V_0(k) .      \tag{2}
$$
这里比[普通正核 (1)](mass.md)多三次，正是外代表的次数。固定频率和固定窗口的结论不控制随 $1/h$ 移动的高频系数。

## 局部化到两张平面波窗

对 $f,g$ 支在宽度至多固定常数的两只小盒、中心距离 $r$，有
$$
        |V_h(f,g)|\le C_H e^{-c r^\theta}
                                 \|X(f)\|_2\|X(g)\|_2.             \tag{3}
$$
小 $r$ 时用[有号稿 (2)](signed.md)中的倍增证明。所有真窗的固定阶范数由二次范数控制，采用[有号次高斯][sg]。大 $r$ 时取同时覆盖两者并留固定倍缓冲的半宽 $C r$ 盒。该盒报告下两窗平均条件协方差的绝对值，甚至其绝对值的期望，由[有号稿 (1)](signed.md)上盖 $C e^{-c r^\theta}$ 乘两窗范数。可对联合及给定报告后独立重抽两端的表直接应用 Cauchy。乘外代表多付 $O(r^3)$。从该盒到极限的尾用 (2)，仍有 (3)。

平移不变性来自有限盒中心的挪动，比较两份盒只需同一内部壳的 (2)。故双线性型有差变量分布核。取实光滑紧支 $\phi$，$\sum_{j\in\mathbb Z^3}\phi(x-j)=1$。写 $\phi_j(x)=\phi(x-j)$。由 (3)，
$$
   \widehat V_h(k)=
           \sum_{j\in\mathbb Z^3}
            V_h\big(e^{ik\cdot x}\phi(x),e^{-ik\cdot y}\phi_j(y)\big).
                                                                      \tag{4}
$$
这里双线性延拓，$\int\phi=1$。式 (4) 可先对 $k$ 用 Schwartz 测试，右边将分割加回，故为相应 Fourier 代表。对 $k$ 求导时，窗的局部坐标乘任意固定次幂，另多项式因子至多 $C(1+|j|)^{|\alpha|}$。用
$$
       \|X(e^{ik\cdot x}\psi(x))\|_2^2
                   =\int|\widehat\psi(q-k)|^2 k_3 |q|^{-p}\,dq_*
                   \le C_\psi(1+|k|)^{-p}
$$
于固定小窗，(3) 使各阶导数可求和，给 (1) 首式。逐项用[有号稿 (3)](signed.md)和下一阶导数界得第二式。把 $1/h$ 倍位置换为固定长度时，磁双腿乘 $h^{-2\Delta}$，外响应乘 $h^3$，测度雅可比再乘 $h^3$，得 (2)。

[sg]: ../../20261211-tangent-uniqueness/rigidity/subgaussian.md
