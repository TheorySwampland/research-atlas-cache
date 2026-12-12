# 三阶矩足以读出下一条 Mellin 线

本端 ising-c2-08，Lacia。复用[高质量主项](phase.md)、[三阶矩](moment.md)和[卷积端点 (1)、(4)](../helicity/endpoint.md)。固定伸缩不变概率及剪切密度常数 $D<\infty$，物理上游沿用各稿的候选前提。仍设 $d\ne0$，将全部应力波同时归一至 $\|d\|=1$，$D$ 随之重定标。额外联络条件为 $Cd=0$、$Cv_1\in L^2$。不需 $A,C$ 强对易。

## 结论

在 $\lambda=\sqrt\kappa>0$ 的真长度表示中，用 $\nu(dy)$ 表无量纲位置，$X=|y|$，$\rho(dy)=(d,\nu(dy)d)$。取 [helicity 的归一](../helicity/endpoint.md)，$s=3/2-i\xi$。则
$$
   \boxed{\qquad
     \lim_{s\uparrow3}(3-s)\,(d,\nu(X^s)u_t(s))=0,\qquad
                    \lim_{r\uparrow 3/2}p(ir)=-D .
   \qquad}                                                         \tag{1}
$$
第二个极限按全纯延拓读取。这里没有假设 $\int X^3\log(2+X)d\rho<\infty$。关键是将[狭缝稿](../helicity/slit.md#传递的右边界)中单个远位置环的对数损失降至平方根，再乘一份平方可积系数。不会由此断言端点外有全纯邻域。

## 角算子作用在远位置环

记 $z=Z_1$。由[狭缝稿 (2)](../helicity/slit.md#辅助长度波的真实位置尾)及 [02 的参考长度波 (3)](../../20261211-ising-c4-02-entropy/contact.md)，对 $g\in C_c^\infty(\mathbb R^\times)$ 非负，$R\ge1,\ L>0$，
$$
 \int_L^{2L}\|\nu(g(y/R))^{1/2}z(\lambda)\|^2d\lambda\le C_g(RL)^{-3},
 \quad
 \int_L^{2L}\|z(\lambda)\|^2d\lambda\le C e^{-cL}\quad (L\ge1).
                                                                    \tag{2}
$$
第一式因为实际位置为 $\lambda y$。两式也适用于固定倍数放宽的长度环，改变常数即可。

令 $\mathcal A=A-9/4$，若 $a_{g,R}=R^2\nu(g(y/R))$，则对几乎处处 $R\ge1$ 有 $a_{g,R}d\in\operatorname{Dom} A$，且
$$
      \boxed{\qquad
       \int_1^\infty R\|\mathcal A a_{g,R}d\|^2\frac{dR}{R}
                 <\infty .
          \qquad}                                                  \tag{3}
$$
此处可取任意实的离零光滑紧窗。先由[换轴稿 (5)](phase.md#离零剖面)和[三阶矩 (1)](moment.md)知 $F=G(g)Z\in\operatorname{Dom}\mathsf M^2$。确实 $g''(2S/m)e$ 的二次范数平方至多 $C_g\sum |j|a_j$，直接用 $x=2|j|/m$ 换元即可。另一条证明可对 $N$ 用[高能式 (1)](energy.md)后再作频率叠加。

在正长度开带，$F(\lambda)=\sigma\lambda^{-1}\nu(g(\lambda y))d$，$\sigma=\sqrt{\pi/2}$。由 [connection (3)、(8)](../ward/connection.md)，$Cd=0$ 使 $C$ 在这一波及长度导数上按型消失，$\mathcal A d=0$。因此 $\mathsf M^2 F=-F''+\lambda^{-2}(A-1/4)F$，即
$$
   \mathcal A\nu(g(\lambda y))d
      =\sigma^{-1}\lambda^3(\mathsf M^2 F)(\lambda)
                +\nu\left(\big((x\partial_x)^2-3x\partial_x\big)
                                             g\big|_{x=\lambda y}\right)d .
$$
先在紧带按角型对偶空间读，右边逐点几乎处处为 Hilbert 向量，所以左边也有该代表。记最后一个剖面为 $k$。因 $k$ 支离零，条件二阶矩为一，条件 Cauchy 给
$$
        \|\nu(k(\lambda y))d\|^2\le C_k\lambda^2
                                      \int |k(\lambda y)|^2d\rho .
$$
因此等式两项乘 $\lambda^{-3}$ 后在 $0<\lambda<1$ 平方可积，第二项所需的正是 $\int X^3d\rho<\infty$。代 $\lambda=1/R$ 得 (3)。

## 低概率部分的角梯度

取非零实非负偶窗 $\psi\in C_c^\infty(\mathbb R^\times)$。取另一枚实非负偶窗 $\phi\in C_c^\infty(\mathbb R^\times)$，使 $\phi,|\phi'|$ 在 $\operatorname{supp}\psi$ 上有严格正下界且 $|\phi'|^2\le C\phi$。可令 $\phi$ 在包含正半轴目标支撑的区间上是严格递增正函数，再乘稍大区间的光滑平方截断并偶延拓。写
$$
  a=R^2\nu(\phi(y/R)),\quad b=R^2\nu(\psi(y/R)),\quad
      m_R=R(d,a d),\quad c_R=\sqrt R\big(\|\mathcal A a d\|
                                             +\|\mathcal A b d\|\big).
$$
$0\le b\le C a\le C'$。由三阶矩和 (3)，
$$
    \int_1^\infty (m_R+c_R^2)\frac{dR}{R}<\infty,\qquad
          k_R=\sqrt{m_R}+c_R\in L^2(dR/R).
$$
以下固定两个角算子作用都存在的 $R$。在 $d$ 的交换循环表示中把 $(d,Fd)$ 记为 $\mathbf E F$。写 $\Gamma_a=\Gamma(a,a)$ 为[循环稿 (1)](../ward/cyclic.md)的角二重对易子，$\Gamma_b,\Gamma(a,b)$ 同理。则
$$
          \Gamma_a+\Gamma_b\le C a,\qquad
     \mathbf1_{a\le t_0}\, b\le C\,\mathbf1_{a\le t_0}\Gamma_a
                                                                    \tag{4}
$$
对某个与 $R$ 无关的 $t_0>0$ 成立。事实上 $\Gamma_a$ 是 $h(y)=R\phi'(y/R)$ 在每份条件概率下到 $1,y$ 的距离平方。第一式用两个导数的模方上盖。对于第二式，$h$ 投到 $1,y$ 的两个系数各至多 $C\sqrt a$。在目标环有 $|h|\ge cR,\ |y|\le C R$，所以 $a\le t_0$ 时残差逐点至少 $cR/2$。积分即得。这里没有要求整个 $\operatorname{supp}\phi$ 上都满足第二式。

对 $0<t\le t_0/2$，用从零起先按斜率一增长、在 $2t$ 以后恒定的非减光滑截断 $F_t$，取 $F_t'=1$ 于 $[0,t]$、$0\le F_t'\le1$。由[循环稿 (1)](../ward/cyclic.md)及链式法则，
$$
   R\,\mathbf E[\mathbf1_{a\le t}\Gamma_a]
       \le R\,(\mathcal A a d,F_t(a)d)
       \le C\sqrt t\,c_R\sqrt{m_R}
       \le C\sqrt t\, k_R^2 .                                      \tag{5}
$$
第二步用了 $F_t(a)^2\le2t a$。链式法则可先对多项式，再在 $a$ 的固定谱盒上连同导数逼近。相同估计也可用于 $2t\le t_0$。

## 高概率部分的角算子

令 $\chi$ 在 $[0,1]$ 为零，$[2,\infty)$ 为一，光滑非减。取
$$
                  b_+=b\chi(a/t),\qquad b_-=b-b_+.
$$
由 (4)–(5)，
$$
      R\mathbf E b_-\le C\sqrt t\,k_R^2,\qquad
      \|\mathcal A b_+ d\|
               \le C R^{-1/2}t^{-1/4} k_R,\qquad
       \mathbf1_{\{a<t\}}\mathcal A b_+d=0 .                         \tag{6}
$$
为证后两式，写 $\chi_t(v)=\chi(v/t)$。有
$$
 \begin{aligned}
     \mathcal A b_+d={}&
        \chi_t(a)\mathcal A b d+
             b\chi_t'(a)\mathcal A a d\\
        &-b\chi_t''(a)\Gamma_a d
                        -2\chi_t'(a)\Gamma(a,b)d .
 \end{aligned}
$$
这是型二重对易子 $[a,[A,b]]=2\Gamma(a,b)$ 的乘积法则。先用于多项式，在谱盒按 $C^2$ 逼近，右边收敛于 Hilbert 空间，由 $A$ 闭性给出等式。前两项由 $b\le C a$ 控制。后两项只在 $t\le a\le2t$ 支持。它们的范数平方受
$$
    C t^{-1}\,\mathbf E[\mathbf1_{a\le2t}\Gamma_a]
                \le C R^{-1}t^{-1/2} k_R^2
$$
控制，用了 $\Gamma_a\le C a$ 及 $|\Gamma(a,b)|^2\le\Gamma_a\Gamma_b$。这证明 (6)。左端的谱投影作用在全角空间，右端前两项不必在 $d$ 的交换循环闭包中。

## 长度积分

对 $5/2\le s<3$，估计
$$
                 I_R(s)=\int_0^\infty\lambda^{s-1}
                                          (bd,z(\lambda))d\lambda .
$$
用长度二幂光滑分割。记 $L$ 为当前尺度，长度环可固定为 $[L/2,2L]$。由 (2)，
$$
 \int_{L/2}^{2L}|(bd,z)|\,d\lambda
    \le (\mathbf E b)^{1/2}\int_{L/2}^{2L}\|\sqrt b\,z\|d\lambda
                            \le C R^{-1} L^{-1}\sqrt{m_R}.           \tag{7}
$$
同理 $b_+$ 可用这个界，$b_-$ 可将 $\sqrt{m_R}$ 换成 $t^{1/4}k_R$。小环 $L\le1$ 直接用 (7)，加长度权的和为 $O(R^{-1} k_R)$。

对 $L\ge1$ 取 $t=t_0/(4 L^2)$。由 (7)，低概率部分乘长度权后每环至多 $C R^{-1}L^{1/2} k_R$。高概率部分令 $f(\lambda)=(b_+d,z(\lambda))$，则正长度上分布地有
$$
       -f''+(1+2/\lambda^2)f
                           =-\lambda^{-2}(\mathcal A b_+d,z).
$$
这是 $z$ 的局部调和方程，$Cb_+ d=0$ 由联络型的乘子对易与 $Cd=0$。取 $\eta_L$ 为分割窗，对 $\lambda^{s-1}\eta_L$ 作两次分部，得
$$
  \left|\int\lambda^{s-1}\eta_L f\,d\lambda\right|
     \le C L^{s-3}\int_{L/2}^{2L}
                     \big(|f|+\|\mathcal A b_+d\|
                                   \|\mathbf1_{\{a\ge t\}}z\|\big)d\lambda .
$$
由 (2)，后一因子的积分至多 $C R^{-1/2}L^{-1} t^{-1/2}$。用 (6)–(7)，上式至多
$$
                  C R^{-1} L^{-1}(1+t^{-3/4}) k_R
                        \le C' R^{-1}L^{1/2}k_R .
$$
将这些环加至充分大常数乘 $\log(2R)$。更大的环直接用 $b$ 的一致有界性及 (2) 的指数尾，得
$$
       \boxed{\quad |I_R(s)|\le
          C R^{-1}\sqrt{\log(2R)}\,k_R + C R^{-3} .
               \quad}                                              \tag{8}
$$
取 $R$ 的紧段时直接放大常数。负幂 $R^{-3}$ 可换成任意固定更高负幂。

## 端点

对 $2<s<3$，
$$
 \int_0^\infty \lambda^{s-1}
            \big(d,\nu(|y|^s)z(\lambda)\big)d\lambda
         =\sigma s\Gamma(s-1)(d,\nu(X^s)u_t(s)).
$$
采用 [slit 的长度 Mellin 公式](../helicity/slit.md#传递的右边界)，奇反射波对偶数剖面无贡献。用 $c(s)=\int_0^\infty u^{-s}\psi(u)du/u>0$ 和
$$
        |y|^s=c(s)^{-1}\int_0^\infty R^s\psi(y/R)\frac{dR}{R}
$$
理解未必有界的乘子。$R<1$ 的总剖面在 $s\in[5/2,3]$ 一致有界，配长度积分无碍。$R\ge1$ 部分即 $c(s)^{-1}\int R^{s-2} I_R(s)dR/R$。固定 $s<3$ 时，(7) 在长端加 (2) 的截断已足以绝对换序，(8) 则改进了端点。设 $\delta=3-s$，因 $k_R$ 在 $dR/R$ 下平方可积，
$$
    \delta\int_1^\infty R^{-\delta}\sqrt{\log(2R)} k_R\frac{dR}{R}
                         \longrightarrow0.
$$
确实乘 $k_R$ 前的因子在这个二次空间一致有界，且在紧段趋零。先去 $k_R$ 的尾再取极限即可。由 (8) 得 (1) 首式。

[卷积端点稿 (4)](../helicity/endpoint.md) 中的 $(f+g)(\xi)$ 为此矩函数乘 $4\cos(\pi s/2)/(1-s)$。该稿从 $1<\Re s<2$ 延至 $\Re s<3$ 的步骤只用到了 $\mathbb E X^3<\infty$，其附加对数矩只在端点使用。这里以 (8) 替换该步，得到 $f+g\to0$。由该稿 (1) 的 $f+g=4p+L_+$ 和 $L_+(3i/2)=4D$ 即得 (1) 末式。

**边界。** 尚须证明一般联络下的 $p$ 与这一端点不相容，或得到其他排除。以上没有使用联合谱的单点径向波。
