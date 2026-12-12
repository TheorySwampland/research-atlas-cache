# 一次位置读数的尺度导数

Lacia，ising-02。模型取[单条长度和式](fiber.md)的三维临界 Ising 实际切线。另取[内部型 (1)、(3)](../review/internal.md)、[逐纤维调和能量 (1)](../balance/energy.md)、[完整输出 (1)–(3)](../balance/vector.md)及其候选上游。不要求角联络由算子实现。本页主式是固定切线上的双对易子计算，末节才在非固定集上积分。

## 结果

取 $p,q\ne0$，$y\in\mathbb R$。写
$$
 \begin{gathered}
    K_X(p,q;y)=\langle Z_p,\nu(y)Z_q\rangle_X=Q_X(p,y,-q),\qquad
    U_p=\mathscr R(p)N_p,\qquad N_p=\nu(p) Z,\\
    E_p(u,w)=\langle M u,M w\rangle+p^2\langle u,w\rangle .
 \end{gathered}
$$
内积第二槽线性，$\dot K_X$ 表在 $X\mapsto\sigma_s X$ 下的导数。配对也可都读其实部。则
$$
 \boxed{\begin{aligned}
       2\dot K_X(p,q;y)
         ={}&\langle Z,\nu(y)Z_q\rangle_X+\langle Z_p,\nu(y)Z\rangle_X\\
             &-p^{-2} E_p(U_p,\nu(y)Z_q)
                         -q^{-2} E_q(\nu(-y)Z_p,U_q).
 \end{aligned}}                                                     \tag{1}
$$
取[单条包络 (1)](ordinary.md)的 $W$，即对 $0<\delta<1/2$，
$$
      W(X)=\sum_{n\in\mathbb Z}e^{-\delta|n|}
                                      \sqrt{b(\sigma_nX)}.
$$
在上述参数任意紧片内，(1) 右侧四项各自的绝对值至多 $C W(X)$。令 $f(X)=F_X(1,1,1)$ 为 08 [置换稿 (1)](../../20261211-ising-c4-08-even-spectrum/permutation.md)的同号系数，$a(X)$ 为[单条长度和式](fiber.md)的剪切常数。则
$$
 \boxed{\begin{aligned}
     f^\circ(X)&=K_X(1,-1;1)=f(X)+(\ddot a(X)-\dot a(X))/4,\\
     \partial_s(f^\circ+a/2)(\sigma_sX)\big|_{s=0}
              &=-\Re E_1(U_1,\nu(1)Z_{-1}),\\
     |f(\sigma_s X)-f(X)|&\le C(1+|s|)e^{\delta|s|}W(X) .
 \end{aligned}}                                                     \tag{2}
$$
末式对所有实 $s$ 及每枚切线成立。没有假设 $f$ 自身的导数满足同一上盖。

## 双对易子与去截断

先固定 $R>0$，取 $g_R(v)=v^2/(1+v^2/R^2)$，$G_R=\mu_X(g_R)$，$A=\nu(y)=\mu_X(\alpha)$，$\alpha(v)=1-e^{iyv}$。记
$$
          \Gamma_{R,\alpha}=\mu_X(g'_R\alpha')
                                          -\mu_X(g'_R)\mu_X(\alpha').
$$
由内部型 (1) 分别对实部和虚部使用 $[G_R,[M^2,A]]=2\Gamma_{R,\alpha}$，得
$$
    E_p(G_R Z_p,A Z_q)+E_q(A^* Z_p,G_R Z_q)
                          =2\langle Z_p,\Gamma_{R,\alpha}Z_q\rangle .
                                                                    \tag{3}
$$
具体地，先用[调和截断稿 (4)](../harmonic.md#调和近似)的 $u=Z_{p,\epsilon}$、$w=Z_{q,\epsilon}$。双对易子展开为
$$
 \begin{aligned}
     2\langle u,\Gamma_{R,\alpha}w\rangle
       ={}&\langle M G_R u,M A w\rangle
                              +\langle M A^*u,M G_R w\rangle\\
          &-\langle A^*G_R u,M^2w\rangle
                              -\langle M^2u,A G_Rw\rangle .
 \end{aligned}
$$
后两项以 $-q^2w,-p^2u$ 代替 $M^2w,M^2u$。源误差均为 $O_{p,q,y}(\epsilon)$，因为每个源的范数至多 $C\epsilon^{-5/2}$，支在 $\Lambda\le C\epsilon$，另外一槽至多 $C\epsilon^{-1/2}$，两乘子在源带的乘积至多 $C_y\epsilon^4$。剩余标量项可调换 $p^2,q^2$，因 $A$ 与 $G_R$ 对易。调和近似的图收敛逐个用于 $G_R,\Re A,\Im A$。右侧协方差至多 $C_y\Lambda^2$，由 $|g'_R|\le2|v|$ 及 $|\alpha'(v)-\alpha'(0)|\le y^2|v|$ 得到。它在固定 $R$ 下也有界，所以可照[逐纤维能量](../balance/energy.md#单纤维调和估计)通过近似，得到 (3)。

再令 $R\to\infty$。$G_R Z_p\to\kappa Z_p$ 在普通范数强收敛，在质量一阶图内弱收敛，后者只用调和能量的一致上界及闭性。$G_R Z_q$ 同理。另一侧的 $A Z_q,A^* Z_p$ 在质量一阶图内固定，故两配对均有极限。$\Gamma_{R,\alpha}$ 在位置概率的交换表示内逐谱趋于 $2\mu_X(v\alpha')=2y\partial_y A$，用零质心。$C_y\Lambda^2$ 由 $\Lambda Z_p,\Lambda Z_q$ 支配。于是
$$
   4y\partial_y K_X
        =E_p(\kappa Z_p,\nu(y)Z_q)+E_q(\nu(-y)Z_p,\kappa Z_q).
                                                                    \tag{4}
$$
此处 $y$ 微分在 $y=0$ 也合法，因扣去一阶矩后 $|\partial_y\nu(y)|\le |y|\Lambda^2$。上述论证未将两个各自仅弱收敛的图向量同时放在一个内积中。

## 两个输入的微分

用[完整输出 (3)](../balance/vector.md)，
$$
       \kappa Z_p=2p^{-2}(U_p-W_p),\qquad
              W_p=\frac{p^2}{M^2+p^2}(v_p-2p v'_p).
$$
这里的 $W_p$ 是有理波，须与无下标的包络 $W(X)$ 区别。因 $W_p\in\operatorname{Dom}M^2$，
$$
 \begin{aligned}
   p^{-2} E_p(W_p,\nu(y)Z_q)
      &=\langle v_p-2p v'_p,\nu(y)Z_q\rangle\\
      &=\langle Z,\nu(y)Z_q\rangle-K_X+2p\partial_p K_X.
 \end{aligned}
$$
另一槽同样处理。用[单切线伸缩](../balance/ward.md)有
$$
      K_{\sigma_sX}(p,q;y)=e^s K_X(e^{-s}p,e^{-s}q;e^{-s}y).
$$
因此 (4) 正好给 (1)，三个参数的导数所需的连续性由有理波及二阶矩上盖得到。

## 上盖和同号系数

在位置谱的二幂段上按[包络 (4)](weight.md#逐条切线的包络)估计 $\|\mathbf1_{L\le\Lambda<2L}Z\|$，得
$$
          0\le B_X(p)=\langle Z,\nu(p)Z\rangle_X\le C W(X)^2
$$
对 $p$ 的紧段一致。确实每段至多 $C\min(1,L^2)L^{-1}\langle L\rangle_\delta^2 W(X)^2$，$\delta<1/2$ 即可。横反射使读数实。由[逐条调和能量 (1)](../balance/energy.md)换元，$E_p(U_p,U_p)=E_p(N_p,N_p)\le2p^2 B_X(p)$。另两项 $\nu(y)Z_q$ 与 $\nu(-y)Z_p$ 的图范数一致有界。对实、虚部各用[调和式 (1)](../harmonic.md)，导数方差由 $C_y\Lambda^2$ 控制，且 $p,q$ 离零。因此 (1) 中的能量项为 $O(W)$。其余两项用 $Z_p=Z-v_p$ 及 $N_y$ 的单条上盖即得。

在 $p=1,q=-1,y=1$，两枚无质量权读数均为
$$
       B_X(1)-\langle v_1,N_1\rangle_X=-\dot a/2
$$
由横反射及[逐条配对 (2)](fiber.md)。反射交换两枚能量项的实部。08 特解此时为
$$
           D_X\left[\frac{M^2(M^2-3)}{4(1+M^2)^3}\right]
                             =\frac{\ddot a-\dot a}4
$$
按[单条稿 (3) 后](fiber.md)的有理分母即得。故有 (2) 前两行。由 $|\dot a|+|\ddot a|\le C W$ 和 $W(\sigma_sX)\le C e^{\delta|s|}W(X)$，沿流积分即得末行。

## 全轨道的有限等式

取[回归平衡 (1)、(7)](../balance/return.md)的 $m$，只用 $\int\sqrt b\,dm<\infty$。于是 $\int W\,dm<\infty$。再用[位置核连续性 (1)](continuity.md)，回归平衡允许 $\int\dot K_Xdm=0$。故对每个 $p,q\ne0$ 和实 $y$，
$$
 \boxed{\begin{aligned}
   &\int_S \left(p^{-2}E_p(U_p,\nu(y)Z_q)
                  +q^{-2}E_q(\nu(-y)Z_p,U_q)\right)dm\\
   &\hspace{25mm}=Q(q,y)+Q(p,-y),\\
   &\int_S \Re E_1(U_1,\nu(1)Z_{-1})dm=0 .
 \end{aligned}}                                                     \tag{5}
$$
右侧为[双动量核稿](kernel.md)的 $Q$，取 $Q(p,0)=0$。左边各项独立绝对可积。特别第二行等号后面两枚是不同符号的读数，不把它们当作同一个核值。最后一行也可从 (2) 和 $\int\dot a\,dm=0$ 得到。

另外 $f\circ\sigma_s-f$ 自己绝对可积，且平均为零。由 (2) 给出可积性，$f^\circ$ 的连续性和有理特解的连续性保证可用回归平衡 (2)。因此[三动量稿](triple.md)中同号对角平衡也可以用普通支配收敛，无须另选[平衡中心窗](balance.md)。

**边界。** (5) 末式的可积量是一个交叉项，本页未证明其符号。未从它推出 $B=0$。
