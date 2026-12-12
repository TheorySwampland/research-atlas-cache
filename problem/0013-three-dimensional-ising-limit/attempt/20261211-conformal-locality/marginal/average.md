# 磁权平均后的余弦解与正核反演

采用[负转移方程 (1)–(3)](transport.md)、[全域唯一性与真实质量解 (1)–(6)](../light/wave.md)及[磁权线段式 (1)–(3)](../light/magnet.md)的候选输入。取磁权概率 $\pi$，其指数 $1/2<d<3/4$，$\delta_d=d-1/2$。记 $P$ 为磁权线段式中的实函数，$D(w)=-P''(w)$，$w=1/(1+s)$。采用
$$
         V(s)=-w^{d+1/2}D(w),\qquad
            s>0,\quad l>0,\quad z=t^2/(4l).
$$
此页 $z$ 是无量纲余弦参数的平方，区别于两磁点中的位置。

## 正核及逆核

记 $U_X$ 为负转移稿的波。则有
$$
 \boxed{\begin{aligned}
         \int U_X(s,l,t)\,d\pi(X)&=(4l)^{-d} W(s,z),\\
 W(s,z)&=(1+2z\partial_z)
       \int_0^1 V(s+u z)
              \frac{u^{d-1}(1-u)^{1/2-d}}{\mathrm B(d,3/2-d)}\,du,\\
 V(s+z)&=\int_0^1 W(s,u z)
            \frac{u^{-1/2}(1-u)^{d-3/2}}{\mathrm B(1/2,d-1/2)}\,du .
 \end{aligned}}                                                      \tag{1}
$$
末式为真正的概率平均。这里没有把中间式的微分删去。$V$ 可由任意一对 $s,l$ 上整条磁余弦的读数恢复到 $[s,\infty)$，再由
$$
                   V(1/s)=s^{d+1/2} V(s)                            \tag{2}
$$
或解析性恢复全部正半轴。

由[负转移换元 (2)](transport.md)，$U_{X_R}(s,l,t)=K_X(R)^{-1}U_X(s,R^2l,Rt)$。磁权条件给所取平均的齐次性。取平均也可直接用[真实质量解 (4)–(6)](../light/wave.md)中各紧片一致的积分上盖，得到关于 $t$ 的解析代表。所需可测性由质量测试的可测谱演算、正长度截断及光滑核的稠密张量展开得到；也可将余弦初值和下述显式解先在分布中比较。由磁权初值有 $W(s,0)=V(s)$，由 $D(1-w)=D(w)$ 即得 (2)。

代入 $U_{sl}+U_{tt}=0$ 得
$$
           (d+z\partial_z)\,\partial_s W
                     =(1/2+z\partial_z)\,\partial_z W .
$$
在 $z=0$ 的解析芽必须有
$$
         W(s,z)=\sum_{n=0}^\infty
            \frac{(d)_n}{(1/2)_n}\frac{z^n V^{(n)}(s)}{n!}.
                                                                    \tag{3}
$$
$(a)_n=a(a+1)\cdots(a+n-1)$。中间式中 Beta 密度的 $n$ 次矩为 $(d)_n/(3/2)_n$，而 $(3/2)_n=(1+2n)(1/2)_n$，故给出 (3)。$V$ 在正轴实解析，所以该积分式在每个 $s>0,z\ge0$ 附近都实解析，满足方程可由解析唯一性传到全域。再由[全域解唯一性](../light/wave.md#全域唯一性)得 (1) 前两式。也可对平均波直接沿实 $t$ 解析延拓。末式用 Beta 矩 $(1/2)_n/(d)_n$ 同样证明。

## 真实磁质量上的读数

以 $W^X_{s,l}(N)$ 表[真实质量解 (4)](../light/wave.md)的系数，按 $t$ 的余弦变换定义。将真实磁质量测度作平均，有
$$
       d\bar\rho(N)=\int d\rho_X(N)d\pi(X)
           =\frac{N^{2d-2}}{2\pi\Gamma(2d-1)}\,dN
$$
按[单磁规范 (1)](../light/scalar.md)，直接由 Laplace 唯一性。令 $B_{s,l}(N)$ 为带权平均测度 $\int W^X_{s,l}d\rho_X\,d\pi$ 关于 $\bar\rho$ 的密度。由 Cauchy 不等式和该质量解的上盖，对每个 $c<2\sqrt{sl}$，
$$
    e^{cN}B_{s,l}\in L^2(\bar\rho)\cap L^1(\bar\rho).
$$
由 (1) 的末行，
$$
    \boxed{\quad V(s+z)
        =(4l)^d\int_0^\infty
            {}_0F_1(d;-lz N^2)\, B_{s,l}(N)\,d\bar\rho(N).
        \quad}                                                      \tag{4}
$$
确实对 $\cos(2\sqrt{luz}\,N)$ 作 Beta 积分，逐个固定 $N$ 按幂展开，得到 $\sum_{n\ge0}(-lzN^2)^n/(n!(d)_n)$。这也直接给该核模至多一。换序在实轴只用一次可积性。

## 大参数的平方可和性

有
$$
       \boxed{\qquad
           \int_1^\infty s^{d-3/2}|V(s)|^2ds<\infty ,
           \qquad
           \int_0^{1/2} w^{d+1/2}|D(w)|^2dw<\infty .
             \qquad}                                                \tag{5}
$$
先在 (1) 令 $s=l=1$，证明 $\int_0^\infty |W(1,r^2)|^2r^{2\delta_d-1}dr<\infty$。把余弦积分按 $N\asymp 2^j$ 划分，第 $j$ 段的 $L^2(d\bar\rho)$ 质量根记为 $a_j$。其绝对值由 Cauchy 不等式至多 $C 2^{j\delta_d}a_j$，在 $dr$ 上的二次范数由 Plancherel 至多 $C 2^{j(\delta_d-1/2)}a_j$。故在 $r\asymp 2^k$ 上按所需权的二次范数至多
$$
            C\,\min(2^{(j+k)\delta_d},
                             2^{(j+k)(\delta_d-1/2)})a_j .
$$
此卷积核在两端可和，$\sum a_j^2<\infty$ 给出所需结论。将 (1) 的正核用于 $z=r^2$，按 Minkowski 不等式只多付 $u^{-\delta_d/2}$ 的 Beta 平均，仍有限。换元 $s=1+r^2$ 及 $w=(1+s)^{-1}$ 即证 (5)。后一式在 $w=1$ 也有对称版本。

这里得到磁权平均下的原密度平方可积。与[单切线端点 (1)](../light/end.md)的分布测试尺度相近，两者对不同对象取平均，不由此排除非零 $D$。
