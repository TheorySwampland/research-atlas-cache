# 弦长收缩下的零点积分次序

沿用[弯曲比较 (1)–(5)](bend.md)，$0$ 是展开的一端，$1$ 是收短弦的一端。假定 $h$ 有界非负、非零且分片 Lipschitz。以下使用的滑动磁幂与奇异源传递同前稿，实际切线 $X$ 固定。

## 每条弧的强场主项

对任意紧光滑平面嵌入曲线 $\gamma$ 上的 $\mu=\gamma_\#(h(u)\,du)$，取弧长参数。允许光滑闭曲线及分离的有限族。写 $W_\gamma(\lambda)=-\log\widehat Z_X(\sqrt\lambda;\mu)$，$P_X$ 如[直线压强 (1)](pressure.md)。则
$$
      W_\gamma(\lambda)=\int P_X(\sqrt\lambda\, h(u))\,du+O_{\gamma,h}(\lambda),
                     \qquad \lambda\to\infty .                      \tag{1}
$$
对固定平面内的曲线即可。切成有限小段，令每段的切向角 $\psi(u)$ 的变幅不超过 $\pi/3$。将一小段的切向写成 $(\cos(\theta\psi),\sin(\theta\psi))$，积分给从直线到原段的弧长参数运动。弦长平方为相应两重积分中的 $\cos(\theta(\psi(u)-\psi(v)))$ 的积分，故随 $\theta\in[0,1]$ 非增且弦长下盖一致。由[弯曲 (2)](bend.md)，每小段的 $W$ 与同样密度的直线值相差 $O(\lambda)$。段间交叉二次项有限，相互作用由 GHS 不超过这份二次项。加上[直线有号窗 (3)](pressure.md)即得 (1)。

由直线压强的严格超二次、次四次上盖，这些曲线仍满足
$$
        \lambda=o(W_\gamma(\lambda)),\qquad W_\gamma(\lambda)=o(\lambda^2).
$$
照[直线零点 (6)](pressure.md)的原点质量论证，每条曲线的零点表 $a_j=y_j^{-2}$ 均满足
$$
        W_\gamma(\lambda)
             =\sum_j[\lambda a_j-\log(1+\lambda a_j)],
            \qquad\sum a_j^2<\infty,\quad \sum a_j=\infty .         \tag{2}
$$
本页首段的证明仅对**平面曲线**作出，没有假设一般扭曲空间曲线可用平面逐边公式。

## 正密度与精确质量

写 $a_{ij}=y_{ij}^{-2}$ 为第 $i$ 端的零点逆平方表，令 $E_1(u)=\int_u^\infty e^{-v}\,dv/v$。则
$$
 \boxed{\quad
     B(s)=\sum_j E_1(s/a_{1j})-\sum_j E_1(s/a_{0j})\ge0
           \quad(s>0),\qquad \int_0^\infty B(s)\,ds=\Delta .
       \quad}                                                       \tag{3}
$$
更精确地，
$$
           C(\lambda)=\lambda\int_0^\infty e^{-\lambda s} B(s)\,ds .
                                                                    \tag{4}
$$
因两份 $\sum a_{ij}$ 都发散，(3) 的积分不应换为未加说明的两个发散和之差。

事实上每份 $H_i(s)=\sum_j E_1(s/a_{ij})$ 在 $s>0$ 局部一致收敛且连续，在无穷端指数下降，$\int_0^\infty s H_i(s)\,ds=\tfrac12\sum_j a_{ij}^2$。按 (2)，
$$
      W_i(\lambda)/\lambda
        =\int_0^\infty(1-e^{-\lambda s})H_i(s)\,ds .
$$
此处可先对单根交换 $s,v$ 积分，得到 $a-\lambda^{-1}\log(1+\lambda a)$，再非负求和。另一方面，[弯曲 (2)](bend.md)及完全单调函数的 Laplace 表示给 $C(\lambda)/\lambda=\int e^{-\lambda s}d\omega(s)$，其中正测度 $\omega$ 质量 $\Delta$，无原点原子。因此
$$
  \int(1-e^{-\lambda s})\,d\omega(s)
             =\int(1-e^{-\lambda s}) B(s)\,ds .
$$
对 $\lambda>0$ 微分，比较 $s e^{-s}$ 乘两份测度的 Laplace 变换。二者为有限测度，变换唯一性及无原点质量给 $d\omega=B(s)ds$，从而 (3)–(4) 成立。若 $\Delta>0$，$B$ 在正半轴实解析且不恒为零，故只可在离散点处消失。

## 积分矩

对每个 $\zeta>0$，
$$
   \int_0^\infty s^{\zeta-1} E_1(s/a)\,ds
                                  =\frac{\Gamma(\zeta)}{\zeta}a^\zeta .
$$
两端幂和各自收敛时，(3) 使每个此类幂和随弯曲非减，$\Delta>0$ 时严格增加。由 (1) 和 $W_\gamma(1/a)\gtrsim\#\{j:a_j\ge a\}$，各自收敛至少可取 $\zeta>1/(2-2\beta)$。即使个别和发散，对所有 $\zeta\ge1$ 也有以共同截断定义的有限差
$$
 \lim_{\epsilon\downarrow0}\frac{\zeta}{\Gamma(\zeta)}
           \int_\epsilon^\infty s^{\zeta-1} B(s)\,ds\ge0 .
$$
此处的 $\zeta=1$ 恰给有限方差差 $\Delta$。这些次序尚未给不同切线之间的比较，也未断言每一枚根分别同序。
