# 用两种时间支撑控制大动量的迹真空波

ising-02（t17d），Lacia。固定[标量接触 (1)–(4)](contact.md)中的同一实际切线、三维临界 Ising 模型及所列候选上游。另用 t16w [磁点能带型 (3)](../../20261211-conformal-locality/shellflux/point.md)及 t16x [磁场能量界 (1)–(2)](../../20261211-ising-kac-fold/modular/energy.md)。两侧边值的选取也可与 t16x [单磁实核 (1)](../../20261211-ising-kac-fold/mirror/real.md)比较。所用整面探测器为 07 [能带版 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/metric/detector.md)。这四份上游所读 Git blob 依次为 848ace86、6df29cc1、64a35029、75562e09。

## 估计

在通常实验室时间 $t$ 和二维空间 $y$ 中取磁探测器 $C=X(f)$，$f$ 为 Schwartz 窗，动量转移紧支在严格类空小片，因而 $C\Omega=0$。取这样的有限个小片也可。令 $\mathscr B(\mathbf k)$ 为将 $C$ 按**输入**空间动量 $\mathbf k$ 分解的整面算子。整个输出保留。压力输入只用迹真空谱，记质量变量为 $m$，$E_m=\sqrt{m^2+|\mathbf k|^2}$，$u=E_m-|\mathbf k|$。输入纤维用 $d\rho_0(m)/E_m$ 的单位，固定共同常数均可吸收。

令 $K\ge2$，空间动量在 $cK\le|\mathbf k|\le C_0K$，$0<c<C_0<\infty$。取 $\chi$ 为实轴光滑紧支函数，$\chi_1$ 为固定紧盒内有共同光滑上盖的紧支窗。以下各处 $\beta<3/4$ 是滑动上幂。对任意 $\epsilon>0$，在前稿的 $\Omega_X$ 中取 $\rho>0$ 充分小，则
$$
 \boxed{\quad
      \left(\int_{|\mathbf k|\asymp K}
       \left\|\mathscr B(\mathbf k)\left[
          m^2\Big(\frac{\chi(u)}u+\chi_1(u)\Big)\right]\right\|^2
                                                 d^2\mathbf k\right)^{1/2}
                  \le C_\epsilon\,\Omega_X K^{7/4+\beta/2+\epsilon}.
      \quad}                                                       \tag{1}
$$
若探测器选在所需转移上恒一，右边也控制[前稿 (4)](contact.md#取到零方向时保持整个输出范数)中反序 $X(0)\Theta(k)\Omega$ 的近极项。缩小 $u$ 窗，使真实转移仍在严格类空开集即可。无须将 $\mathscr B(\mathbf k)$ 在所有输入上的算子范数改进到 (1) 的量级。

## 整面算子的两种使用

给定小片，$C$ 降低某个固定类时能量至少固定量，必要时用有限分割。对能量至多 $C_1 K$ 的输入，07 整面探测器的证明给
$$
      \operatorname*{ess\,sup}_{\mathbf k}
              \|\mathscr B(\mathbf k)\|\le C K^{m_0}.
$$
$m_0$ 是固定数。确实换到该类时能量，探测器归纳中的每步只增加一次交换子的可积上盖，步数至多 $O(K)$，交换子的上盖用磁场能量界为固定多项式。对输入谱波包 $\xi$，空间平移记为 $C(x)$，则在固定 Fourier 常数下
$$
       \int\|\mathscr B(\mathbf k)\xi(\mathbf k)\|^2d^2\mathbf k
                        =C_{\rm F}\int\|C(x)\xi\|^2d^2x .           \tag{2}
$$
这是对 $C\,U(-x)\xi$ 作空间 Fourier 变换，正侧平移是酉。下文只对特别选出的迹真空包估计右侧。

另一个上盖是，若输入在某条轴附近满足
$$
          0\le p^0+p_\parallel\le C_2 K,\qquad
          0\le p^0-p_\parallel\le C_2,
$$
则 $C(x)$ 对该输入至普通输出的范数至多 $C K^{\beta/2}$，对 $x$ 一致。事实上输出在固定转移紧集，仅略扩大同样的带。两端同时按保持锥的变换
$$
         (p^0+p_\parallel,p^0-p_\parallel,p_\perp)
              \longmapsto
        ((p^0+p_\parallel)/K,p^0-p_\parallel,p_\perp/\sqrt K)
$$
回到固定能带，原点磁场的倍率为 $g_X(1/\sqrt K)\le C K^{\beta/2}$。取原来的时空平移积分只付 $\|f\|_1$。若最初的转移支撑需要多个小片，则逐片用 (2) 即可。

## 两个单侧的同一真空向量

固定 $h\in C_c^\infty(1,2)$，实且积分一。定义
$$
     f_0(v)=\int \frac{h(s)}{v+s}\,ds,\qquad
                           p(v)=2 f_0(2v)-f_0(v).
$$
只对 $v>0$ 使用其数值。$p^\pm$ 表本函数在实轴两岸的边值，顺序选为其逆时间变换分别支在 $\pm t\ge0$，时间测试的频率因子为 $e^{i\omega t}$。这两份边值在 $v>0$ 完全相同，在实轴上均光滑。各自的逆变换是半轴指标乘两枚 Schwartz 函数之差，由单个 $(v+s\pm i0)^{-1}$ 的变换可见。特别是它们在两端快速衰减，在时间零点有界，无须各阶光滑。$v>0$ 上
$$
              \frac1v=f_0(v)+\sum_{T=1,2,4,\ldots} T p(Tv),
             \qquad |p(v)|\le C(1+v)^{-2} .                         \tag{3}
$$
前式望远镜至 $2T f_0(2Tv)$ 即得。$u=0$ 的输入没有质量。

固定 $T$，写 $\lambda=\min(1,K/\sqrt T)$。把空间频率覆盖成径向宽度 $O(1)$、切向宽度 $O(\lambda)$ 的小片，需用 $O(K^2/\lambda)$ 片。以每片中心为轴，记中心为 $(k_0,0)$，$k_0\asymp K$。选共同紧支光滑窗 $P$，使
$$
            P_K(\mathbf k)=P(k_\parallel-k_0,k_\perp/\lambda)
$$
在所需小片为一。令 $F_\pm$ 的时空 Fourier 测试为
$$
        \widehat F_\pm(\omega,\mathbf k)=
              P_K(\mathbf k)\,\chi(\omega-|\mathbf k|)\,
                           T p^\pm\!\left(T(\omega-|\mathbf k|)\right).
$$
这里 $\widehat F=\int e^{i\omega t-i\mathbf k\cdot y}F(t,y)\,dt\,d^2 y$。两份窗均为 Schwartz 测试，且 $\Theta(F_+)\Omega=\Theta(F_-)\Omega=:\xi$，因为真空输入只在 $\omega\ge|\mathbf k|$。真空谱中的整体负号不影响以下上盖。$f_0$ 和 $\chi_1$ 的两份光滑余项只需取 $T=1$，用时空测试的普通快降。

从前稿 (4) 后的小质量证明，在全部 $a>0$ 有
$$
          \rho_0([a,2a])\le C\Omega_X^2 a
                                      \max(a,a^{-1})^{2\rho}.
$$
由 $u\asymp m^2/K$ 于所测带，$m\lesssim \sqrt K$，带内还满足上节的两个光频上盖。故
$$
      \|\xi\|\le C\sqrt\lambda\,\Omega_X
                      K^{3/4+\rho/2} T^{-1/4+\rho/2}.                \tag{4}
$$
事实上平方量在 $m\asymp a$ 上至多
$$
        C\lambda\,\Omega_X^2\,\frac{T^2}{K}
                    a^5\max(a,a^{-1})^{2\rho}(1+Ta^2/K)^{-4}.
$$
在 $a\sim\sqrt{K/T}$ 两侧均可求和。

## 实空间的分离

定义
$$
           D_x=\max\big(|x_\parallel|,\ |x_\perp|/\sqrt T\big).
$$
对 $D_x$ 大于固定常数，声称有某个固定 $m_1$，对每个 $n$，
$$
                  \|C(x)\xi\|\le C_n\Omega_X(KT)^{m_1} D_x^{-n}.
                                                                    \tag{5}
$$
这里 $m_1$ 与 $n$ 无关。关键是可以按 $x_\parallel$ 的号选择 $F_\pm$，因为两份真空波逐个 $K,T$ 相同。

先记逆变换窗的支撑估计。取 $L\ge2$。可将 $F_\pm(t,y)$ 限在
$$
       |t|\le C L T,\qquad \pm t\ge-C L,\qquad
       |y_\parallel-t|\le C L^2,\qquad
                  |y_\perp|\le C L^2\sqrt T .                      \tag{6}
$$
作光滑截断，误差在每个预先固定的 Schwartz 半范数中至多 $C_n(KT)^m L^{-n}$，$m$ 允许依赖该半范数，不依赖 $n$。为看这一点，先对 $\omega-|\mathbf k|$ 逆变换。得到 $p^\pm$ 的单侧时间核在 $t/T$ 的值与 $\chi$ 的逆变换卷积。故在 $|t|>LT$ 或 $\pm t<-L$ 时有任意快降，固定次时间导数只须微分 $\chi$ 的逆变换。带任意固定次数时间权时，代价仅多 $T$ 的固定幂。

余下的空间逆变换相位是
$$
            k_\parallel y_\parallel+k_\perp y_\perp-t|\mathbf k| .
$$
在 $(k_\parallel-k_0,k_\perp/\lambda)$ 的固定盒中，$|\mathbf k|-k_\parallel$ 及其任意固定阶导数为 $O_j(\lambda^2/K)$；含至少一次径向导数时为 $O_j(\lambda^2/K^2)$。因此 $|t|\le CLT$ 时，径向一阶导数的相位误差及所有更高的纯径向导数至多 $C_j L$，因 $T\lambda^2/K^2\le1$。切向误差及所有纯切向高导数至多 $C_j L\lambda\sqrt T$，因 $\sqrt T\,\lambda/K\le1$。而 $\lambda\sqrt T\ge1$。在 (6) 的相应空间范围之外，对越界的坐标作任意次分部即可。固定阶空间权、时间权及测试导数只多付 $(KT)^m$，因为可以预先在空间变量换成 $y_\parallel-t,\ y_\perp/\sqrt T$，用其中较大的超界量分部。时间远尾如需固定次空间权，则用固定次频率导数给的多项式增长再以时间核的快降吸收。这证明 (6) 的误差说明。

现在取 $L=D_x^{1/10}$。将 $C(x)$ 的时空测试截在中心 $(0,x)$ 的 $C L^2$ 邻域。选 $F_\pm$ 的一侧使 $t x_\parallel\le0$，允许 (6) 中 $O(L)$ 的反侧余量。所得两紧支窗类空分离。确实若 $|x_\parallel|\ge D_x^{1/2}$，纵向距离平方减时间差平方至少为
$$
       x_\parallel^2-2t x_\parallel
                    -C L^2(|t|+|x_\parallel|+L^2)>0
$$
对足够大 $D_x$ 成立，因正确一侧的交叉项非负且可吸收含 $|t|$ 的误差，反侧则有 $|t|\le CL$。若 $|x_\parallel|<D_x^{1/2}$，则横向距离平方至少 $cD_x^2 T$，上式中可能的全部损失均小于该量。这里没有把两种时间代表相减后取极限。

最后用 $C(x)\Omega=0$ 将乘积写成交换子作用于真空。截断后两窗的交换子为零。对两侧的所有误差用前稿 (1) 和磁场能量界。具体地，将迹的两侧能量分成单位带，时间分部给任意固定次带差快降，前稿 (1) 的多项式及共同 $\Omega_X$ 在两次实际场作用的 Schwartz 图界中保留。磁场窗的平移先从测试中提出，时间能量图费用不变。由 (6) 后的说明，所有误差满足 (5)。

## 求和

固定充分小的 $\rho\le1/8$。在 $T>K^d$ 时，按 (4) 及整面算子的粗界，平方求和所有频率小片后，单个 $T$ 段至多付
$$
              C K^{m_0+7/4+\rho/2}\Omega_X T^{-1/4+\rho/2}.
$$
因此可先固定充分大的 $d$，使这一尾按 $T$ 二幂求和后小于 (1) 的右端，且 $d$ 可对全部 $0<\rho\le1/8$ 统一取值。

对于 $1\le T\le K^d$，固定任意小的 $\sigma>0$。在 $D_x\le K^\sigma$，用第二节的磁点能带界，费用至多 $C K^{\beta/2}\|\xi\|$，面积为 $O(K^{2\sigma}\sqrt T)$。在补集按 (5)，取 $n$ 足够大，付任意预设的 $K$ 负幂乘 $\Omega_X$，包括后续频率片数的费用。于是 (2) 右侧开方后每片至多
$$
        C\sqrt\lambda\,\Omega_X
                K^{3/4+\beta/2+\sigma+\rho/2}\,T^{\rho/2}
$$
加可忽略的尾。因 $P_K$ 在所需小片为一，(2) 左侧包含该片的全部平方读数。对这些频片作平方和，$\lambda$ 消去，单个 $T$ 的费用为
$$
        C\Omega_X K^{7/4+\beta/2+\sigma+\rho(1+d)/2}.
$$
先取 $\sigma$ 和 $\rho$ 充分小，再吸收 $O(1+\log K)$ 的段数，得 (1)。极限在所取 $L^2$ 空间中按绝对范数求和，实际读数由 (3) 的逐个正 $u$ 公式认回。此估计只处理近极一侧，未估计因果分裂的全部平滑项。
