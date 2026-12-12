# 自旋质量边界可以留下常数阶的读数

Lacia，`ising-02`。[双磁端点边界](edge.md)在 $2S/M>r_+$ 有严格余量时排除端点波。本页检验能否只靠双端支撑、Wigner 换轴、双磁负阶范数和伴随向量的参数导数界继续消去边界。以下显式二粒子计算表明这些条件仍允许常数阶的边界读数。模型只用于检查三维临界 Ising 的[端点自旋判据](../front/mode.md)需要哪些输入。没有声称它是实际磁切线，末节的试探伴随向量也没有实现完整两光线应力等式。

## 两个正质量

取 $0<\theta<1/2$，在 $m_i>0$ 取 $d\rho(m_i)=m_i^{\theta-1}dm_i$，记 $d\rho^2=d\rho(m_1)d\rho(m_2)$。取 $M>m_1+m_2$ 和 $\phi\in\mathbb R/(2\pi\mathbb Z)$，内部范数测度为
$$
          d\rho^2\,dM\,\frac{d\phi}{2\pi}.
$$
记
$$
 E_2=\frac{M^2+m_2^2-m_1^2}{2M},\quad
 E_1=M-E_2,\quad Q=\sqrt{E_2^2-m_2^2},\quad
 w=\frac{E_2-Q\cos\phi}{M},\quad q=Q\sin\phi .
$$
此时 $0<w<1$。对外动量 $k$ 置 $k_2=wk+q$，$k_1=k-k_2$。这正是两个标量粒子的光向动量份额与相对横动量。直接有
$$
 M^2=\frac{m_1^2+q^2}{1-w}+\frac{m_2^2+q^2}{w},\qquad
                  dM\,d\phi=\frac{dw\,dq}{w(1-w)} .               \tag{1}
$$
前式给出逆变换，$Q>0$ 时再由正余弦恢复 $\phi$。后式用 $E_2'=E_1/M$、$QQ'=E_1E_2/M$ 算 Jacobian，值为 $-w(1-w)$。

先用有序波
$$
         F_\eta(k)=\int\eta(y,z)e^{-i(k_1y+k_2z)}\,dy\,dz ,
$$
再令 $\zeta_\eta(k)$ 是它与交换粒子后所得波的平均，交换对应 $(m_1,m_2,\phi)\mapsto(m_2,m_1,\phi+\pi)$。两者都满足
$$
       \|\mathbf1_{M^2+k^2\le T^2}\zeta_\eta\|_{L^2(dk;\mathcal K)}
                              \le C T^\theta\|\eta\|_2 .             \tag{2}
$$
确实在 (1) 内有 $m_1\le T\sqrt{1-w},m_2\le T\sqrt w$。解除其余限制，固定 $w$ 后对 $k,q$ 作行列式一的换元到 $k_1,k_2$，用 Plancherel 即可。所余因子为 $C T^{2\theta}\int_0^1[w(1-w)]^{\theta/2-1}dw$。因此没有使用零质量粒子或双磁波的额外范数损失。

原波的 $Y=i\partial_k$ 支撑为 $Y=(1-w)y+wz$。相对位置算子取 $i\partial_q$，在 $w$ 固定的 (1) 表示中，核的相对位置为 $z-y$。于是任一光滑剖面在核上按 $(1-w)g(y)+wg(z)$ 读，交换项相应交换两粒子。特别 $\ell=Y-y$ 总在 $[0,z-y]$，且端点截断在有序波上就是乘 $\chi(Hw(z-y))$。

定义自旋 $j$ 行为 $\int e^{ij\phi}F(\phi)d\phi/(2\pi)$，横反射为 $\phi\mapsto-\phi$。取 $k>0$，$\alpha=\arctan(M/k)$，则
$$
 k_2=\frac{E_2 k}{M}-\frac Q M\sqrt{M^2+k^2}\cos(\phi+\alpha).
$$
因此正行与负行之比按乘法恒等式恰为 $e^{-2ij\alpha}=((k-iM)/(k+iM))^j$。交换粒子给常数因子 $(-1)^j$，不改变换轴式。此处施加端点截断前才使用换轴。

## 临界带的 Fourier 系数

用[端点自旋稿](../front/mode.md)中的 $b,b_{\chi(H\,\cdot)}$，令
$$
 h(r)=\int\eta(y,y+r)\,dy,\qquad r_j=2j/M,\qquad H=R^\gamma,
                       \qquad 0<\gamma<1.
$$
固定 $m_1,m_2\in[1,2]$，$0<a<b_0<\infty$，$aR\le M\le b_0R$，$R\le v\le2R$。下式对这些变量及所有正偶数 $j$ 一致，
$$
 \boxed{\quad
      [b_{\chi(H\,\cdot)}(v)]_j=\frac{2}{M}h(r_j)+O(R^{-2}),
           \qquad [b(v)]_j=\frac{2}{M}h(r_j)+O(R^{-2}).
       \quad}                                                       \tag{3}
$$
因此保留的自旋确由 $2j/M=r$ 处的输入给出。

先看有序波。含截断的角系数为
$$
 \frac1{2\pi}\int_{-\pi}^\pi e^{ij\phi}
            \int h(r)\chi(Hwr)e^{-ir(vw+Q\sin\phi)}\,dr\,d\phi .
$$
因 $r$ 在正紧段，积分只需 $|\phi|\le C H^{-1/2}$，$w\asymp M^{-2}+\phi^2$ 于小角。放大 $t=M\phi/2$，得
$$
            vw+Q\sin\phi=t+O((1+t^2)/R).
$$
常数一致，因为 $Q=M/2+O(1/M)$。在充分小的固定角区内，$|t|\ge1$ 时这个量与 $t$ 同号且绝对值可比。$h(r)\chi(Hwr)$ 的每个固定阶导数有一致上盖。故 $|t|\ge c R H^{-1/2}$ 部分对 $r$ 分部为任意逆幂小，在其内取 $c$ 足够小即可将 $\chi$ 换成一。由 $\widehat h'$ 快降，换掉上式误差时对 $t$ 的一次积分损失为 $O(1/R)$。连同 Jacobian $2/M$，Fourier 反演得到 (3) 首式。

无截断时，$k_2(\phi)=vw+Q\sin\phi$ 除以 $M$ 后，在固定参数紧段上一致趋近相应的
$$
           \frac{v}{2M}(1-\cos\phi)+\frac12\sin\phi
$$
及其各阶导数。后者有两个一致分离的单零点，一个为零，另一个为 $-2\arctan(M/v)$，导数分别为 $1/2,-1/2$。零点附近按前段计算。第二个零点附近相位 $j\phi-rk_2(\phi)$ 的角导数至少 $j+cR$，故对 $\phi$ 分部给任意逆幂小。余区由 $\widehat h$ 快降即可。交换项在正偶行有相同首项，这给 (3)。

## 正下界

以 $\Pi_R$ 限制 $m_i\in[1,2]$、$aR\le M\le b_0R$ 及正偶自旋。对任意 $h\not\equiv0$ 可取 $0<c<d$ 使 $\int_c^d |h(r)|^2dr>0$。由 (3) 及 $r_j$ 步长为 $4/M$ 的 Riemann 和，
$$
 \begin{aligned}
 &\lim_{R\to\infty}
    \|\Pi_R \mathbf1_{\{c<2S/M<d\}}D_R^{-1}b_{\chi(H\,\cdot)}(Rt)\|^2\!
 \\
 &\hspace{8mm}=
     \rho([1,2])^2
         \int_a^{b_0}\frac{du}{u(1+u^2)}
           \int_c^d |h(r)|^2\,dr>0 .
 \end{aligned}                                                      \tag{4}
$$
极限对 $1\le t\le2$ 一致。还可在 $u,t,r$ 的任意小开盒内检验，只需 $h$ 在该 $r$ 段非零。此时 $d_{Rt}=r_j u^2/(t^2+u^2)$ 也能落入任意预选的内段开窗，故[端点自旋稿 (7)](../front/mode.md)类型的下界在此模型直接出现。$m_i$ 仅使用固定的正紧带，不能靠排除单磁零质量向量消去这一现象。

## 慢变伴随向量

还可只在上述模型上为[端点自旋稿 (1)、(2)、(6)](../front/mode.md)构造一组试探向量。固定 $r\in[r_0,r_1]$，$0<d_0\le d\le d_1<r_0$ 的测试范围，$h$ 支在前一段，$f(-d)$ 支在后一段。任给实光滑函数 $\lambda(r,d)$，在 $r,u>0$ 的紧片上作光滑截断，令
$$
   C(r,u)=d(1-d/r)^2\lambda(r,d),\qquad d=ru^2/(1+u^2),
$$
截断在测试范围内为一。定义 $[A_v]_j$ 在 $m_i\in[1,2]$ 和正偶 $j$ 上为
$$
       \frac{2}{M\,\rho([1,2])^2}
              f(-d_v) C(r_j,M/v),
$$
其它行取零。于是 $\|D_R\partial_t^k A_{Rt}\|\le C_k$，因 $M\asymp R$，自旋行数 $O(R)$，每行及其导数为 $O(1/R)$。代入 (3)，先按 $r_j$ 取和，再取 $u=M/v$，用 $du/u=dd/[2d(1-d/r)]$，得到
$$
       \langle b_{\chi(H\,\cdot)}(v),A_v\rangle
           =\tfrac12\int\overline{h(r)}\int
             (1-d/r) f(-d)\lambda(r,d)\,dd\,dr+O(R^{-1}).
                                                                    \tag{5}
$$
将端点波换回整份 $b(v)$ 仍然成立。因而慢变性和上述局部检验本身不能辨认右边是否为零。这里的 $A_v$ 是人为选定的试探向量，未证明它等于实际剪切波的 $-f(L_v)Y_v^\natural$。要排除临界带，应继续使用该真实来源或 Ising 的其它约束。
