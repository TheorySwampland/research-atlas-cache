# 质量的右增速控制谱底权重

## 1　结论

保留[中面偏置](isolation.md)的候选输入，另用[共同谱底](../../20261213-single-source-dynamics/work/threshold.md)的横向积分、[质量正则性](../../20261213-single-source-dynamics/work/gapvelocity.md)及各自输入。同一条实际临界磁列，严格降温 $t\in I\Subset(0,\infty)$，实磁参数 $s\in[0,S_0]$，零场取正相。下文固定 $t$ 省略它。格上 $m(s)=\Delta_R(t,s)$，连续场中 $m(s)=m_X(t,s)$。用 $L(r,s)$ 表物理时间 $r$ 处截断磁二点的零横动量积分，格上按 $u_R^2/R^2$ 乘横向和。它具有正时间谱表示。令
$$
         g(r,s)=-\log L(r,s)-r m(s).
$$

作如下区分。

* 格上及一般连续场用 $p=2$。
* 连续场若在所用磁参数区间内截断磁二点径向，取 $p=1$。这里可直接用 t1 [非零磁场](../../20261212-ising-cft-independent/magpole.md)所引的欧氏不变切线及径向热单位下的欧氏协变输入，或将径向性单列为条件。只要求二点，零场从正侧取得。**不使用**该稿的孤立壳结论。

取 $S>S_0$。把 $m$ 在 $[S,\infty)$ 上延拓成足够大的共同常数，记作 $\bar m$。存在与 $r,R,s$ 无关的非负随机变量 $Z$，有某个正指数矩，使充分大 $r$ 时
$$
 \boxed{\quad
   -K\le \mathbb E_U g(rU,s)\le p\log r+K+
      K r\,\mathbb E[\bar m(s+Z/r)-m(s)] .
       \quad}                                                       \tag{1}
$$
$U$ 是一个固定正变量，均值一且所有负次矩有限。格上先将 $rU$ 向下取整到实际格时，足够小的时间统一将 $g$ 置零，详见第 3 节。这里和以下的 $K$ 可依紧段及候选常数。

三个后果如下。

1. 严格正场紧段上，格与连续的有限距离质量读数都有一致误差 $O(r^{-1/2})$，因质量有共同的二分之一 Hölder 界。轴值、固定正磁窗同样成立。这改进了[中面稿 (2)](isolation.md)。积分误差仍可用 $O(\log r/r)$。
2. 只要某一点有有限上右导数，即 $m(s+h)-m(s)\le B h$ 对充分小 $h>0$ 成立，则在这个点、所有充分大时间
$$
 \boxed{\quad e^{rm(s)}L(r,s)\ \ge\ c_s r^{-p}\exp[-K\sqrt{\log\log r}] .\quad}               \tag{2}
$$
包括单侧满足该条件的 $s=0$。每一固定 $t$，正场中几乎处处适用，只用到 $m$ 随 $s$ 非减。无需质量在邻域内 Lipschitz，也不需在该点控制任何有限距离二点的导数。一般格的 $c_s$ 未声称对全部 $R$ 一致。
3. 在径向情形的上述点，质量壳处的零横动量磁传播子从壳下发散，至少为对数级。磁、热两个对角读数都有此结论。设 $\rho$ 是其中任一正时间谱测度，$m=m_X(t,s)$。有
$$
 \begin{split}
 \int_{[m,m+1]}\frac{d\rho(E)}{E-m+\delta}
       &\ge c_s\log(1/\delta),\\
 \rho([m,m+\delta])&\ge c'_s\frac{\delta}{\log(1/\delta)}\exp[-K\sqrt{\log\log(1/\delta)}],\qquad
 \limsup_{\delta\downarrow0}\frac{\rho([m,m+\delta])}{\delta}>0 .
 \end{split}                                                        \tag{3}
$$
前两式取充分小 $\delta>0$。尤其排除了正谱从零密度软起始且没有底原子的情形。尚允许有非零有限边缘密度的连续谱，不能由此断言粒子。真正需要的是 (1) 中 $\log r$ 前的系数一，换成任意 $1+\epsilon$ 就不够得出第一式。

## 2　把中面上界改为平面积分

记 $c_k$ 为格轴值，$L_k=L(k/R,s)$。在[中面稿 (5)](isolation.md)以及[路径稿第 4 节](path.md)的单层版本中均可取
$$
                         b_i=K L_i .                               \tag{4}
$$
这里还未使用八腿式或局部比较 (L)。证明如下。中面稿把全正壁切为边长 $\theta R$ 的片，每片增益用该片中心到端点的缩放二点支付。可在片内取**任意**站作中心，片放入以它为心的稍大固定小盒即可，$\theta$ 预先取小使所有所需缓冲有余量。于是可按该片平均。也可直接在整张无限平面先铺满整片再限制到有限正盒，GHS 上盖仍成立。求和给 $K L_i$。向内移动有界物理厚度时 $L$ 的比值有界，由对数凸性及小正时间上下界。任意非负归一横向端窗再按端点平均即可。熵上界内的两个线性项用 $b_i\ge L_i$ 仍至多常数。

下面用 $v=n/R$。在格上先取[路径稿 (6)](path.md)的两张宽端窗，横向边长为充分大固定倍 $n$，其协方差 $a_n\asymp L_n/v^2$，对 $0\le s\le S$ 一致。原证明只用普通指数和轴向下盖。也可取两个单点，$a_n=c_n$。两种情形记 $A_v=-\log a_n$。由中面熵及 (4)，
$$
 \operatorname{avg}_{n/4\le i\le3n/4}
    \left[-\log L_i-\log L_{n-i}\right]
             \le A_v+K+\frac{K_1}{v}\partial_s A_v .              \tag{5}
$$
具体用中面稿 (10) 的端点平均，以 $Z\ge a_n$ 处理第三项，负三阶项由 GHS 延伸至全格，先在任意磁参数子区间积分再耗尽。因此 (5) 至少在 $s$ 的分布意义成立。左边的 $\log(1+a_n/(b_i b_{n-i}))$ 用 $\log(a_n/(b_i b_{n-i}))$ 下盖。$A_v$ 非减且右连续，零场取右极限。

在连续场，固定 $v$ 过格极限，(5) 左边改为 $\alpha$ 在 $[1/4,3/4]$ 上的均匀平均，时间分别 $v\alpha,v(1-\alpha)$。分离核与普通指数保证横面积分收敛，时间紧段内也由谱对数凸性一致。右边导数只取区间端点差即可。若二点径向，选单点版。设连续轴值为 $c(v)$，则
$$
         L(v)=2\pi\int_v^\infty w c(w)\,dw\asymp v c(v).
$$
上盖用轴值的正谱隙，下盖用 $[v,v+1]$ 及有界移层。因而写 $F(v,s)=-\log L(v,s)$ 时，两种相应选择均给
$$
             |A_v(s)-F(v,s)-p\log v|\le K .                        \tag{6}
$$
格上用宽窗，故 $p=2$。没有把 (6) 中的有界余项求导。

## 3　使两侧出现同一尺度平均

为在格上也用积分，令 $L(v,s)=L_{\lfloor vR\rfloor}$，下取整。对每个实 $v$，以 $n=\lfloor vR\rfloor$ 使用 (5)。格层平均与连续比例平均的误差有共同常数。确实相邻一层的对数差为 $O(1/R)$，由小正时间界及对数凸性，头尾不足一层的权重 $O(1/n)$ 乘 $O(v)$。取稍大常数处理 $1/v$ 前的非负导数项。$F$ 同样随 $s$ 非减。至此有
$$
 H(v,s):=\mathbb E_\alpha[F(\alpha v,s)+F((1-\alpha)v,s)]
          \le A_v(s)+K+(K_1/v)\partial_s A_v(s).
                                                                    \tag{7}
$$
使用 $S$ 右侧的人工延拓时，令 $F(v,s)=C_*v$，$A_v(s)=C_*v+p\log v$，$C_*$ 大到跳跃非负，$v$ 只需大于固定数。此时 (7) 保留，且 $\bar m=C_*$。格上的 $F(v,s)-v m(s)$ 在 $s<S$ 与实际格时的 $g$ 相差至多常数。

这里有一处符号问题。若直接把右端的导数用正向磁位移平均，分部积分会得到两份 $A_v$ 减去起点，不能直接把 (7) 当成随机推进不等式。要先平均距离，使导数前面的量与受控量一致。

取充分大的固定 $v_0$，对 $0<v<v_0$ 令 $F=A_v=0$，再增大 $K$，则 (7) 对全正轴成立，因为只有 $[v_0,4v_0]$ 需另付固定常数。全段
$$
 |A_v-F(v,s)-p\log^+v|\le K,\qquad |F|+|A_v|\le K v .
$$
下文记 $G(v,s)=F(v,s)-v\bar m(s)$。它和上节的 $g$ 至多差共同常数，短时约定同样如此。

令 $B$ 的分布是 $\alpha$ 的分布乘以 $2\alpha$，是概率。用独立同分布的 $B_j$，定义
$$
 \begin{split}
 h(z)&=\mathbb E\prod_{j=0}^\infty
                 \left(1+\frac{\prod_{k=1}^j B_k}{z}\right)^{-1},\\
 w_r(v)&=v^{-2}h(v/r),\qquad
 \kappa=\mathbb E[-\log B].
 \end{split}
$$
空积为一。因为 $1/4\le B\le3/4$，$0<h<1$，$1-h(z)\le K/z$。在 $0<z<1$，用前 $\lfloor\log(1/z)/(2\log 4)\rfloor$ 项得 $h(z)\le K\exp[-c\log^2(1/z)]$。分离第一项给
$$
       2\mathbb E_\alpha[\alpha^{-1}w_r(v/\alpha)]
             = (1+r/v)w_r(v).                                     \tag{8}
$$
于是
$$
 \int_0^\infty w_r(v)[H(v,s)-F(v,s)]\,dv
       =r\int_0^\infty \frac{w_r(v)}v F(v,s)\,dv-\kappa\bar m(s).
                                                                    \tag{9}
$$
先截在 $T$，第一项换元 $u=\alpha v$。若把上限 $\alpha T$ 补到 $T$ 才能使用 (8)，就多算
$2\mathbb E_\alpha\int_{\alpha T}^T \alpha^{-1}w_r(u/\alpha)F(u,s)\,du$，
其极限是 $2\mathbb E_\alpha[\alpha\log(1/\alpha)]\bar m(s)$，由 $F(u,s)/u\to\bar m(s)$。故 (9) 左边按截断极限理解。所有截断后的差有共同上盖和下盖，可在 $s$ 分布中取极限。代入常数函数一与函数 $v$（重新以这两个函数构造 $H$）分别得到
$$
      \int_0^\infty w_r(v)\,dv=r\int_0^\infty w_r(v)\frac{dv}{v}
                        =\kappa/r .
$$
令 $U$ 的密度为 $\kappa^{-1}z^{-3}h(z)$，故为概率且 $\mathbb E U=1$。

将 (7) 乘 $w_r$ 后积分，再乘 $r/\kappa$。用 (9) 和 (6) 的全段版本即得
$$
 \mathbb E_U F(rU,s)-r\bar m(s)
 \le p\log r+K+\frac{K_1}{r}\partial_s\mathbb E_U A_{rU}(s).
                                                                    \tag{10}
$$
右端常数吸收了 $\int_0^\infty z^{-2}h(z)|\log z|\,dz<\infty$。所有参数积分可先作用于光滑非负测试再取极限。这里权重的选择有两个用处。它保留了对数前的系数，且导数恰好也在 $U$ 的分布下出现。

令 $D_r(s)=\mathbb E_U[A_{rU}(s)-p\log^+(rU)]$，与 $\mathbb E_U F(rU,s)$ 之差有共同上盖。故
$$
        D_r-(K_1/r)\partial_s D_r\le r\bar m+p\log r+K .
$$
现在导数在同一侧，乘指数积分因子即可。具体从 $s$ 积至无穷，端点取右连续值，$D_r$ 有界，得到
$$
     D_r(s)\le r\mathbb E_Z\bar m(s+Z/r)+p\log r+K,
           \qquad Z\text{ 服从均值为 }K_1\text{ 的指数分布}.
$$
减去 $r m(s)$ 得 (1) 的上界。下界用 $L(0)$ 的统一上盖和正谱。全程没有将有限距离对数的一致值误差当作导数误差。

## 4　从平均到谱

正谱给 $g$ 在实际时间上非减，故 $U\ge1$ 的固定正概率和 (1) 即给正场紧段的 $g(r,s)\le K\sqrt r$。轴值只差 $O(\log r)$，由[路径稿 (6)](path.md)前的横向截断及有界移层，正窗按轴值夹住。对所有有有限上右导数的 $s$，(1) 右边至多 $p\log r+K_s$。为控制某个指定实际时间 $r$，把 (1) 的尺度改为 $r e^a$，$a=D\sqrt{\log\log r}$。因 $h$ 的小端上盖，取 $D$ 足够大后 $\Pr(U<e^{-a})\le(\log r)^{-2}$。即使格上取整，$U\ge e^{-a}$ 时横向谱的对数余项仍不小于 $g(r,s)$。故
$$
             g(r,s)\le p\log r+p a+K_s.
$$
这给 (2)。

在径向连续场，保留 (1) 的尺度平均，令
$$
        T(v)=\int_{[m,\infty)}e^{-v(E-m)}d\rho(E).
$$
先取磁谱。实际短时 $e^{mv}L(v)$ 在固定短时段有正下盖，可恢复 $g$ 的真实值。用 Jensen 得
$$
                 \mathbb E_U T(rU)\ge c_s/r .                     \tag{11}
$$
热谱按[共同谱底 (1)](../../20261213-single-source-dynamics/work/threshold.md)在长时可比，短时用谱单调性给正下盖。故 (2) 的相同下盖及 (11) 也给热谱。为完全避开短距热奇性，以下两种谱均可先换成 $e^{-v_0(E-m)}d\rho(E)$ 这一有限测度。事实上对 $v\ge v_0$，$L(v+v_0)\gtrsim L(v)$ 由对数凸与有界移层，热槽由两次长时比较即可。对 $v<v_0$ 用固定正下盖比较磁槽。于是对这两种有限测度仍有 (2) 和 (11)，以后下盖自动传回原谱。

设 $\lambda=E-m$。将 (11) 乘 $e^{-\delta r}$ 在充分大常数至无穷上积分。Tonelli 及
$$
        \mathbb E_U(\delta+U\lambda)^{-1}
            \le (1+\mathbb E U^{-1})(\delta+\lambda)^{-1}
$$
给 (3) 第一式，$\lambda>1$ 贡献有界。若有限谱在 $[0,\delta]$ 的质量为 $o(\delta)$，则 $v T(v)\to0$，由分部积分并按 $\lambda$ 在零附近和其余部分分开即可。且 $\sup_v v T(v)<\infty$，以 $K/U$ 为上盖将此极限代入 (11) 矛盾。最后取 $r=3\log(1/\delta)/\delta$，在 (2) 对应的有限谱中 $\lambda>\delta$ 至多贡献 $O(\delta^3)$，给 (3) 第二式。

同样的证明还说明，即使没有径向性，一般格及连续磁谱在有限右速点也有
$\int_{[m,m+1]}(E-m+\delta)^{-2}d\rho(E)\gtrsim_s\log(1/\delta)$，
因为可将 $p=2$ 的 (11) 乘 $r e^{-\delta r}$ 积分。没有用到孤立性、单粒子近似或不随格距变化的导数上盖。

## 5　零场为何仍特殊

在零场连续质量本身从正侧右连续，(1) 对单个场仍成立。格上逐一右连续不能给出对 $R$ 一致的模。若格上任意小正场就能压低很远距离的磁二点，而基本不影响固定距离二点，(10) 中的右端导数恰好允许这件事。正因如此，[八腿式](path.md)尝试在零场改用真实温度导数。它与本稿用的是同一个中面熵，但所需的局部响应比较不同。
