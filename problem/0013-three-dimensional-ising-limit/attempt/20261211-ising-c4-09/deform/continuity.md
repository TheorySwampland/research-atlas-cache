# 磁荷谱正矩的全形状最佳比连续

采用[全部正阶势与混合项 (1)、(5)](potential.md)、[指数变量后的序 (1)–(4)](ordered.md)、[弱损失截断 (1)](cutoff.md)与[弱窗的逐点势 (3)](right.md)。两层 $X,Y$ 是实际磁切线的正常数倍，假定 $K_Y\le C K_X$，不要求共同短距回返。定义
$$
     C(p)=\sup_{h\ge0,\ h\ne0}
                    \frac{M_{p,Y}(h)}{M_{p,X}(h)},\qquad
     b(p)=\frac{\log C(p)}{2p}\qquad(0<p<\infty).
$$
上确界取非负有界紧支体窗。等价地可以只取光滑窗，由固定盒上的有界密度逼近和共同谱上盖。具体地，变换 $Q(th)/t$ 收敛及 $\mu_h$ 的质量和支撑一致有界给测度弱收敛。依所引输入，$0<C(p)<\infty$。以下证明
$$
 \boxed{\quad
    b\text{ 在每个正阶连续},\qquad
    \begin{aligned}
          b(p-\epsilon)&\le b(p)+C_p\epsilon,\\
          b(p+\epsilon)&\le b(p)+C_p\epsilon^{\theta_p},
                     &&\theta_p=\min\{1/2,1/(2p)\}.
    \end{aligned}
       \quad}                                                       \tag{1}
$$
每组上盖对充分小的正 $\epsilon$ 成立，误差常数只依赖 $p$ 及统一模型界。特别在[分数幂稿 (5)–(6)](fraction.md)的共同回返假设下，$b(p)=d_{2p}$ 于 $(0,1)$，连续延至 $0$ 的值是[磁荷对数积分最佳差](bound.md)，延至 $1$ 的值为三次项最佳对数比的一半。该区间的单调性来自幂次复合。这里没有将其外推到整个正轴。

## 左侧

将 $X$ 乘以 $C(p)^{1/(2p)}$，则所有 $b(q)$ 减去 $b(p)$。下文按 $M_{p,Y}\le M_{p,X}$ 证明，最后恢复单位。记
$$
         R_p(h)=\int\big(\lambda/(1+\lambda)\big)^p\,d\mu_h,
          \qquad T_p=M_p-R_p .
$$
二者均非减，且 $0\le DR_p(h)[u]\le m(u)$ 于 $u\ge0$。对首根倒数有界的窗，直接比较单谱点，
$$
     T_p(g)\le C_{p,A} R_{p+1}(g)
                          \qquad(F(g)^2\le A).                      \tag{2}
$$
因比值为 $(1+\lambda)[(1+\lambda)^p-1]/\lambda$，零处有有限极限。

在 $X$ 侧截断 $h=g+w$，$\ell_h^X\le\delta$ 于 $g$ 支撑，$\delta$ 固定小。由[指数变量稿 (4)](ordered.md)及[截断稿 (1)](cutoff.md)，
$$
             m(w)\le C_p R_{p+1,X}(h),\qquad F_X(g)^2\le C .
$$
故
$$
  R_{p,Y}(h)\le R_{p,Y}(g)+m(w)
      \le M_{p,X}(g)+m(w)
      \le R_{p,X}(h)+C_p R_{p+1,X}(h).                              \tag{3}
$$

对于 $0<q<p$，对 $t h$ 按 $t^{-2-2q}dt$ 积分。$R_p$ 的积分为 $a_{p,q}M_q(h)$，其中 $a_{p,q}=\int_0^\infty t^{2p-2q-1}(1+t^2)^{-p}dt$ 严格正且有限。$R_{p+1}$ 的积分为 $(p-q)a_{p,q}M_q(h)/p$，直接分部即可。于是 (3) 给 $C(q)\le1+C_p(p-q)$。这证明单位变换下的左侧上盖。

## 右侧

改在 $Y$ 侧截断，选 $\delta$ 还满足[右极限稿 (3)](right.md)。记 $B=R_{p+1,Y}(h)$。这次
$$
      m(w)\le C_p B,\qquad (P_g^Y)^*\le C,\qquad
      F_Y(g)^2\le C,\qquad T_{p,Y}(g)\le C_p B .
$$
由[全阶势稿 (5)](potential.md)及 $R_{p,Y}(h)\ge R_{p,Y}(g)$，
$$
     T_{p,Y}(h)\le M_{p,Y}(w)+C_p B+
                   C_p B^{\theta_p} M_{p,Y}(w)^{1-\theta_p}.
$$
主项用 $M_{p,Y}(w)\le M_{p,X}(w)\le T_{p,X}(h)+m(w)$。余项中只用 $M_{p,Y}(w)\le T_{p,Y}(h)+m(w)$。因此
$$
       T_{p,Y}(h)\le T_{p,X}(h)+C_p B+
                      C_p B^{\theta_p}T_{p,Y}(h)^{1-\theta_p}.      \tag{4}
$$

取 $p<q<p+1$。同样积分，$T_p$ 的积分为 $\widetilde a_{p,q}M_q(h)$，其中
$$
  \widetilde a_{p,q}
       =\int_0^\infty [1-(1+t^2)^{-p}]t^{-1-2(q-p)}dt
       =\frac p{q-p}\int_0^\infty
                    t^{1-2(q-p)}(1+t^2)^{-p-1}dt .
$$
最后一项中的积分即 $R_{p+1}$ 的相应系数。(4) 中的混合项用 Hölder，消去 $\widetilde a_{p,q}$ 得
$$
    (1-C_p(q-p)^{\theta_p})M_{q,Y}(h)\le M_{q,X}(h).
$$
恢复单位后即是 (1) 右侧。任意固定非零窗上比值连续，故上确界下半连续。两侧的上盖补足上半连续性，即得结论。

在原格或切线上固定一份毫无变化的窗并非此处的难点。本结论允许测试窗随阶数趋近而改变形状、直径和质量。仍缺少跨两层使最佳比等于固定场单位的上盖。
