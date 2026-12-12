# 三维升温 Ising 薄膜压力的完整双粒子项

取[实际短周压力 (1)](hot-film.md)、[奇扇区壳 (1)–(2)](odd-shell.md)、[密度差 (1)–(2)](density-shift.md)及[含端点的相移公式 (1)](trace-end.md)和各自前提。原格先在精确临界取同一条欧氏不变的磁切线 $X$，实际模型是 $J_R=\beta_c-t\lambda_R/(3R^3)$，$t>0$，零场，取同列极限。记其最低质量为 $m=m_X(t)$。这不是临界真空本身的热迹。无须 D、E 或 C。

令 $\vartheta(M)=\sum_{n\in 2\mathbb Z}\delta_n(M)/\pi$ 为[实际静心系总相移 (1)](delay.md)。存在 $b,\eta>0$，使
$$
 \boxed{\quad
     p_t^+(2L)-p_t^+(L)-p_t^-(L)
           =-\frac1\pi\int_{2m}^{2m+b}
                           M e^{-LM}\vartheta(M)\,dM
                     +O(e^{-(2m+\eta)L}).
                     \quad}
 \tag{1}
$$
等价地，单份压力也有
$$
 \boxed{\begin{split}
     p_t^\zeta(L)
         ={}&\zeta\sum_{\mu\in\mathcal M^-,\,\mu\le2m}
                            d_\mu b_\mu(L)
                         +\tfrac12 b_m(2L)\\
            &+\frac1{2\pi}\int_{2m}^{2m+b}
                           M e^{-LM}\vartheta(M)\,dM
                      +O(e^{-(2m+\eta')L}),\qquad\zeta=\pm1 ,
 \end{split}}
 \tag{2}
$$
某个 $\eta'>0$，$b_\mu(L)=(\mu+1/L)e^{-\mu L}/(2\pi L)$。其中 $\mathcal M^-$ 是**奇**质量集合，$d_\mu$ 为重数，$d_m=1$。角相移之和按正负频率计重。此结果把[逆对数式 (1)–(4)](virial.md)提升到严格指数余项，允许读取阈值的每一个固定阶幂次。未主张余项已到三粒子阈值，也未在非弹性区使用相移公式。

## 逐动量的改变变量

从[低能谱差 (2)](density-shift.md)及[端点式 (1)](trace-end.md)，需算
$$
    -2\int\frac{d^2K}{(2\pi)^2}
        \int_{E_*}^\infty \psi(E)e^{-LE}
                    \partial_E\vartheta\!\left(\sqrt{E^2-|K|^2}\right)dE .
$$
支撑在小的真实动量域内，故不读其它动量像。先换 $M=\sqrt{E^2-|K|^2}$，导数和 Jacobian 消去。由[相移导数 (2)](delay.md)，绝对可积性允许交换两积分。取 $b$ 足够小，使 $2m\le E\le2m+2b$ 上 $\psi=1$。只留 $M\le2m+b$，再将 $\psi$ 换成一并将 $K$ 取遍整平面，所添部分的 $E$ 离 $2m$ 有固定正距，极坐标估计只损失严格指数余量。因
$$
          \int_{\mathbb R^2} e^{-L\sqrt{M^2+|K|^2}}
                        \,\frac{d^2K}{(2\pi)^2}
                      = b_M(L),
$$
原式为 $-2\int_{2m}^{2m+b} b_M(L)\vartheta'(M)\,dM$，至同样的误差。$\vartheta(2m+)=0$，$\partial_M b_M(L)=-M e^{-LM}/(2\pi)$，积分分部即得 (1)。

## 回到单份配分

由[大周第一项 (3)](second.md)，$p_t^+(2L)=b_m(2L)$ 至严格高于 $2m$ 的指数误差。由[奇压差 (2)](odd-shell.md)，选定 $M_0\in(2m,3m)$ 且 $(2m,M_0)$ 内无奇壳，压力半差为 (2) 第一项去掉 $\zeta$ 后的量，至同种误差。这样的 $M_0$ 由局部有限性存在，不需要预设 $2m$ 处无奇壳。由 (1) 的半和及该半差得 (2)。

核查首项符号。令 $x=M-2m\downarrow0$，则 $\vartheta(2m+x)\sim-1/\log(m/x)$，由[零次角振幅 (1)–(2)](repulsive.md)。代回 (1) 给 $2m e^{-2mL}/(\pi L\log(mL))$，与[直接取前向双极点](hankel.md)相同。这里用完整角相移而非前向角核，二者在非首阶不可直接互换。
