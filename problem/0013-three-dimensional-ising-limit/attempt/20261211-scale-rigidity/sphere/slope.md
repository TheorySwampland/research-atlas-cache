# 用二点斜率吸收单距离比较的角平均

采用[单距离 (1)–(4)](angle.md)、07 [两份开方权 (1)–(2)][optimum]、[长度投影 (1)](project.md)、[预解比较 (1)](weight.md)及各自候选前提。受 t16w [中点过去尺度的根][root]启发。下文的核同时涉及较大和较小距离，因而另取一份根。本页只在固定起始切线上取极限，不要求不同起始切线间的统一大推进。

## 一项标量和它的轨道导数

令 $A$ 为 $t$ 在 $[0,\pi/2]$ 均匀时 $z=\log(2\cos t)$ 的分布，均值为零。令
$$
   k(y)=
      \begin{cases}
        A((y,\infty)),& y>0,\\
        -A((-\infty,y)),&y<0,
      \end{cases}\qquad
   U_X(\gamma)=\int e^{\gamma z}K_X(e^z)\,A(dz).
$$
任一实际切线 $K_X(1)=1$。$k$ 在正向支于 $[0,\log 2]$，负端为 $O(e^y)$，$\int k=0$。记
$$
    M_X(\gamma)=\int k(y) e^{\gamma y}K_X(e^y)\,dy,\qquad
    M_X(\nu(X))=0,\qquad a(X)=M_X'(\nu(X)).
$$
则 $\nu$ 连续，落在 $(1,\infty)$ 的固定紧段内，$a$ 连续且一致离零。沿 $X_{[\exp x]}$ 的导数记为点号，有
$$
               \boxed{\quad U_X(\nu(X))=1-a(X)\dot\nu(X).\quad}    \tag{1}
$$

确实 $M'_X>0$ 由 $yk(y)\ge0$ 及两侧严格性。$R K_X(R)$ 是非零正质量谱的 Laplace 变换，严格下降，故 $M_X(1)<0$。大正参数时正半轴的固定小段压倒负半轴。统一滑动幂、$|R K_X'(R)|\le C K_X(R)$ 及紧性给连续性、共同界与微分换序。对固定 $\gamma$，将 $f(y)=e^{\gamma y}K_X(e^y)$ 代入
$$
    \int f(z)A(dz)-f(0)=\int k(y) f'(y)\,dy .
$$
在根处，右边恰为固定参数下 $M_{X_{[\exp x]}}(\gamma)$ 在零点的导数，因归一项的导数乘上 $M_X(\gamma)=0$。隐式微分给 (1)。

若 C 失败，在 02 [回归平衡][balance]的同一伸缩不变测度 $m$ 下有
$$
                 \dot\nu\in L^1(m),\qquad \int\dot\nu\,dm=0 .       \tag{2}
$$
确实在根处可减去 $\gamma+Q'_X(0)$，使 (1) 对应的 $M$ 导数中只余 $Q'_X(y)-Q'_X(0)$，$Q_X(y)=\log K_X(e^y)$。02 [二点导数包络 (3)][envelope]以 $C e^{\epsilon|y|}H(X)$ 上盖，$\epsilon>0$ 任意充分小，$H$ 有界且可积。固定阶导数上界及 $k$ 的尾给 $|\dot\nu|\le C H$。再用 02 [端点平衡 (6)–(7)][return]即得 (2)。

## 一份固定起始点的损失

给定 $X$，取 $L\downarrow0$，$Y=X_{[1/L]}$，$\theta=\sqrt{1-L^2}$，$h=\sqrt{1+L^2}-1$。用[单距离稿 (1)](angle.md)的记号写
$$
    p_L(Y)=\frac{|\langle u_h,z_L\rangle|^2}{K_Y(L)},\qquad
    s=1-\theta .
$$
取 $Y\to Y_*$，$\lambda_Y\to d$，$b(Y_*)\ne0$ 的列，满足[磁零点稿 (1)](residue.md)的历史上盖。这里该稿的起始切线为 $X'=X_{[1/\sqrt2]}$，因 $l_s=L/\sqrt2$。令 $E(X)=E_X(1)$ 为 02 [全重数平方 (1)][variance]。则有统一 $c>0$，
$$
 \boxed{\quad
   \liminf_{L\to0} [1-p_L(Y)]
      \ \ge\ a(X)\dot\nu(X)+c\big[E(X)+(d-\nu(X))^2\big].
        \quad}                                                      \tag{3}
$$
更强地，可把 $E(X)$ 换成 $V_X(\nu(X))$，见[投影代价 (1)](detect.md)。后者在每个非固定点都严格正，未要求 $E(X)$ 逐点严格。只有下极限沿指定列，常数不涉及该列的历史上盖。

## 保留两份权的投影代价

先取任意比较参数 $\gamma$，它和 $d$ 共用一份固定的 $(1,\infty)$ 内紧段。取实现 $p_L$ 上极限的一列，再取弱极限 $Z$ 和长度截断 $C_S$。由[正高度比较 (2)](angle.md)及
$\mathcal P_Y(s)=[4(1-s/2)]^{\lambda_Y} K_{X'}(\sqrt2)\|Z_\epsilon\|^2$，
$$
    \limsup p_L(Y)\le r:=
               \frac{|b(Y_*)|^2}{4^d K_{X'}(\sqrt2)\|Z\|^2}.
$$
分母非零由磁零点求值。记 $w_\gamma=w_{\gamma,\sqrt2}$，$w_d=w_{d,\sqrt2}$。07 稿 (1)–(2) 给
$$
 \begin{aligned}
    r\,J_{d,\gamma}&\le U_X(\gamma),\qquad
    J_{d,\gamma}=
      \frac{\Gamma(d+1/2)\Gamma(\gamma+1/2)}
           {\Gamma((d+\gamma+1)/2)^2}\ge1+c(d-\gamma)^2,\\
    \frac{\left|\int\sqrt{w_\gamma w_d}\,
               \langle I F_S^{(\gamma)},C_S\rangle\,dS\right|^2}
         {\int w_\gamma\|I F_S^{(\gamma)}\|^2dS
            \int w_d\|C_S\|^2dS}
                     &=\frac{r J_{d,\gamma}}{U_X(\gamma)} .
 \end{aligned}                                                      \tag{4}
$$
这里 $I$ 及长度属于 $X'$。角积分换单位时使用 $\mathcal J_\gamma(X')=K_{X'}(\sqrt2)U_X(\gamma)$。设 $D=U_X(\gamma)-r\ge0$，则 $(d-\gamma)^2\le C D$，因为 $U_X(\gamma)$ 一致离零且 $J_{d,\gamma}$ 有界。取第二槽的正交投影系数 $\zeta$ 使
$$
       R_S=I F_S^{(\gamma)}-\zeta\,b_S C_S,\qquad
       b_S=\sqrt{w_d(S)/w_\gamma(S)}
$$
的 $L^2(w_\gamma\,dS)$ 范数最小。由 (4) 有 $\int w_\gamma\|R_S\|^2\,dS\le C D$。

对 $0<T<S$ 令 $P_T=\mathbf1_{\Lambda\le T}$，$b_{ST}=b_S/b_T$。截断相容性给
$$
  P_T IF_S^{(\gamma)}-IF_T^{(\gamma)}
      = P_T R_S-b_{ST} R_T+(b_{ST}-1)IF_T^{(\gamma)} .
$$
比例 $b_{ST}=[(2+S^2)/(2+T^2)]^{(\gamma-d)/2}$ 可能无界，但
$$
 \sup_T \int_T^\infty w_\gamma(S)b_{ST}^2\,dS\le C,\qquad
 \sup_T \int_T^\infty w_\gamma(S)|b_{ST}-1|^2dS\le C(\gamma-d)^2.
$$
确实增长至多 $(1+S)^{(\gamma-d)_+}$，第二式按指数差再付 $C\log(2+S)$，平方后无穷端的幂为 $-2\min(\gamma,d)<-2$。再积分 $w_\gamma(T)dT$ 得
$$
                 V_{X'}(\gamma)\le C D .
$$
固定倍率 $1/\sqrt2$ 的伸缩使 $V_{X'}(\gamma)\asymp V_X(\gamma)$。具体地，质量窗 $F_S^{(\gamma)}(c m)=c^{1-\gamma}F_{cS}^{(\gamma)}(m)$，长度阈值相应换为 $cS$。这是同一网的单位换元，亦可由光向二次位置荷 $b(Y^2+\Lambda^2)$ 换元读出。两份权在定倍下可比，且 $K_X(c)$ 一致离零。若只用 $E$，也可直接对[预解比较 (1)](weight.md)取固定参数 $q$ 对应此倍率，该稿 (2)–(4) 的估计在每个正紧段一致。

因此
$$
        U_X(\gamma)-\limsup p_L(Y)
                  \ge c\big[(d-\gamma)^2+V_X(\gamma)\big].          \tag{5}
$$
代 $\gamma=\nu(X)$，用 (1) 和预解比较即得 (3)。这一步在长度截断内保留近取等的误差，不只利用 Gamma 函数的严格凸性。

[optimum]: ../../20261211-ising-c4-07-radial-comparison/ground/optimum.md
[root]: ../../20261211-conformal-locality/escape/length/README.md
[balance]: ../../20261211-ising-c4-02-entropy/front/balance.md
[variance]: ../../20261211-ising-c4-02-entropy/front/variance.md
[envelope]: ../../20261211-ising-c4-02-entropy/glide/average.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
