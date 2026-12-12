# 两个磁零矩后的剪切质量分带

固定实际切线。采用[零转移截面 (1)–(4)](../midpoint/endpoint.md)、[对称测度 (1)–(4)](../midpoint/symmetric.md)、[磁零矩 (1)–(8)](../midpoint/cancel.md)及[整面静止检测 (2)–(4)](rest.md)的候选输入。沿用 $\mathscr H(M,N,\lambda)$、$\Gamma_{\lambda,\tau}(M)$ 的记号，$\lambda$ 按固定的正内紧片光滑测试 $\psi$，$\tau=R^2,\ R\ge2$。令
$$
               \delta=\beta-1/2,\qquad
               \eta=3/2-2\beta=1/2-2\delta>0 .
$$

## 结论

对 $D>0$，记
$$
       I(D,R)= R^4
       \left\|\mathbf1_{\{D\le M\le2D\}}
                    \int\psi(\lambda)\,d\Gamma_{\lambda,R^2}(M)
                        \,d\lambda\right\|_{\rm TV}.
$$
对任意 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
       I(D,R)&\le C_{\psi,\epsilon}\left(
          \min\{D^{5/2}R^{-\eta},D^\delta R^{2+\delta}\}
         +\frac{R^4 D^{4+2\delta+1/3+\epsilon}}{(D^2+R^2)^3}
                                               \mathbf1_{D\ge1}
                              \right).
 \end{aligned}}                                                      \tag{1}
$$
当 $D\le1$，只需第一项。上盖在固定带给出磁零矩稿 (8) 的幂速率。中间附近 $D\asymp R$ 的第二项仍有增长，不能据此在剪切质量全轴直接送 $R\to\infty$。

## 大小质量相隔

由两个磁零矩，可将所读的 $R^4/(N^2+R^2)$ 换为
$$
         \frac{R^4}{(M^2+R^2)^2}
                        \frac{(N^2-M^2)^2}{N^2+R^2} .                \tag{2}
$$
这就是以 $N^2=M^2$ 为中心的二阶余项。因 $M$ 在紧带，常数及一次项系数可乘入该槽，磁零矩稿的带测度版本适用。

把 $N$ 分成 $[L,2L)$ 的二幂段，置
$$
           c(L)=\begin{cases} L^{\alpha-1/2},&L<1,\\
                                L^\delta,&L\ge1.
                             \end{cases}
$$
先看 $T=\max(D,L)\gg1$ 且 $L<D/4$ 或 $L>4D$。在 $w=1,\ k=\sqrt\lambda$ 上，
$$
       Q^2=\frac{((M-N)^2+\lambda)((M+N)^2+\lambda)}{4M^2}
                       \asymp T^4/D^2 .
$$
$\mathscr H$ 乘 $Q^2$ 即静止系偏振旋回后的无角系数。对它作 $\lambda$ 测试，额外允许两槽模至多一的质量因子，费用至多
$$
                         C_\psi T^{\beta+1}\sqrt D\,c(L).
                                                                    \tag{3}
$$
确实以 $T$ 换物理单位，较大、较小质量归一为 $h,j$。在重端静止系，轻端能量 $v$ 满足 $h-v\asymp v-j\asymp1$，$\lambda=T^2(2hv-h^2-j^2)$，$d\lambda=2hT^2dv$。[大质量检测 (2)](rest.md)给固定带的整面估计，归一后保留原来两份内部测度，振幅因子为 $T^{\beta-1}$，两个质量测试分别付 $\sqrt D,c(L)$。窄窗 $\lambda$ 用[两根 (3)](rest.md#留隙小段的乘子)的实线 Fourier 分解，不增加费用。若磁端为较大质量，剪切端的两极化按[磁零矩 (7) 后](../midpoint/cancel.md#取到-w1-的留隙估计)在输出端旋回。若剪切端较大，输入已在静止系，旋回只需输出方向的单位二倍角系数，同样由整面估计控制。取到静止输入先在两个正紧质量段进行，统一界不依赖较小段的正下限。

再乘 $(N^2-M^2)^2/Q^2$ 只需 $C D^2$，在两质量缩放及 $\lambda$ 的固定坐标中各固定阶导数有同一上盖。由 (2)–(3) 得单段上盖
$$
            C_\psi\frac{R^4 D^{5/2}}{(D^2+R^2)^2}
                    \frac{T^{\beta+1}c(L)}{L^2+R^2} .
$$
在 $D\le R$ 时，$L\ge D$ 的和至多 $C D^{5/2}R^{-\eta}$，最大段在 $L\asymp R$；$L\le D$ 的和不更大。$D\ge R$ 时前段直接取 $L\asymp D$ 的量级，后段主要是 $L\asymp R$，得到 $C D^\delta R^{2+\delta}$。两幂在 $D=R$ 相等。$D,L$ 都有固定上界时，用[对称测度的原估计](../midpoint/symmetric.md#去掉磁质量截断)，$D\le1$ 仍多得 $D^{5/2}$，(2) 只付 $O(R^{-2})$。这处理了有限范围。

## 相近的两个大质量

设 $D\gg1,\ D/4\le L\le4D$，把 $|M-N|$ 再按宽度 $P$ 的二幂段分割，$P=1$ 包含 $|M-N|\le2$。此处 $Q^2\asymp P^2$，$(N^2-M^2)^2/Q^2\lesssim D^2$。频带较高时另分 $M>N$ 和 $N>M$。各质量按 $P$ 的固定小倍数切成小格后，只需保留固定有限个格号差。上述系数含 $\lambda$ 在内的固定阶导数，在每个小格各自按 $P$ 缩放后仍为 $O(D^2)$。因此用小格内的光滑张量展开，继续给出旋回系数的两种价格。对格号作 Cauchy 只付 $\sqrt D\,c(L)$，并不另付格子个数。

第一种用[横截面上盖](../midpoint/endpoint.md#横截面的质量上盖)。沿相同角轨道平均时，以 $w'=1-v'$，在 $|v'|\le c_0/(DP)$ 内取积分一的光滑窗。原来横频 $\sqrt\lambda$ 换成
$$
                k^2=w'\lambda+v'(M^2-N^2)-(v')^2M^2 .
$$
取 $c_0$ 充分小，$k$ 仍有正下限和固定上限。所有固定阶导数在 $v'DP$ 和上述小格坐标内一致有界。旋回的 $\Delta,k$ 系数以 $Q$ 归一后也有同一性质，由 $\Delta=(N^2+\lambda+(1-2w')M^2)/(2M)$ 直接得出。窗的归一化只需 $C DP$，缩窄的纵向差窗按 $\log(b'/b)$ 的实线 Fourier 分解在两端作单位模乘法，见[对称稿](../midpoint/symmetric.md#去掉磁质量截断)。原磁点付 $D^\beta$。故旋回系数的测试上盖为
$$
                         C D^{1+\beta} P\,\sqrt D\,c(L).             \tag{4}
$$

第二种在 $P$ 超过充分大的固定常数时取静止系，但以 **$P$ 作长度的逆单位**。写 $B=D/P$，则两质量 $h,j\asymp B$，且 $h-j\asymp1$。小质量输出能量 $v$ 满足
$$
        h-v\asymp1,\qquad v-j\asymp B^{-1},
               \qquad \sqrt{v^2-j^2}\asymp1 .
$$
这些限制在每个保留的乘积小格内可以用固定倍数的区间保证。实际 $B$ 只须有固定正下限。归一后的时空磁探测器可取**固定**的 Fourier 支撑，通常能量转移在严格负段内、空间转移在固定有界段，包含静止输入到上述输出所需的整块。物理尺度倍率最多为 $C P^\beta$。

明确核对 $B$ 的幂。取任意 $p\in(\beta,1)$。在单位尺度下，常规能量 $\le C B$ 时[实时间磁场 (2)–(3)](../../20261211-ising-kac-fold/modular/energy.md)上盖为 $C B^p$。故[整面交换子上盖](rest.md#由整面探测器得到-2)的可积常数至多 $C B^{2p}$，因为近部局域截断及尾部各用一次该估计。递推最多 $C B$ 步，开方后费用为 $C B^{p+1/2}$。固定输入空间动量为零时吸收 $dh/h$ 的质量因子，按 $d\rho_{\rm i}(h)$ 范数再付 $\sqrt B$。**输出**的 $dv$ 积分则只在 $v-j\asymp B^{-1}$ 上，故测试二次范数多得 $B^{-1/2}$，抵掉前项。这里的 $dh/h$ 意指保留输入质量测度后附加的 $1/h$，不要求该谱是 Lebesgue 测度。

仍需 $d\lambda=2h P^2dv$，费用 $C DP$。$\lambda$ 窄窗用[静止系 (3)](rest.md#留隙小段的乘子)，写 $\sigma=v+\sqrt{v^2-j^2}$，$\nu=v-\sqrt{v^2-j^2}$，则
$$
                    \lambda=P^2(\sigma-h)(h-\nu).
$$
后一因子 $\asymp1$。输出坐标取 $j$ 的单位小格及 $B(v-j)$ 的固定紧片，$\sqrt{v^2-j^2}$ 在这些变量上有一致的固定阶导数上盖。因此对 $P^2(\sigma-h)$ 用实线 Fourier 积分分开两槽，其余测试成本一致。保持原内部测度时，归一振幅再有 $P^{-1}$，总费用至多
$$
                 C P^{\beta-1}DP B^{p+1/2}\sqrt D\,c(L)
                     \le C D^{1+p}
                                   B^{1/2}\sqrt D\,c(L).
                                                                    \tag{5}
$$
这里最后将 $B^{p-\beta}$ 放宽为 $C D^{p-\beta}$。取 (4) 与 (5) 较小者，对 $P$ 求二幂和，$P\asymp D^{1/3}$ 处两上盖的主要幂相同。因此不计 $(N^2-M^2)^2/Q^2$ 的旋回部分代价至多
$$
          C_\epsilon D^{1+\beta+1/3+\epsilon}\sqrt D\,c(L)
$$
其中可取 $p-\beta<\epsilon$。再乘 $D^2/(D^2+R^2)$ 及 $R^4/(D^2+R^2)^2$，得 (1) 第二项。

**范围**　两零矩是对固定剪切质量片的消去。即使在相近质量段，上述估计依然保留输入高质量幂，不能单独推出线段缺陷消失。
