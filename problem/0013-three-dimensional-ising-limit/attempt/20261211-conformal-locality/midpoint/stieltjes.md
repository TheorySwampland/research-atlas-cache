# 磁位置预解式的剪切质量 Stieltjes 表示

固定任一实际切线。采用[负转移的核与变量 (3)](../marginal/transport.md#定义及频率约定)、[两剪切极化 (1)–(4)](../light/polar.md)、[横向接触 (1)–(4)](../light/formfactor.md)、[点型 (3)](../shellflux/point.md)、07 [物理剪切质量谱上盖](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md#质量波的图范数)及各自的候选输入。这里仅处理应力与一枚磁质量之间、由另一枚磁点传递的矩阵元。所用剪切波都在正质量上，横轴起点的常数接触不必预先指定。

## 结论与记号

$b,b'$ 是应力、磁场两端的纵向动量，$\kappa,\kappa'$ 是对应的横动量。写
$$
 \begin{gathered}
      0<w=b'/b<1,\qquad k=\kappa'-w\kappa,\qquad
                M,N>0,\qquad r=M^2,\qquad t=N^2,\\
      T=\frac{k^2+t}{w},\qquad
        \Delta=\frac{T-wr}{2M},\qquad Q^2=\Delta^2+k^2
                          =\frac{(wr+T)^2}{4r}-t .
 \end{gathered}
$$
这里对 $k\ne0$ 取值时均容许正负两个符号。对 $q$ 实，仍以
$$
       A_q=J^*\mu(e^{iqy})J,\qquad R_\lambda(m)=(m^2+\lambda)^{-1}
$$
表示磁位置压缩和磁预解式，$m$ 是磁质量的输入变量，$N$ 是输出变量。预解式参数在 $A_q$ 作用后代入。

记 $U_t,U_w$ 为向第一槽的两行 $J_t,J_w$ 作投影所得的物理振幅。下标为行名。具体在[负转移稿 (3)](../marginal/transport.md#定义及频率约定)的第一槽分别代入 $J_t[u(M)], J_w[u(M)]$，磁质量槽保留任意 $h(N)$，对 $x$ 作 $e^{ikx}$ 的 Fourier 变换。所得两分布以 $\overline{u(M)}h(N)$ 为质量测试，即本页的 $U_t,U_w$。计入两份质量谱测度，分布变量为 $M,N,w,k$，后两变量按 $dw\,dk$ 读广义函数。换言之，$dw/w$ 的 $1/w$ 仍在该稿所定的外部体积元，未吸收到振幅中。用 $\int_M$ 表只在应力质量上积分。

在 $k\ne0$ 定义
$$
          H=\frac{(\Delta^2-k^2)U_t+2k\Delta U_w}{(Q^2)^2}.
$$
则对于所有实 $q$，
$$
 \boxed{\quad
     \int_M \frac{M^2}{M^2+q^2}\,H
         =2\pi\left(A_q R_{\,T-t+(1-w)q^2}\right)(N)\,d\rho_X(N).
       \quad}                                                       \tag{1}
$$
特别
$$
       \int_M H=\frac{2\pi}{T}\,d\rho_X(N).
                                                                    \tag{2}
$$
两式均按 $0<w<1,\ k\ne0,\ N>0$ 上的分布断言。$H$ 关于 $M$ 的积分在对其它变量作光滑紧支测试后给有限复测度的积分，见下节。故 (1) 的右边以 $s=q^2$ 为变量，可延拓到 $\mathbb C\setminus(-\infty,0]$，并在每个避开负轴的闭角内一致有界。它在该域的值由正轴唯一确定。测度有符号，未从此得出完全单调性。

## 静止转动和上盖

在 $Q>0$ 上有
$$
       U_t=(\Delta^2-k^2) H,\qquad U_w=2k\Delta H ,
                      \qquad H(w,-k)=H(w,k).
                                                                    \tag{3}
$$
核对符号。先在两份正紧质量带和动量紧片上工作，允许 $w$ 临时取整个正轴。用[极化稿的反向零旋转](../light/polar.md#自旋项)的轨道向量场
$$
             L=2wk\partial_w+(t+k^2-w^2 r)\partial_k .
$$
有 $L\Delta=-2wMk,\ Lk=2wM\Delta$。该稿 (3) 所用的自旋约定给
$$
          \mathcal J J_t=-2i M J_w,\qquad
          \mathcal J J_w=2i M J_t,\qquad
          L U_t=-4wM U_w,\qquad L U_w=4wM U_t .
$$
后两式中将自旋移到第一槽后要用反线性。于是 $\theta=\arg(\Delta+ik)$ 的导数在两行上是通常二倍角转动。$\Delta$ 对 $w$ 严格递减，从 $+\infty$ 到 $-\infty$，所以在 $Q>0$ 上可用完整圆周。旋回后系数与 $\theta$ 无关，横反射保 $t$ 行而反转 $w$ 行，故旋回的第二行是零。这对广义函数同样成立，变元时把原测试体积元的 Jacobian 一起搬运。除以 $Q^2$ 即得 (3)。此处未将 $Q=0$ 的可能分布另作分类。

以下估计也说明为什么 (1) 只需对 $k$ 的非零段使用 (3)。在 $w,N$ 两个固定内紧段作光滑测试，在 $k$ 上取 $L^{-1}\chi(k/L)$ 型的窗，$\chi$ 支在 $1/2<|k|<2$，$L\ge1$。允许三个变量在上述缩放后为联合光滑测试。任意一行在 $M\in[D,2D]$ 上的配对乘任意模至多一的应力质量函数，模至多
$$
              C L^{-1/2}D^{1/2}(L+D)^\beta .                        \tag{4}
$$
这里 $D$ 可小于一，$C$ 只取有限阶缩放后测试半范数。事实上保留 $b$ 的固定正紧窗和 $\kappa$ 的固定有界窗，积分常数按[负转移稿的核定义](../marginal/transport.md#定义及频率约定)取一。在两外部动量中以 $\kappa'/L$ 作磁槽坐标，则 $(\kappa'-w\kappa)/L$ 的换元代价一致。作光滑张量展开，固定阶导数有界给可和系数。磁波的二次范数至多 $C\sqrt L$，第一槽由 $\rho_2([0,2D])\le C D$ 付 $C\sqrt D$，另有窗前的 $L^{-1}$。两端 $b,b'$ 有界，$a,a'\le C(L+D)^2$，所以[点型上盖 (3)](../shellflux/point.md)仅再付 $(L+D)^\beta$。允许第一槽乘以任意有界 Borel 质量函数，直接在其二次范数中计入。对固定有界 $k$ 段，(4) 用 $L=1$ 同样成立，允许含零。

取
$$
                    I_0=\int_M H,\qquad
                    I_q=\int_M \frac{H}{M^2+q^2}\quad(q\ne0).
$$
这里 $I_0$ 是单独命名的无分母者。若 $|k|\asymp L$，则定义 $H$ 的两个系数及任意固定阶缩放导数均至多
$C D^2/(L+D)^4$。这用 $Q^2\asymp(L+D)^4/D^2$，可先由 $Q^2=k^2+\Delta^2$ 分 $D\ll L,\ D\asymp L,\ D\gg L$。若 $L$ 只在固定内紧段，则同一上盖改常数即可。由 (4) 逐个二幂 $D$ 求和，在上述归一测试下得到
$$
                     I_0=O(L^{\beta-2}),\qquad
                     I_q=O(L^{\beta-4}) .                           \tag{5}
$$
第二项可直接用 $(M^2+q^2)^{-1}\le D^{-2}$。这两组界均允许额外的任意模至多一的 $M$ 乘子。对固定测试得到的 $M$ 泛函确为可数可加复测度，因为每个质量带上的各张量项在该槽是有界的 $L^2(d\rho_2)$ 泛函，张量级数和各带再按所述上盖收敛于全变差范数。该测度还绝对连续于真实剪切谱 $\rho_2$。

## 哪些组合没有发散的高质量项

对 $q\ne0$ 令 $\mathcal V_{e,q}$ 是[极化稿](../light/polar.md)的有限 $e$ 版本的横 Fourier 变换，故
$$
      \mathcal V_{e,q}
          =\int_M \frac{H_0(eM)}{H_0(ieq)}
                     \frac{r U_t-q M U_w}{r+q^2} .
$$
此处用 $H_0$ 表该稿的偶窗，避免与 (3) 的 $H$ 混淆。以 $o,a$ 分别标 $k$ 的奇部、偶部，奇部取两值之差的一半。以下两个极限存在于 $k$ 的温和分布，$w,N$ 取内紧段，
$$
       \mathcal V_q^o=\lim_{e\downarrow0}\mathcal V_{e,q}^o,
       \qquad
       \Delta_{12}\mathcal V^a
          =\lim_{e\downarrow0}
                        (\mathcal V^a_{e,q_1}-\mathcal V^a_{e,q_2}).
                                                                    \tag{6}
$$
其中 $\Delta_{12}$ 表按 $q_1,q_2$ 作差，取两枚非零实数。

确实由 (4)，$H_0(ieq)$ 换成一的误差为
$O_q(e^2 e^{-\beta-1/2})$，式中 $e$ 是趋零参数，第二个因子为该参数的负幂。对 $k$ 的各二幂带只多付固定多项式，可用 Schwartz 迅降。偶部之差在 $M$ 大端有额外 $M^{-2}$，可按 (4) 绝对求和。奇部用 $U_w$ 的项，若 $M\ge C(1+|k|)$，$C$ 充分大，则 $Q^2\asymp M^2$，(3) 直接把 $U_w$ 换成两行乘 $O((1+|k|)/M)$ 的光滑系数，连同原系数同样有 $M^{-2}$。较低质量用原两行的 (4) 及横窗迅降即可。高端的 (3) 此时允许 $k=0$，因 $Q$ 仍远离零。故 (6) 在整个 $k$ 轴有意义。没有对未作差的偶部取此极限。

在 $k\ne0$，置
$$
             u=T+wq^2,\quad d=2qk,\quad
             R_q^*=(A_q R_{T-t+(1-w)q^2})(N)\,d\rho_X(N).
$$
这里 $R_q^*$ 是本页的简记，不表伴随。由 (3)，除以 $r+q^2$ 的两行组合乘四后，$H$ 的系数为
$$
 \begin{aligned}
   &\frac{(T-wr)^2-4r k^2-4qk(T-wr)}{r+q^2}\\
   &\hspace{8mm}=w^2r-2wT-4k^2+4wqk-w^2q^2+
                                      \frac{(u-d)^2}{r+q^2}.
 \end{aligned}
$$
故精确有
$$
 \begin{aligned}
       \mathcal V_q^o&=qk(w I_0-u I_q),\\
       4\Delta_{12}\mathcal V^a
             &=\Delta_{12}\left[-w^2q^2 I_0+(u^2+d^2) I_q\right].
 \end{aligned}                                                      \tag{7}
$$
这里 $w^2r$ 在取极限之前已逐项消掉。

## 消去横向接触

由[横向接触 (1)–(4)](../light/formfactor.md)给出的非零 $x$ 处公式，(6) 的两行与以下量各差一份 $k$ 多项式，系数允许是 $w,N$ 的分布，
$$
        \frac{2\pi k}{q}\big[u R_q^*-d\rho_X(N)\big],\qquad
         \Delta_{12}\left[-\frac{\pi}{2q^2}(u^2+d^2) R_q^*\right].
                                                                    \tag{8}
$$
理由是逆 Fourier 变换的差支在 $x=0$，局部有限阶即只给有限个点导数。对 $N$ 的测试可直接取任一正紧支光滑函数，先在余弦参数用光滑近似及带限取回，再按该稿的指数上盖及质量滤波延拓。第一行保留接触常数，使其为 $o(L)$。具体按该稿 (3) 的热差上盖，
$$
       u R_q^* \longrightarrow d\rho_X(N)
$$
在 (4) 的测试下成立。$A_q=1$ 的部分是 $u/(T+(1-w)q^2)$，差项按
$L^2\int_0^\infty e^{-c L^2 a} a(a^{-\delta_+/2}+a^{-\delta_-/2})\,da=o(1)$ 控制，其中 $\delta_\pm$ 如该稿。由 (5) 和 (7)，真实奇部也是 $o(L)$，故第一行所差的奇多项式为零。用任意正带的缩放测试即可逐次读出多项式系数。于是
$$
            I_q=\frac{w I_0}{u}
                     +\frac{2\pi}{q^2 u}\,d\rho_X(N)
                     -\frac{2\pi}{q^2} R_q^* .                      \tag{9}
$$

代入偶部的 (7) 及 (8)。含 $R_q^*$ 的两项直接抵消。记 $\rho=d\rho_X(N)$，剩余表达式为
$$
     \Delta_{12}\left[
       -w^2q^2 I_0+(u^2+d^2)\left(\frac{w I_0}{u}
                                  +\frac{2\pi}{q^2u}\rho\right)\right].
$$
其中 $wT I_0$ 与 $q$ 无关，$2\pi u\rho/q^2$ 是多项式。用 $w q^2=u-T$，故
$$
        4 k^2\left(\frac1{u_1}-\frac1{u_2}\right)
                               (2\pi\rho-T I_0)
                  \quad\text{是 } k\text{ 多项式在 }k\ne0\text{ 的限制}.
$$
但此式在归一大 $k$ 测试下至多 $O(L^{\beta-2})$，因为 $1/u_1-1/u_2=O(L^{-4})$ 连同固定阶缩放导数。故多项式为零。取 $q_1^2\ne q_2^2$ 得 (2)，再由 (9) 得
$$
      I_q=\frac{2\pi}{q^2}\left(\frac1T\,d\rho_X(N)-R_q^*\right).
$$
这证明 (1)。

## 可以读什么

对 $w,k,N$ 作指定开域的紧支测试，(1) 在 $s=q^2>0$ 上的值唯一决定 $H$ 检出的整份 $M$ 测度。确实此测度有限，已由 (2) 知总质量，故知 $(M^2+s)^{-1}$ 的全部积分。把预解式写成热时 Laplace 积分，连续两次用唯一性即可。由 (3)，在 $k\ne0$ 的两份剪切振幅均由此恢复。反过来实际剪切谱也限制右侧的 Stieltjes 反演，特别其质量零集必须被反演后的测度消去。尚未由此消去线段缺陷。

**同期简化。** [仅用奇部的证明](../shellflux/transport.md)将 (9) 代入沿角轨道的导数恒等式，在两个频率上消去同一未知量。因此本页的偶部差式可由一次输运方程替代。
