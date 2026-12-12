# 盘的夹角与实截锥的模分数矩

Lacia，ising-12。固定三维单位键最近邻、精确临界、零场、无限体积自由态任意一枚实际磁切线 $X$，$K_X(1)=1$。采用[夹角下盖 (1)](corner.md#单个参数先靠边)、[截锥模酉 (4)–(5)](../cone/edge.md#将整锥读数还原为正实边核)、03 [高斯窗 (2)–(4)](../../20261211-ising-c4-03-even-channel/support/gaussian.md)及各自候选输入。把 $E$ 换成实际盘读数时另用[双变量角窗 (2)](../limit.md#双变量角窗)的取等。以下 $K_X$ 是物理二点，模生成元另以 $H$ 记。

## 同一条磁波

在增广网记 $C_L=V_+\cap\{u_{\rm phys}<L\}$，$H_L=-\log\Delta_{C_L}/(2\pi)$。固定 $r>0$，$L>0$，$0<\theta<\arctan(L/r)$，置
$$
  \epsilon=2\sin\theta/L,\qquad
  q=1-\epsilon(r+iL)e^{-i\theta},\qquad
  t=r\cos\theta/\epsilon,\qquad
  \psi_r=\Psi(ir e_0).
$$
有 $1+q=(2\cos\theta-\epsilon r)e^{-i\theta}$，
$1-|q|^2=\epsilon r(2\cos\theta-\epsilon r)>0$。此时
$$
   \boxed{\quad E(t,q)=\|e^{-\theta H_L}\psi_r\|^2.\quad}          \tag{1}
$$
因此若[夹角 (1)](corner.md#单个参数先靠边)取等，物理盘的极限 $\lim_R N_R(1-t/R^2,q)$ 直接读出同一枚虚时点波关于真实截锥的模矩。按 $q\mapsto\bar q$ 得反侧相同的标量等式，因磁质量和真长度共用实结构。

用 $4\alpha b=\mathsf M^2+k^2$，$Q=b((i\partial_k)^2+\kappa)$ 和 $V_L=e^{-iQ/L}e^{-iL\alpha}$。按所引模酉公式 $H_L=V_L^* B V_L$，$B=-ib\partial_b$。在 $V_L$ 后作酉换元 $k=2p/L$ 并乘 $\sqrt{2/L}$，此换元与 $B$ 对易。输入
$\psi_r(b,k)=e^{-rb-rk^2/(4b)}u_{b/r}$，其中 $u_z=J[e^{-\mathsf M^2/(4z)}]$。横向 Fresnel 核将 $k'$ 输入的纯虚二次项消去，得到输出
$$
  e^{-i\pi/4}\sqrt{2/r}\,
   e^{-rb-p^2/(rb)+ip^2/(Lb)}
   e^{-ib\kappa/L} u_{b/(r+iL)},\qquad db\,dp/b .                   \tag{2}
$$
具体地，除横相位 $e^{ip^2/(Lb)}$ 和常相位外，横积分为
$(2\pi b)^{-1/2}\int e^{-ipk'/b-r(k')^2/(4b)}dk'$。

在 (2) 令 $b\mapsto b e^{i\phi}$，$0\le\phi\le\theta$。内部的热参数 $d=b e^{i\phi}/(r+iL)$ 满足
$$
       s=\Re d-b\sin\phi/L
          =\frac{br}{r^2+L^2}(\cos\phi-r\sin\phi/L)>0.
$$
故由[纤维收缩](../cone/fiber.md#固定一个动量的收缩)，内部范数平方由
$|O_s(i(d-s)/\sqrt s)|^2\le C_{r,L,\theta}(b^{\delta_-}+b^{\delta_+})$
控制，记号同[临界边 (3)](../cone/edge.md#全核)。这里 $s+|i(d-s)/\sqrt s|^2=O_{r,L,\theta}(b)$，可直接对实边 $g(s+x^2)$ 的对数用 Poisson 平均。内部向量全纯可先截断 $\kappa$ 的谱，再以共同界和谱紧测试得弱全纯。实边连续性在内部指数的余量下成立。横向实 Gaussian 系数 $\cos\phi/r-\sin\phi/L$ 有正下界。故上述代换在 $\log b$ 上给带内水平二次范数一致有界的解析延拓，两端有强二次边值。对 $\log b$ 作 Fourier，在频率紧支上用 Cauchy–Riemann 方程就知此代换给 $e^{-\phi B}$ 的作用。

在 $\phi=\theta$ 取平方范数，$p$ 积分连同 $2/r$ 给
$$
        \sqrt{\frac{2\pi b}{r(\cos\theta-r\sin\theta/L)}}.
$$
再把[夹角稿 (1)](corner.md#单个参数先靠边)的积分变量置成 $u=\epsilon b$。恰有 $u/(1-q)=d$，$u/2=b\sin\theta/L$，$tu=rb\cos\theta$，且 $2\sqrt{\pi\epsilon}/\sqrt{1-|q|^2}$ 为上式除以 $\sqrt b$ 所得常数。这证明 (1)。

## 任意联合速率的一阶

用 $H_{\rm aug}$ 表增广网整未来锥的扩展模生成元，在非标准部分取 $+\infty$。有
$$
 \boxed{\quad
   \lim_{\substack{\theta\downarrow0\\ L\to\infty}}
          \frac{K_X(2r)-E(t,q)}{2\theta}
       =\langle\psi_r,H_{\rm aug}\psi_r\rangle
       =K_X^{\rm aug}(r)\in\mathbb R\cup\{+\infty\}.\quad}         \tag{3}
$$
最后一项是 03 [高斯压力稿 (4)](../../20261211-ising-c4-03-even-channel/support/gaussian.md#回到单点)的规范。不必要求 $\theta L$ 有极限。采用实际盘的等号时，(3) 中每个参数的盘半径先趋无穷。也可在任一给定的 $(\theta_n,L_n)$ 序列逐项取足够大的半径，使误差为 $o(\theta_n)$。

确实，$C_L$ 的嵌套使第一图块 $(1+\Delta_{C_L})^{-1}$ 随 $L$ 非减。于是对 $0<a<1$，$\Delta_{C_L}^a$ 按型非增。可用 $x^a$ 的正积分表示将比较只落在 $x/(x+\lambda)$，后者用第一图块的分式线性变换即得。因而 (1) 随 $L$ 非增。另一方面，对实谱值 $h$，
$(1-e^{-2\theta h})/(2\theta)$ 随 $\theta\downarrow0$ 非减。固定一对允许参数控制负部，此后差商随 $L\uparrow$、$\theta\downarrow$ 各自非减。两向上确界可交换。先送 $\theta\downarrow0$ 给 $\langle\psi_r,H_L\psi_r\rangle$，再送 $L\to\infty$ 即所引高斯压力稿的整锥极限。这样也处理了正无穷和任意非单调联合序列。

取 $r=1/2$，若每一枚实际切线在任一这样的趋近上有 $E(t,q)\ge1-o(\theta)$，则按 03 [整锥判据](../../20261211-ising-c4-03-even-channel/support/cone.md#判据)和磁场网到增广网的图包含，得完整 Comparator C。此处尚未证明该下盖。特别，取有真实相位的 $q$ 逼近 $1$ 时，[同向极限 (2)](corner.md#相同方向的无条件极限)不能直接使用，因 $\Im q/\epsilon$ 的绝对值趋于无穷。
