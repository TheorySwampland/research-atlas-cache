# 一阶调和矩的逐轨道选择

用[中点上盖](upper.md)、[回归判据](README.md)及[调和矩 (1)](../../midpoint/harmonic.md)在 $j=1$ 的候选输入。仍取 $K_X(1)=1$。定义
$$
  \begin{aligned}
  L_X(r)&=r^{-2}I_{1,X}(r)=2\int_0^1P_X(r,w)\,dw,\\
  \widetilde K_X(r)&=\int_0^\infty s^6 e^{-s^2} K_X(rs)\,ds,\qquad
  \widetilde L_X(r)=\int_0^\infty s^6 e^{-s^2} L_X(rs)\,ds.
  \end{aligned}
$$
第一个等号后的线段公式由调和矩稿的端点消去和[回归判据末节](README.md#中点读数的另一份逼近)取 $j=1$ 取得。只用自旋二的镜奇上盖。高斯平均只在共同尺度作，不要求存在磁权概率。

## 判据

在上述输入下，若对每枚实际切线
$$
                         \widetilde L_X(1)\le0,                     \tag{1}
$$
则 Comparator C 成立。特别是逐切线 $I_{1,X}(1)\le0$ 已足够，因在 $\sigma_t X$ 上的单位读数为 $L_X(e^t)/K_X(e^t)$。按[平面剪切公式 (1)](../../midpoint/shear.md)，此特例只须证
$$
            \int_\mathbb R t^2 S_X(t;1)\,dt\ \ge\ -K_X'(1)/6 .
$$
这些符号尚未证明。

核心是对任意 $D>1/2$，$x\in\mathbb R$ 和 $\widetilde F_D(x)=e^{2Dx}\widetilde K_X(e^x)$ 有
$$
 \boxed{\quad
  \widetilde L_X(e^x)
       +\frac{e^{-2Dx}}4\frac{d}{dx}
           \left[\widetilde F_D(x)
                    -\int_0^\infty e^{-l}\widetilde F_D(x-l)\,dl\right]
                   \ \ge\ 0 ,
 \quad}                                                             \tag{2}
$$
在每枚非固定切线严格。这里比较维数只用一份幂权的短距离积分。

## 正型的平均

沿用[上盖稿 (3)–(5)](upper.md)的 $f_a,G_{a,T},\delta=D-1/2$。写 $\rho=\rho_X$，定义
$$
 \begin{aligned}
   E_D(a,b;\rho)&=
        \int_0^\infty\langle G_{a,T},G_{b,T}\rangle_{L^2(\rho)}\,dT
                            -\langle f'_a,f'_b\rangle_{L^2(\rho)},\\
   W_a(T)&=\mathbf1_{\{\Lambda^2\le T\}}J G_{a,T},\\
   \langle W_a,W_b\rangle
          &= E_D(a,b;\rho)+D_X(a,b).
 \end{aligned}                                                       \tag{3}
$$
$D_X(a,b)$ 是[单条线段稿](../../light/single.md)中的差。末式由 (5) 的投影分解取两个不同参数即得，内积对 $T$ 积分。所有向量可在可分子空间中取，先对 $L^2(\rho)$ 取可数稠密子集，再把像和有理端点的谱投影像一起取闭张成。由上盖稿 (4)、(6) 的估计，
$$
    \|W_a\|^2+\int\|G_{a,T}\|^2dT+\|f'_a\|^2
          \le C_D(a^{1-\delta_-}+a^{1-\delta_+}).
$$
同一估计的后两项适用于任何满足上述磁质量上盖的正测度。所有参数积分均由此和 Cauchy 不等式控制。

按单条线段式取 $a=w/(4v)$，$b=(1-w)/(4v)$，$v$ 是该式的 Laplace 变量。以
$$
    \mathcal T_r B=\frac{\sqrt\pi}2
        \int_0^\infty\!\!\int_0^\infty
           \frac{e^{-r^2/(4(a+b))}}{(a+b)^{7/2}}B(a,b)\,da\,db
$$
记变换，则 $L_X(r)=\mathcal T_r D_X$。令 $\widetilde{\mathcal T}_r=\int_0^\infty s^6 e^{-s^2}\mathcal T_{rs}\,ds$。一般的 $\mathcal T_r$ 不要求保持核正性。此处的平滑使
$$
 \begin{aligned}
   \widetilde{\mathcal T}_r\,\langle W_a,W_b\rangle
       &=\frac{\sqrt\pi\,\Gamma(7/2)}4
           \int_0^\infty\!\!\int_0^\infty
             \frac{\langle W_a,W_b\rangle}{(a+b+r^2/4)^{7/2}}\,da\,db\\
       &=\frac{\sqrt\pi}4\int_0^\infty
          q^{5/2}e^{-qr^2/4}
                      \left\|\int_0^\infty e^{-qa}W_a\,da\right\|^2dq
        \ \ge\ 0 .
 \end{aligned}                                                       \tag{4}
$$
如等号成立，则向量值 Laplace 变换在全部 $q>0$ 为零，故 $W_a=0$ 对几乎处处的 $a$ 成立。按[一处等号](upper.md#一处等号)即得纯幂及固定点。这一步不需要对两个不同尺度的 $D_X(a,b)$ 逐项定号。

## 计算参考修正

先不作 $s$ 平滑。要证
$$
 \mathcal T_{e^x} E_D(\cdot,\cdot;\rho)
     =\frac{e^{-2Dx}}4\left[
                      F_D'(x)-F_D(x)+\int_0^\infty e^{-l}F_D(x-l)dl
                       \right],                                    \tag{5}
$$
其中 $F_D(x)=e^{2Dx}K_X(e^x)$。右边就等于 (2) 所需导数的未平滑版，因积分的导数为 $F_D(x)$ 减其自身。两边均线性依赖 $\rho$。

先取 $\rho_\eta=M^{2\eta-1}dM$，$0<\eta<\min(\delta,1/4)$，令 $\beta=\delta-\eta$，$t=a+b$，$c=ab/t$，$H(t)=\Gamma(\eta)t^{-\eta}/2$。上盖稿 (3) 的 $B_a$ 满足
$$
 \int B_a(p,M) B_b(q,M)\,d\rho_\eta(M)
    = H(t)(1-4iap)^{-\beta}(1-4ibq)^{-\beta}
                           (1-4ic(p+q))^{-\eta}.
$$
直接积分，根的支取在实 $p,q$ 上从原点连续延拓。右边除以 $H(t)$ 是一份联合特征函数。取独立变量 $U,V,Z$，分别为率一、形状 $\beta,\beta,\eta$ 的 Gamma 变量。两坐标即
$$
                    S=4(aU+cZ),\qquad T=4(bV+cZ).
$$
对 (3) 第一项用上盖稿 (4) 的双线性式，展开后得到
$$
 H(t)\,\mathbb E\int_\mathbb R
       \frac{(1-e^{-ipS})(1-e^{ipT})}{2\pi p^2}\,dp
               = H(t)\,\mathbb E\min(S,T).
$$
这里在零点用二阶矩，大端用有界分子，末式为两段区间指示函数的 Plancherel 恒等式。共同 Gamma 变量贡献 $4c\eta H(t)$，恰好被 $\langle f'_a,f'_b\rangle$ 扣去。因此
$$
         E_D(a,b;\rho_\eta)
              =4tH(t)\,\mathbb E\min(wU,(1-w)V),
                         \qquad w=a/t .
$$
对 $w$ 取两倍均匀积分，最后的期望成为
$$
          \mathbb E\frac{UV}{U+V}=\frac{\beta^2}{2\beta+1}.
$$
可由和、比变量 $U+V$、$U/(U+V)$ 的独立性直接积分。上盖稿中 $4tH(t)$ 的单条变换为 $K(r)$，故左边 (5) 为 $K(r)\beta^2/(2\beta+1)$。此时 $K(r)$ 是 $r^{-1-2\eta}$ 的常数倍，$F_D(x)$ 是 $e^{2\beta x}$ 的常数倍，代入 (5) 右边相同。

现对每个 $M>0$ 分别将两端按质量单点测度写成核，取差记为 $B(M)$。两核对 $M>0$ 连续，且在上述 $\eta$ 开区间按 $\rho_\eta$ 绝对可积。确实正紧段内的单点测度共享任取固定 $0<\eta_0<1/4$ 的质量上盖 $C T^{2\eta_0}$。相应的 (3) 估计控制 $a,b$ 积分，$G_{a,T}(M)$ 对 $T$ 的积分由上盖稿 (3) 和 $s$ 的指数衰减在质量紧段一致控制。按 $\rho_\eta$ 取绝对值再积分时直接对 (3) 内两项分别用 Cauchy 不等式和同一 $\rho_\eta$ 上盖。右侧 $K$ 及其一次导数由 Laplace 式估计。于是 $B(M)$ 的 Mellin 变换在一条非空开带全纯，在实开段为零，故由 Fourier 唯一性 $B(M)=0$ 于每个 $M>0$。再对真实 $\rho$ 积分，按同一估计许可，零质量无原子。这样 (5) 不要求谱测度有密度。对共同尺度作 $s$ 平滑，配合 (3)–(4) 即得 (2)。

## 导数与回归

令 $\widehat K_X(r)=\widetilde K_X(r)/\widetilde K_X(1)$，它仍满足归一伸缩规则。以唯一根 $\lambda(X)>1/2$ 定义
$$
   \int_0^\infty e^{-(1+2\lambda(X))l}\widehat K_X(e^{-l})\,dl=1,
   \qquad
   B(X)=2\int_0^\infty l\,e^{-(1+2\lambda(X))l}
                                      \widehat K_X(e^{-l})\,dl .
$$
根及 $B(X)>0$ 连续，论证同[中点回归 (2)](README.md#从磁二点确定比较参数)，因 $K_X(re^{-l})>e^l K_X(r)$。将 (2) 在 $x=0$ 取 $D=\lambda(X)$，得
$$
   \frac{\widetilde L_X(1)}{\widetilde K_X(1)B(X)}
                          -\frac{\dot\lambda(X)}4>0
                   \qquad\text{对每枚非固定切线}.
$$
回归论证与[中点回归 (3)–(5)](README.md#平衡平均)相同。若 C 失败，左边第一项在所选平衡测度下的平均必严格正或正负部均无穷。特别 (1) 充分。
