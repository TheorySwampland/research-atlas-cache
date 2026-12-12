# 静止双磁点的洛伦兹混合导数

Lacia，`ising-02`。模型同[偶自旋读数](even.md)，以下只须[两枚偶槽 (1)–(2)](../isolate/even.md)的单条实际切线输入及[有限能带上的点核](../../20261211-conformal-locality/shellflux/shift.md#真实两磁点的变换)。末尾同另外的角读数比较时才用原测试转动链式。上游全按候选使用。

## 公式

写 $H=M^2$，$S$ 为静止自旋，$P_R=H/(H+R^2)$，$U_R^t=R^2\kappa(Z_R+Z_{-R})/4$。$u(r)$ 表两点在等时同纵坐标、横轴 $-r/2,r/2$ 的中心化磁乘积在正质量总动量静止系的波。用同一内部规范，它就是[零频稿](even.md)的 $u_\eta$ 在外层作测试以前的核。以 $u_\eta=\int\eta(y,z)u(z-y)\,dy\,dz$ 表测试。总动量静止点首先只在正质量紧带读，下面以公式给出跨带配对。

令 $\mathcal D_{12}(r)$ 是以 Minkowski 度规 $(+,-,-)$ 把作用于两枚磁腿的平移导数收缩后的同一静止波，导数先在时空点核上作，再令两点等时。亦即 $\partial_{t_1}\partial_{t_2}-\partial_{x_1}\partial_{x_2}-\partial_{y_1}\partial_{y_2}$，$x$ 为纵向，$y$ 为横向。$\square_i$ 表第 $i$ 枚磁腿的波算子。则
$$
 \boxed{\begin{aligned}
    H A u(r)
      &=-2r^2\mathcal D_{12}(r)
                       +2(r^2\partial_r^2+2r\partial_r)u(r),\\
    A u(r)&=2P_{\rm e}\kappa u(r)+4S^2 H^{-1}u(r).
 \end{aligned}}                                                       \tag{1}
$$
$P_{\rm e}$ 是偶自旋投影，第二行在 $M$ 正紧带识别输出。$\kappa u$ 采用[奇偶展开 (5)](../isolate/spin.md)的负阶意义。由此对 $\theta=2\beta-1<1/2$，
$$
 \boxed{\quad
   -\int\bar\eta(y,z)\,r\int_0^1P_X(r,w)\,dw\,dy\,dz
       =-\left\langle (R^2+H)^{-1}(\mathcal D_{12})_{r\eta},
                           U_R^t\right\rangle+O_\eta(R^{\theta-1/2}).
       \quad}                                                       \tag{2}
$$
这里的 $r\eta$ 指 $(z-y)\eta(y,z)$。因此[原判据](profile.md#缩窗和符号)可直接测试两磁点的混合导数。实际主项仍为异槽配对，未证明符号。

## 横向推进

按总正质量 $M$ 及其重数分解。记 $\Psi(t,r)$ 为相对时空向量 $(t,0,r)$、中心在零的磁乘积静止波。因 $r>0$，在 $|t|<r$ 上有光滑核。具体做法是在总正质量紧带内另取总动量的紧光滑包，使用有限能带点核的连续导数。由协变性，Lorentz 搬运把总动量变量约到静止矢量时可在质量直积分中取光滑代表。这里需要对动量取值，说明如下。先用有限自旋窗口，固定 $M$ 的质量基准测度。对每个总动量 $p$ 选光滑局部标架 $g_p$ 把 $(M,0,0)$ 送到 $p$。对点核的相对变量作 $g_p$ 代换、对重数作对应的逆标架搬运。变参数代换在紧动量和严格类空紧集上可用点核的有限阶 Sobolev 上盖传递。协变性使搬运后结果沿动量壳不变，故按质量几乎处处是常截面。在紧壳片以积分一的窗读取该截面及其点导数即可。也可先在 Lorentz 群上将 $p$ 拉回成 $g(M,0,0)$，再用群左平移不变性。全程无需 $dM$ 密度。

考虑零中心相位的 $b^c(k)$，即以 $e^{-ik(Y-(y+z)/2)}$ 为 Fourier 因子的双磁波。先将总纵动量取零，$E=\sqrt{M^2+k^2}$，再用沿横向的标准逆推进搬至静止系。在此标架下，纵向反射为固定的 $F=\mathscr R(0)=(-1)^S\mathfrak r$。在原适配标架下为 $\mathscr R(k)$。两标架的差是静止转动，在 $k=0$ 取恒等。由于
$$
       \mathscr R(k)=e^{2iS\arctan(k/M)} F
$$
且 $F$ 翻转 $S$，连续选择的转动为 $e^{iS\arctan(k/M)}$。此陈述也可先在二维正交群中作，两个反射之积确定两倍转角，原点值消去半圈歧义。于是
$$
       e^{-iS\arctan(k/M)} b^c(k)
                       =\Psi\left(-kr/M,r\sqrt{1+k^2/M^2}\right).
                                                                    \tag{3}
$$
纵向标架原来只用 $b=(E-p_x)/\sqrt2$ 作外变量，横向磁对本身在纵向推进下不变，故取 $p_x=0$ 不增添系数。上式按同一质量壳不变测度读取。

用 $u_2=-\partial_k^2 b^c(0)$，$d=i\partial_k b^c(0)$。对 (3) 两次求导。由于 $P_{\rm e}d=-S u/M$，且 $\Psi(t,r)$ 的偶自旋部分关于 $t$ 偶，得
$$
          -H P_{\rm e}u_2+S^2u
                       =r^2\Psi_{tt}(0,r)+r\partial_r u .            \tag{4}
$$
$\Psi$ 的该对称性由交换两枚类空磁点并在空间半转得到。上式与半圆关系 $\kappa u=r^2u/4-u_2$ 合用，
$$
       H A u=\tfrac12 H r^2 u+2S^2 u+
                                2r^2\Psi_{tt}(0,r)+2r\partial_r u .
$$
在相对时空坐标，平面转角的二阶导为 $-S^2$，所以
$$
  \square_{\rm rel}\Psi\big|_{t=0}
          =\Psi_{tt}(0,r)-\partial_r^2u-r^{-1}\partial_r u
                                                      +r^{-2}S^2u .
$$
代入后角项相消。又 $\square_1+\square_2=-H/2+2\square_{\rm rel}$，总导数平方 $-H=\square_1+\square_2+2\partial_1\cdot\partial_2$。这证明 (1)，并固定了混合项的负号。

## 消去普通径向导数

用两枚偶槽稿 (2) 于 $u_{\eta/r}$。在 $R^2\langle L_R,W_R\rangle/8$ 中该稿已证可删去第二槽内额外的 $16J_t[(H+R^2)^{-1}]$，其余为
$$
               \tfrac12\langle P_R A u_{\eta/r}, U_R^t\rangle .
$$
第一槽由 (1) 可改写为 $-2(R^2+H)^{-1}(\mathcal D_{12})_{r\eta}$ 加径向项。对后者在 $r$ 分部两次，仅把 $u$ 的光滑紧支测试换为另一枚，故其 $D_R^{-1}$ 范数为 $O(R^{\theta-2})$，用[端点 (4)](mode.md)于 $k=0$。$D_R=(1+H/R^2)^{1/2}$，有 $\|D_R U_R^t\|\lesssim\sqrt R$。因而该项至多 $O(R^{\theta-3/2})$。此证明同时给出了混合导数在整个质量半轴上经预解式后的图对偶代表，因为 $P_R A u_{\eta/r}$ 的两项已在该图内确定。没有分别把每枚未涂抹磁腿的一阶导数当成 Hilbert 向量。得 (2)。

再用[偶自旋 (1)](even.md)的全部前提，(2) 还给
$$
      \left\langle
         (R^2+H)^{-1}(\mathcal D_{12})_{r\eta}
                         + B_R^2 u_{\eta/r},\ U_R^t\right\rangle=o(1).
$$
这只是同一压力槽上的消项，不是两个测试向量在负阶图中之差趋零。
