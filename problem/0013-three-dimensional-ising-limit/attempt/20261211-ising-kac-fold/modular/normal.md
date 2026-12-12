# 屏内法向导数与实时间的一阶消去

取最近邻实际切线 $X$。$H=\{x_3=0\}$，屏 $A\subset H$ 是有限直角形组合，含原点附近的单位方片，限于半宽 $K$ 的方片。$P_A$ 为给定屏上迹的真实条件期望。写 $T_r=e^{-rD}$，$\Omega=1$。$X_0(0)$ 的点插入在 $T_r$ 后按磁窗逼近，$r>0$。本页使用[有界谱函数的局域性](energy.md)、[圆盘局部代数](wedge.md)、[贴壁臂][arm]及[中转稿](relay.md)的候选前件。

**结论。** 对任意实二次可积的平面读数 $b$，若其只读单位方片以外，存在实数 $k_A(b)$，使
$$
 \boxed{\quad
       \langle (1-P_A)b,T_r X_0(0)\rangle
                    =r k_A(b)+O(\|b\|_2 r^{1+\eta}),\qquad
        |k_A(b)|\le C\|b\|_2,\quad 0<r<1/2 .
       \quad}                                                       \tag{1}
$$
其中 $\eta>0$ 统一于全部实际切线。$b$ 允许读屏内远离原点的资料。若
$$
    d_{X,A}(r)=1-\ell_X\big(E[X(r e_3)\mid X_A]\big)
$$
按远端磁插入的自然单位定义，具体见末节，则存在 $\eta'>0$ 及 $k_{X,A}\asymp_K1$，使
$$
           \boxed{\quad d_{X,A}(r)=r k_{X,A}+O_K(r^{1+\eta'}).
                        \quad}                                    \tag{2}
$$
还未证明不同切线的 $k_{X,A}$ 相等。证明 (1) 的关键是下面的二次误差。欧氏半群本身的正性只直接支付一次振幅。

## 实时间局域算子的实部

固定 $0<s<c$，取 $U\subset A$ 为半宽 $4s$ 的开方片。记 $u,m,v$ 分别为 $U,A\setminus U,H\setminus A$ 上的迹，$\nu_m,\rho_m$ 为 $u,v$ 给定 $m$ 的边际。则
$$
        p_m(u,v)=\frac{d\pi(du,dv\mid m)}{d(\nu_m\otimes\rho_m)},
        \qquad
        \|p-1\|_\infty\le C s^p=:\delta,\qquad p=1+\kappa>1 .      \tag{3}
$$
式中指数 $p$ 与带下标的密度 $p_m$ 分开使用。先在原格固定 $m$，由[实场赔率][odds]将两组交叉比上盖为给定站删掉后的零场两端接线量。两端各接成一点后，平面余站均已删或接入这两端。若只观察 $v$ 的一部分，可把余下的 $v$ 也接到外端，有利于上盖。开上、下半空间在给定两端后分开，故两端的有效耦合是两份半空间耦合之和。每份按增键补回距底面一层以内的完整半空间，再将近端扩大到内半盒，外端接到单位尺度的外半盒壁。由[贴壁严格臂][arm]得 $Cs^p$。先截有限盒后耗尽即可。用[格片强收敛 (2)][patch]将三份条件期望 $E[fg\mid m],E[f\mid m],E[g\mid m]$ 的相对比较传给场，先取非负有界连续片迹读数 $f(u),g(v)$，再取可数生成族并用单调类。故 (3) 成立。

乘 $\sqrt{p_m}$ 后空间分解为
$$
       \int^\oplus L^2(\nu_m)\otimes L^2(\rho_m)\,\pi(dm).
$$
任一有界自伴局域算子 $J$，若位于半径 $3s$ 的零时圆盘代数，则在此变换后有形式 $J_m\otimes1$。这是[乘积分解](split.md)的纤维论证。对乘法显然，对内域重采样投影，纤维测度变换后其秩一向量仅依赖该投影的局部参考域，故无需 $v$。再取生成的 von Neumann 代数。特别 [楔与圆盘的识别](wedge.md)允许 $J$ 取相应因果菱形中任一实时间场的有界实谱函数。

若 $b=b(m,v)$，置 $W=(1-P_A)b$。有
$$
         |\operatorname{Re}\langle W,J\Omega\rangle|
                         \le C\delta^2\|J\|\,E|b|.                 \tag{4}
$$
固定 $m$，减掉 $\int b\,d\rho_m$ 不改 $W$，故可设此均值为零，绝对一阶矩费用至多多一倍。置 $\theta_v=\sqrt{p_m(\cdot,v)}=1+h_v$，
$$
     a(u)=\int b(v)p_m(u,v)\,\rho_m(dv)
           =2\int b(v) h_v(u)\,\rho_m(dv)
                          +O(\delta^2\|b\|_{1,\rho_m}).
$$
有 $\|h_v\|_\infty\le C\delta$，$\|a\|_\infty\le C\delta\|b\|_{1,\rho_m}$。取实部前的纤维配对为
$$
          \int\left[b(v)\langle\theta_v,J_m\theta_v\rangle
                   -\langle a\theta_v,J_m\theta_v\rangle\right]\rho_m(dv).
$$
首项的一阶实部为 $2\int b(v)\operatorname{Re}\langle h_v,J_m1\rangle\,d\rho_m$，用到自伴性。次项相减时恰好消去它。剩余各项均由 (4) 上盖。这里不要求 $J_m$ 保持实函数，并且只对实部有上述消去。

## 时间磨光，空间可缩到点

取非负实空间光滑概率窗 $h$，记 $M(h)$ 为乘以面磁迹 $X_0(h)$。时间测试 $\psi$ 实光滑，支于 $[-2,2]$，$\psi_s(t)=s^{-1}\psi(t/s)$。对
$$
        B_s=\int\psi_s(t)e^{itD}M(h)e^{-itD}\,dt
$$
用[能量稿 (3)](energy.md)的自伴闭包。写 $g_X(s)=\sqrt{E[X(0)X(se_3)]}$。有
$$
                 \|B_s^j\Omega\|\le C_{j,\psi} g_X(s)^j
                                \quad(j=1,2,\ldots).               \tag{5}
$$
常数只需固定阶光滑半范数，特别不随空间窗变窄而发散。

事实上
$$
                  \|T_l M(h) T_l\|\le C g_X(l).
$$
由给出上下两张距 $l$ 平面后中层的点预测振幅上盖。原格每点内接半径固定小倍 $l$ 的球，极端边界给 $Cg_X(l)$，传至场可对两侧各任意有界柱函数的乘积使用。用两侧绝对值配对至多二范数之积，得到算子界。记 $Q_i$ 是 $D$ 在 $[i/s,(i+1)/s)$ 的谱投影，$i=0,1,\ldots$。取 $l=s/(1+i+j)$，两侧乘回 $e^{lD}$，有
$$
       \|Q_i M(h) Q_j\|\le C g_X(s)(1+i+j)^\beta,\qquad \beta<3/4.
$$
这是滑动幂界。在时间积分中提取因子 $e^{it(i-j)/s}$ 后，余下两个谱块的频率宽度至多 $1/s$。以 $t/s$ 为变量逐次分部积分得
$$
         \|Q_i B_s Q_j\|
                \le C_{N,\psi} g_X(s)
                           (1+i+j)^\beta(1+|i-j|)^{-N}.
$$
从真空所在第零块出发，固定乘积长度逐块求和，取 $N$ 足够大即得 (5)。中间谱截断在 $\mathcal D_\infty$ 的所有图范数逼近，故为实际闭包乘积。对于趋于点的 $h$，$B_s\Omega$ 的极限也存在。确实 $T_l M(h)\Omega$ 对每个 $l>0$ 由分离二点核连续性收敛，故固定能量截断收敛，余下高能尾用刚才的分块上盖。

## 实时间测量和 Poisson 核

置
$$
          F_h(t)=\operatorname{Re}\langle W,e^{itD} M(h)\Omega\rangle .
$$
若 $h$ 支在半径 $s/2$ 的圆盘内，且 $s<c$，则
$$
           \left|\int\psi_s(t)F_h(t)\,dt\right|
                    \le C_\psi \|b\|_2 s^{1+\eta} .                \tag{6}
$$
取 $\xi>0$ 使 $2p-\beta-\xi>1+\eta$，$0<\eta<1$。把 $B_s$ 在 $\pm g_X(s)s^{-\xi}$ 截断。由支撑，截断后的自伴算子属于 (4) 的圆盘代数。其贡献由 (3)、(4) 至多 $C\|b\|_2 s^{2p-\beta-\xi}$。未截尾按 (5) 和谱定理，作用于 $\Omega$ 的二范数至多 $C_{j,\psi}g_X(s)s^{\xi(j-1)}$，取固定充分大的 $j$ 即得 (6)。$s\ge c$ 时直接用 (5) 一阶的 $C_\psi \|b\|_2 g_X(s)$。对任何空间窗半径，后一个估计在全部 $s>0$ 都有效。

取标准二幂单位分解 $\sum_{s\in2^\mathbb Z}\chi(t/s)=1$ 于 $t\ne0$，$\chi$ 光滑偶，支于 $1/2\le |t|\le2$。对固定空间窗由谱定理和实半群，
$$
        \langle W,T_r M(h)\Omega\rangle
             =\frac1\pi\int\frac r{r^2+t^2} F_h(t)\,dt .
$$
将 $h$ 缩到原点，每条二幂带的配对由 (5) 后的结论收敛，记其极限分布为 $F$。原 Poisson 配对可逐带传极限，因为绝对上盖
$$
                C\|b\|_2\,\frac{rs}{r^2+s^2}g_X(s)
$$
在固定 $r>0$ 时可和，零端用 $\beta<1$。故点极限下没有额外的零端项。置
$$
        k_A(b)=\frac1\pi\sum_s\left\langle F,\frac{\chi(t/s)}{t^2}
                                                \right\rangle .
$$
由 (6)，小带绝对上盖为 $C\|b\|_2 s^\eta$，大带为 $C\|b\|_2 g_X(s)/s$。把 $t^{-2}$ 换成 $(r^2+t^2)^{-1}$ 时，差值每带再得 $\min(1,r^2/s^2)$，因重标到单位带后所有所需测试半范数均有此界。求和即得 (1)。以上也说明 $b\mapsto k_A(b)$ 是一个有界线性泛函。

## 回到无穷远磁荷

在平面中取光滑概率窗 $\varphi_L$，是同一固定窗的 $L$ 倍伸缩，支于 $L\le |x|\le 2L$。令
$$
       b_L=\frac{X_0(\varphi_L)}{\int G_X(x)\varphi_L(x)\,dx},
       \qquad H_L(r)=\langle(1-P_A)b_L,T_r X_0(0)\rangle ,
$$
其中 $G_X(x)$ 为原点到面点 $x$ 的磁核。则 $\|b_L\|_2\le C/g_X(L)\le C L^\beta$。用[中转稿 (1)–(2)](relay.md)，有
$$
     d_{X,A}(r)=\lim_{L\to\infty} H_L(r),\qquad
     d_{X,A}(r)\asymp_K r,\qquad
       |H_L(r)-d_{X,A}(r)|\le C_K L^{-\gamma}r.                     \tag{7}
$$
具体在趋向 $X$ 的格距列上，先固定 $r,L$。用同样的非负窗对水平远站逐点求和，分母取对应的逐点原点二点之和。分子是给出有限屏后的平均截断协方差。按[单站屏稿 (2)](screen.md)的整面投影控制，固定高度 $r>0$ 的单站预测可先由体窗逼近，再由[格片强收敛][patch]传递，故比值极限是 $H_L(r)$。由原格统一相对误差，任意两枚充分远的窗给出的差至多 $C_K r$ 乘较小远径的 $-\gamma$ 次幂，故存在 (7) 中的极限。它也等于 $1-\ell_X(E[X(r e_3)\mid X_A])$，因为不投影的二点比值趋一，后者可由[原格离点差分][diff]传递。该定义不要求先比较不同切线的磁荷。

由 (1)、(7)，
$$
    \left|\frac{d_{X,A}(r)}r-k_A(b_L)\right|
                    \le C_K (L^{-\gamma}+L^\beta r^\eta).
$$
先令 $r\downarrow0$ 比较任意两枚大 $L$ 的系数，可得 $k_A(b_L)$ 收敛，尾至多 $C_K L^{-\gamma}$。再平衡两项即证 (2)，可取 $\eta'=\gamma\eta/(\beta+\gamma)$。对任意固定物理尺度的屏，按对应的长度单位应用上述结论，磁荷无量纲，法向导数按长度倒数换算。

[arm]: ../../20261211-conformal-locality/surface/arm.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[patch]: ../../20261211-tangent-uniqueness/fk/subplane.md
[diff]: ../../20261211-conformal-locality/fold/difference.md
