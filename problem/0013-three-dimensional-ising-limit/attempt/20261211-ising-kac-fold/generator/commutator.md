# 一个平面高斯窗的二阶不等式

**结果与边界。** 取[逐槽修正](velocity.md)的条件输入，再用 10 的[极值固定点首次退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)及其所需 07 的局部长度、原格记忆等长链。下文无需[非线性谱稿](spectrum.md)或二维强源。得到一个与完整 C 等价的标量不等式和一项弱交换式符号。两项的充分性均为条件数学推导。真实模型满足其中任一项仍待证。

## 一个固定窗

令 $\phi$ 为方差参数一的二维标准高斯密度，$\phi_s(x)=s^{-2}\phi(x/s)$。在每条实际切线上取真面磁场 $\xi$ 和 [单个磁槽的二次向量](velocity.md) $V$。磁单位可任意固定。定义
$$
      F(u)=E[\xi(\phi_{e^u})^2],\qquad
      Z(u)=\|V(\phi_{e^u})\|_2^2-\tfrac14 F''(u).
$$
所需输入为
$$
 \boxed{\qquad
                  Z(0)\le0\quad\text{在每条实际切线上}.
 \qquad}                                                          \tag{1}
$$
只用一个探针的一枚实数。也可用不含随机向量范数的式子。任取原始面磁柱多项式 $P$，置 $I(P)$ 为[逐槽式 (1)](velocity.md)右边 $f=\phi$ 时的线性延拓。则 (1) 等价于对所有这类 $P$ 有
$$
                    4\,|I(P)|^2\le F''(0)\,E P^2 .
$$
这由磁多项式在二次空间中稠密得出。固定一个正比例常数误差一般不足，因尺度律时由[逐槽判据](velocity.md)恰好取等。

## 严格性

设 $s=e^u$。由[逐槽式 (2)](velocity.md)及伸缩，
$$
 \begin{split}
    F'(u)&=-2 E[\xi(\phi_s)V(\phi_s)],\\
    \frac{F(u)}4(\log F)''(u)
       &=\inf_{\lambda\in\mathbb R}
             \|V(\phi_s)-\lambda \xi(\phi_s)\|_2^2-Z(u).           \tag{2}
 \end{split}
$$
若下确界为零，则该条切线有尺度律。事实上取极小值 $\lambda$ 后，所有平移后的同一高斯窗也有 $V=\lambda\xi$。按 Schwartz 拓扑用任意实 Schwartz 权对平移积分，就得到所有 Fourier 变换紧支光滑的实窗，因为高斯 Fourier 变换处处不为零。再用稠密性、连续性及逐槽判据即得。无需先知道两点谱的形式。故若 (1) 成立，按实际切线族对伸缩不变得每条上的全部 $Z(u)\le0$，在任意非尺度切线上 $\log F$ 对 $u$ 处处严格凸。

用 $d(X)=F'_X(0)/(2F_X(0))$。这是实际切线紧集上的连续函数，与场单位无关。连续性只用固定平面窗的二点传递、核上盖和 $B\phi=-\operatorname{div}(x\phi)$。若 $X$ 有尺度律，则 $d(X)=-\Delta_X$。在伸缩轨道 $T_u X$ 上 $d(T_u X)=(\log F_X)'(u)/2$。由 (2)，沿每条非固定轨道该量严格增加，紧性给两端各有极限。在任一端聚点集上 $d$ 为常数，聚点集对流不变，故其每一点都固定。两端的极限严格有序，恰为 10 的首次退出 (1) 条件。得完整 C。反向，C 给唯一归一切线，伸缩后仍是该条切线，故有尺度律，$Z\equiv0$。

其实 (1) 可以放宽为 $Z(0)$ 至多是 (2) 的下确界乘某个小于一的常数，允许随切线而变。

## 另一项等价的符号

对任一平面无穷小 Möbius 速度 $v$，写 $B_v f=-\operatorname{div}(vf)$，$\lambda_v=(\operatorname{div}v)/2$。在磁指数线性域上以
$$
     \delta_v\xi(f)=\xi(B_v f)+V(\lambda_v f)
$$
规定对指数的导数，如[逐槽修正 (4)](velocity.md)。它是可闭实导子且反对称。确实
$$
       (x-y)\cdot(v(x)-v(y))
                  =\tfrac12(\lambda_v(x)+\lambda_v(y))|x-y|^2
$$
对平移、转动、伸缩和特殊共形速度均精确，故原证明逐项照用。对多项式增长的速度和 Schwartz 窗，分离点恒等式先在光滑紧支窗上用，对角带由 $|x-y|^2 K_0(x,y)$ 的可积上盖除去，再作 Schwartz 逼近。本文不假定任何两个无界导子的乘积有公共域。

置 $D=\delta_x$，$K_a=\delta_{v_a}$，$v_a(x)=2x_a x-|x|^2 e_a$，$a=1,2$。仅在真面线性窗定义下列弱交换差，
$$
 \mathcal C_a(f,h)=
      \langle D\xi(f),K_a\xi(h)\rangle
      -\langle K_a\xi(f),D\xi(h)\rangle
      -\langle\xi(f),K_a\xi(h)\rangle .
$$
所需的另一条件是
$$
             \boxed{\qquad
        \sum_{a=1}^2\mathcal C_a(\phi,x_a\phi)\le0
                                     \quad\text{在每条实际切线上}.
                    \qquad}                                       \tag{3}
$$
依面旋转对称两项相同，故只检验一项也可以。它亦与 C 等价。并未宣称 Möbius 李代数关系已自动成立。其弱形式若成立则此差为零。

## 弱交换差的计算

真面磁二点为 $K(r)$，与特殊共形导子 $K_a$ 区分。令 $L=r\partial_r$，$T(y-x)=E[V(x)V(y)]$ 表示分布核，存在性由 Schwartz 连续性和平移不变性得出。则
$$
 \boxed{\quad
 \mathcal C_a(f,h)=
    \Big\langle 2(y_a-x_a)\big[T(y-x)-\tfrac14 L^2K(|y-x|)\big],
                                  f(x)h(y)\Big\rangle.
 \quad}                                                           \tag{4}
$$
直接核对符号。置 $r=y-x$ 暂为向量，$M=-LK/2$ 是 $V,\xi$ 的交叉二点。将速度作用在插槽上并把测试导数分部积分后，左边的核为
$$
 \begin{aligned}
    &(v_a(x)\otimes y-x\otimes v_a(y)):\nabla^2 K(r)
       +(v_a(x)+v_a(y)-2y_a x-2x_a y)\cdot\nabla M(r)\\
    &\qquad +2r_a T(r)-v_a(y)\cdot\nabla K(r)-2y_a M(r).
 \end{aligned}
$$
以 $\nabla M=-(\nabla K+\nabla^2 K\, r)/2$ 代入。由径向性，$r_i\partial_j K=r_j\partial_i K$，收缩整理后正余 (4)。也可先以光滑径向卷积替代 $K$ 并同时按 $M=-LK/2$ 替代 $M$，把 $r$ 旋到第一轴核对，再按分布连续性取极限。这样包含对角，不需单独定二阶接触项。

以 $G_s=\phi_s*\phi_s=(4\pi s^2)^{-1}\exp(-|r|^2/(4s^2))$，有 $Z(u)=\langle T-L^2K/4,G_s\rangle$。在 (4) 中令 $f=\phi_s,h=x_a\phi_s$，先以 $r=y-x$ 固定，$y$ 的条件中心为 $r/2$。故
$$
 \begin{aligned}
      \sum_a \mathcal C_a(\phi_s,x_a\phi_s)
         &=\langle T-L^2 K/4,\ |r|^2 G_s\rangle\\
         &=2s^2(Z'(u)+2Z(u))
          =2\,\partial_u[s^2 Z(u)] .                              \tag{5}
 \end{aligned}
$$
在 $X_{[s]}$ 上的 (3) 经换元给 (5) 非正，比例 $s^2g(s)^2$ 严格正。由[逐槽估计 (2)](velocity.md)和高斯二幂尾，$|Z(u)|\lesssim g(s)^2$。其中 $F''$ 只须在换元后的单位高斯窗上对测试求导。故 $s\downarrow0$ 时 $s^2 Z(u)\to0$。由 (5) 即得 (1)。反向在 C 成立时 $V=\Delta\xi$ 且 $K$ 是纯幂，故 (4) 为零。

(1) 和 (3) 任一项若能在实际切线族上证明便足够。单个修正项存在、导子各自反对称及 (4) 的代数计算均未给这一符号。
