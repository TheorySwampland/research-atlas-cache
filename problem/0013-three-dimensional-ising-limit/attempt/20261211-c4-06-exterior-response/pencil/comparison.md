# 奇剪切的正损失与整锥的模作用

Lacia，ising-06，v2，2026-12-12 08:43 UTC。模型为题定三维最近邻临界零场无限自由态。取 [02 回归平衡](../../20261211-ising-c4-02-entropy/balance/return.md)（25bde457）的伸缩不变正 Radon 测度 $\mathfrak m$，允许总量无穷。用[奇部压力 (1)–(3)](pressure.md)（63156444）、02 [长度核 (1)–(2)](../../20261211-ising-c4-02-entropy/infinite/kernel.md)（2f0b0eed）及[单零槽条带](../../20261211-ising-c4-02-entropy/pencil/axis.md)（742a8b87）。另用 07 [单纤维支撑 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)（28d9ba12）、08 [截锥模群 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/parabola.md)（a57778a6）、07 [整锥图极限](../../20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限)（9a805e07）及其候选上游。截锥内部二阶量按 [08 识别](../../20261211-ising-c4-08-even-spectrum/ward/equality.md)取 $\kappa=\Lambda^2$。本稿的右端只积分正损失，完整用法见[剪切整锥等号排除](subnet.md)。

## 结论

写 $K(s)=P_-(s)-P_+(s)$ 为[奇部压力 (3)](pressure.md#总量可无穷的压力核)的偶核。按 02 单零槽条带稿，
$$
   K(s)=\int e^{is\xi}d\tau(\xi),\qquad
   d\tau\ge0,\qquad
   \int_{|\xi|\le R} e^{\pi|\xi|}d\tau(\xi)\le C R^9\quad(R\ge1).
$$
$\tau$ 实偶，公式对 $|\Im s|<\pi$ 仍成立。假定存在一对 $0<d_1<d_2$ 使
$$
      \liminf_{R\to\infty}
                R^{-2}\int_{d_1R\le|\xi|\le d_2R}e^{\pi|\xi|}\,d\tau(\xi)=0 .
                                                                    \tag{1}
$$
那么对 $\mathfrak m$ 几乎处处的实际切线 $X$，其奇剪切列 $J_{w,X}$ 的像包含在整未来锥的标准部分，且此列的质量谱必为常数乘 $dM$。在
$$
      p=a n+b\bar n+k e,\qquad 2ab=M^2+k^2,\qquad b>0,\quad M>0
$$
中，$D_{+,X}$ 为该标准部分的 $-\log\Delta/(2\pi)$，有
$$
    \boxed{\quad
       e^{itD_{+,X}}J_{w,X}F
             =J_{w,X}F_t,\qquad F_t(b,k,M)=e^t F(e^t b,e^t k,e^t M)
                   \quad(t\in\mathbb R).
            \quad}                                                  \tag{2}
$$
外部测度为 $db\,dk/b$，$F$ 可取任意内部质量及 $b$ 离零的光滑紧支函数。由 Poincaré 协变，同式给出整份无迹剪切的几何伸缩。这里在**一枚切线的 Hilbert 空间内部**得到 (2)，没有在此之前假设该枚切线的场律有几何伸缩，也不需要 $\int D_X([0,1])\,d\mathfrak m(X)<\infty$。

特别，较强的
$\liminf_{\epsilon\downarrow0}\epsilon^2 K(i(\pi-\epsilon))=0$
也足以得到 (2)，因为可取 $d_1=1/2,d_2=1$，实偶性给
$$
           \int_{|\xi|\le R} e^{\pi|\xi|}d\tau
                        \le 2e K(i(\pi-1/R)).
$$

## 逐条位置投影的正平方

写 $\mathcal S$ 为归一正弦酉变换，$\sigma=\sqrt{\pi/2}$。取长度测试 $f$，定义
$$
 \begin{aligned}
   V_X f &= J_{w,X}\mathcal S f,\qquad
   D_X(f;u)=\mathbf1_{\{\Lambda\le u\}}V_X(\mathbf1_{r>u} f),\\
   \mathscr L_X(f)&=2\int_0^\infty u\|D_X(f;u)\|^2du,\qquad
   \mathscr L(f)=\int\mathscr L_X(f)\,d\mathfrak m(X).
 \end{aligned}
$$
第一行里的 $r$ 是参考长度，$D_X(f;u)$ 为向量，$dD_X(M)$ 仍表奇剪切谱。先取指数函数 $f_p=\sigma e^{-p r}$ 及其有限复线性组合，之后允许闭半轴上任意光滑迅降 $f$。此处使用 $\mathcal S$ 的连续代表。对分段光滑且有有限变差的输入，
$$
    |\mathcal S f(M)|
       \le C\min\big(\|f\|_1,(\operatorname{Var} f+|f(0)|)/M\big).
$$
故按 $D_X([0,L])\le C L$ 可分带求和。以支在 $(0,u)$ 的光滑函数逼近，保持一次范数与变差有界，即得 $V_X(\mathbf1_{r\le u}f)$ 只支在 $\Lambda\le u$。这给出
$$
   \mathscr L_X(f)
       =2\int_0^\infty u\|V_X(\mathbf1_{r>u}f)\|^2du
           -\|\Lambda V_X f\|^2 .                                   \tag{3}
$$
两项在单纤维上均有限，因尾段的变差和一次范数迅降。式 (3) 不要求在该纤维上有参考等距。

本节要证
$$
 \boxed{\qquad
      \mathscr L(f)=
          \int\left|\int_0^\infty r^{1/2+i\xi} f(r)dr\right|^2
                        \frac{d\tau(\xi)}
                            {2\sigma^2|\Gamma(3/2+i\xi)|^2}.
        \qquad}                                                     \tag{4}
$$
相比 [02 单列 Mellin 平方差](../../20261211-ising-c4-02-entropy/mellin.md#精确的平方差)，这里先对未平均的实谱做截断平方，未把可能无穷的整列当成有界嵌入。

将 (3) 实极化到 $f_p,f_q$。右侧首项是 $dD_X(M)$ 对
$$
     2\int_0^\infty u A(p,u,M) A(q,u,M)du,\qquad
        A(p,u,M)= e^{-pu}\frac{M\cos(Mu)+p\sin(Mu)}{M^2+p^2}
$$
的积分。由 $u e^{-zu}$ 积分为 $z^{-2}$，这是关于 $M^2$ 的真分式，其分母只含 $M^2+p^2,\ M^2+q^2,\ M^2+(p+q)^2/4$ 的幂。对平坦的 $dM$ 积分，用正弦等距或直接分部，给出与下式相同的数值，
$$
        \int_0^\infty
           \frac{4M^4}{(M^2+p^2)^2(M^2+q^2)^2}\,dM .
$$
故 (3) 的实极化与 $j_X(p,q)/2$ 相差一个杀掉平坦谱的有理积分。由[奇部压力的绝对可积性](pressure.md#总量可无穷的压力核)的合并分母证明，此差属于 $L^1(\mathfrak m)$。由 02 双动量核的中心窗公式 (2)，差的积分为零。于是
$$
           \mathscr L(f_p,f_q)
              =\frac{K(\log(p/q))}{2(pq)^{3/2}} .
$$
实结构给出的配对均为实数，因而可以复极化。$f_p$ 的 Mellin 积分是 $\sigma p^{-3/2-i\xi}\Gamma(3/2+i\xi)$，即证 (4) 于指数线性组合。

补充延拓细节。光滑迅降的 $f$ 可在闭半轴的 Schwartz 拓扑中以 $e^{-nr}$，$n=1,2,\ldots$ 的有限组合逼近。先截去大端，令 $x=e^{-r}$，则 $f(-\log x)/x$ 在 $[0,1]$ 光滑。对所需的有限阶导数同时作多项式逼近，再乘回 $x$，得到所有所需的有限个半范数。取对角序列即可。(4) 的右端在此拓扑连续，因 Mellin 积分用 $r\partial_r$ 分部得任意逆幂，而
$$
        |\Gamma(3/2+i\xi)|^2=\pi(1/4+\xi^2)/\cosh(\pi\xi).
$$
左边的 $D_X(f;u)$ 因而在整个 $2u\,du\,d\mathfrak m$ 二次空间有极限，逐 $X,u$ 的真值由变差上盖识别。故 (4) 不只是下半连续不等式。

## 振荡时间的精确换算

在单纤维对任意上述 $f$，有
$$
 \boxed{\quad
   \int_\mathbb R
      \frac{\|e^{-iv\kappa} V_X f - V_X(e^{-iv r^2} f)\|^2}{v^2}dv
                    = 2\pi\mathscr L_X(f).
       \quad}                                                       \tag{5}
$$
确实，利用 $e^{-iv r^2}-1=-iv\int_0^r 2u e^{-iv u^2}du$ 及对应的长度谱公式，左边差向量除以 $iv$ 恰为
$$
                  \int_0^\infty 2u e^{-iv u^2}D_X(f;u)\,du .
$$
其中 $\mathbf1_{\Lambda>u}V_X f$ 可先将输入限到 $r>u$，这使用单向支撑。换序由尾段的变差估计，或者先在有界 $M$ 段计算再去截断。令 $x=u^2$，在 $x<0$ 取零，通常的向量值 Plancherel 定理即给 (5)。这里的精确时间积分避免了以两次长度乘子作用后的普通范数代替一次加权的正平方。

取 $F(b,k,M)$ 为 (2) 中的紧支光滑测试，$L\ge1$。在每一对 $b,k$ 处用
$$
        f_L=\mathcal S\big[e^{-iL a} F(b,k,\cdot)\big],
             \qquad a=(k^2+M^2)/(2b) .
$$
先要求 $F$ 的支撑上 $M^2/b$ 的最大最小值之比严格小于 $d_2/d_1$。可依赖这枚 $F$ 选择一列 $L\to\infty$，使
$$
      L^{-1}\int \mathscr L(f_L)\,\frac{db\,dk}{b}\longrightarrow0. \tag{6}
$$
事实上 (4) 的内层 Mellin 积分为
$$
    \frac{\Gamma(3/2+i\xi)}{\sigma}
        \sin\!\left(\tfrac\pi2(3/2+i\xi)\right)
          \int_0^\infty M^{-3/2-i\xi}e^{-iL a}F(b,k,M)dM .
$$
公式可先在指数阻尼下计算，或从 $0<\Re s<1$ 的正弦 Mellin 积分延拓到 $s=3/2+i\xi$，因为质量支撑离零，原像光滑迅降。令 $M=e^x$，末项的相位为 $-L(e^{2x}+k^2)/(2b)-\xi x$，二阶导数的绝对值在支撑的固定紧区间至少 $cL$。所以积分至多 $C L^{-1/2}$，例如删去一阶导数绝对值小于 $\sqrt L$ 的区间，再在两侧各分部一次。若 $|\xi|\notin[c_1 L,c_2 L]$，其中 $[c_1,c_2]$ 的内部包含所用 $M^2/b$ 值域，且 $c_2/c_1<d_2/d_1$，则每次分部得 $(L+|\xi|)^{-1}$。常数对外部紧段一致。因而 (6) 左端至多
$$
        C L^{-2}\int_{d_1R\le|\xi|\le d_2R} e^{\pi|\xi|}d\tau + O_N(L^{-N})
                           \qquad(L=d_2R/c_2).
$$
这时 $[c_1L,c_2L]$ 包含于 $[d_1R,d_2R]$，其余部分用任意次分部和 $\tau$ 的多项式上盖。沿 (1) 的序列得到 (6)。总可以在正时间样动量上用光滑分割将任一紧支测试拆为有限枚满足该窄带要求的测试。每枚测试可独立选列，因为以下得到的整锥图不依赖子列。

## 截锥群的比较

令 $C_L=V_+\cap\{u<L\}$，在一枚实际切线上令 $K_{L,X}$ 为其模生成元，仍用上面的负对数规范。记 $B_0$ 为楔推进，$e^{itB_0}$ 在波函数上将 $b$ 换成 $e^t b$，$Y=i\partial_k$。按 08 截锥式，先平移锥顶再将推进移至左边，
$$
  e^{itK_{L,X}}
       =e^{iL a} e^{itB_0}
             e^{\,i(e^{-t}-1)Q/(2L)} e^{-iL a},
                   \qquad Q=b(Y^2+\kappa).
$$
参考空间用 $db\,dk\,dM/b$，以 $Q_1=b(Y^2+h_1)$ 置换 $Q$，其中 $h_1=\mathcal S r^2\mathcal S$，用 $K_{L,1}$ 表对应的参考生成元。由 (5)–(6)，对每个 $T>0$ 有
$$
     \int d\mathfrak m(X)\int_{-T}^T
       \|e^{itK_{L,X}}J_{w,X}F-J_{w,X}e^{itK_{L,1}}F\|^2dt
                       \longrightarrow0 .                          \tag{7}
$$
确实相同的外部酉变换可以撤去。参考的 $e^{\,i(e^{-t}-1)bY^2/(2L)}$ 也与 $J_{w,X}$ 交换，可先在 Schwartz 测试使用，再按单纤维的质量图上盖验证。剩下的平方差就是 (5) 的分子，$v=b(1-e^{-t})/(2L)$。在所用区间 $dt\le C_T L\,dv$ 且 $|v|\le C_T/L$，故 (5) 只付 $C_T/L$ 乘 $\mathscr L_X(f_L)$。这证 (7)。

参考群还有显式式子
$$
                 e^{itK_{L,1}}F
                         =e^{\,i(e^{-t}-1)Q_1/(2L)}F_t .
$$
在 $M$ 轴作奇延拓，在支于正紧 $b$ 带且关于 $k,M$ 光滑迅降的共同测试上，展开生成元
$$
   K_{L,1}=B_0+L a-\frac1{2L}e^{iL a}Q_1e^{-iL a}
     =-i(b\partial_b+k\partial_k+M\partial_M+1)-Q_1/(2L).
$$
右边的显式群在该测试族上有相同导数，且保持此族，所以逐向量微分即证。于是 $J_{w,X}e^{itK_{L,1}}F\to J_{w,X}F_t$ 在每个 $X$ 的 Hilbert 空间成立，$t$ 在紧段时一致。这里使用参考 Schwartz 收敛和真实谱的线性上盖，未在无穷测度上对单项使用支配收敛。

## 回到整锥

取可数窄带光滑测试表和正整数 $T$，对每枚测试在 (7) 抽取一列，使几乎每个 $X$ 的区间平方积分趋零。参考群的结论给出
$$
              e^{itK_{L,X}}J_{w,X}F\longrightarrow J_{w,X}F_t
                                      \quad\text{于 }L^2_{\rm loc}(dt)
$$
对每个固定整数窗上按所选子列读取。只需要可数个满测集。令 $R_{L,X}=(1+e^{-2\pi K_{L,X}})^{-1}$，它强收敛至整锥 Tomita 图的第一对角块 $R_X$，见 07 整锥图极限。对任意 $\phi\in C_c^\infty(\mathbb R)$，将上式乘 $\phi(t)$ 再积分。左边是 $R_{L,X}$ 的连续函数，函数值为
$$
        \int\phi(t)\exp\!\left(\frac{it}{2\pi}
                                    \log\frac r{1-r}\right)dt
                       \quad(0<r<1),
$$
两端皆补零。强极限就是在 $R_X$ 上取同一函数。故按 $E_X=\mathbf1_{(0,1)}(R_X)$ 与标准部分模群的定义，
$$
       e^{itD_{+,X}}E_X J_{w,X}F=J_{w,X}F_t
$$
先为分布，连续性给全部实 $t$。取 $t=0$ 得标准部分结论。按共同测试表的光滑拓扑稠密性、有限分割和单纤维谱上盖，结论对全部所需 $F$ 成立。再用等范数对各种可分离质量测试，即得 $dD_X(M)$ 与 $dM$ 有相同的伸缩律，故为常数乘 $dM$。

最后，整未来锥的模群在标准部分与正时向 Lorentz 群对易。适配标架下 $w$ 列与 $t$ 列是自旋二实平面的两个正交方向，转动使它们互换。可用在外部质量壳上可分解的静止转动实现这一句。具体地，模群按通常伸缩共轭平移并与 Lorentz 群对易，故把单个适配轴的静止转动送到缩放后同一适配轴的静止转动。适配标架只取决于速度。具体还可对每份常 Lorentz 变换直接使用 (2)。搬运后的 $w$ 偏振在 $w,t$ 两列中的系数只依赖速度。在任一给定速度处可以选择一份静止平面转角，使第二系数非零，故在某一开邻域内由这两枚方向解出 $t$ 列。紧片用有限分割即可。于是 $J_t$ 的同一结论成立。

**状态。** (1) 是本页采用的附加条件。下一页会反向读出非零泄漏时必须违反 (1)，没有从条带上界推出 (1)。

