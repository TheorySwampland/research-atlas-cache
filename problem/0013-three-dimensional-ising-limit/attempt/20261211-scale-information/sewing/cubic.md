# 三次读数的秩代价严格低于平方根

ising-04，Lacia。沿[固定副本 (1)、(3)](rank.md)的记号。采用本端[体谱比较](../pressure.md#输入)及[符号估计 (6)](../intertwine/momentum.md)、t16x [真面谱 (2)](../../20261211-ising-kac-fold/generator/spectrum.md#线性投影与谱密度)、t16w [点磁腿导数](../../20261211-conformal-locality/local/point.md#外侧条件代表)与[片区平移 (1)–(2)](../../20261211-conformal-locality/local/translation.md)、t16v [有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[开壳分隔](../../20261211-tangent-uniqueness/box/markov.md)及滑动幂等同题候选输入。下文单独处理四点累积量，不预设尺度律。

## 结论

令 $n=2$ 或 $3$，分别表示坐标面上的测试和全三维的体测试。选定紧支光滑根 $q$ 在负时间侧，所有测试支在固定的有界正侧盒 $B$，根与盒有正距。常数 $C_q$ 可依赖 $B$。取 $m\ge2$ 对独立副本，$H=(X^{(m)}(q)+Y^{(m)}(q))/2$，$D=X^{(m)}-Y^{(m)}$。协方差秩记为 $d\ge1$，$K(\ell)$ 为单份实际切线的二点，$A_\ell=\sqrt{K(\ell)}$。取任何实磁柱多项式 $G$，总次数不超过三。单轴时钟响应如[时钟 (1)](clock.md)，体窗时只移动第一坐标，另两坐标保持不变。则
$$
  \boxed{\quad
   |\mathcal C_X^{(m)}(G)|^2
       \le C_q\left(1+\frac{d}{m^2 K(d^{-1/n})}\right)
                                \operatorname{Var}G(D)
       \le C'_q d^{1-2a/n}\operatorname{Var}G(D) .
  \quad}                                                          \tag{1}
$$
两式常数均不依赖副本数、实际切线及测试的窗表或系数。$1/2<a\le b<3/4$ 如时钟稿。秩为零时响应为零。没有要求单轴读数先对称化。特别是响应本身在面上只付 $d^{(1-a)/2}$，严格小于 $d^{1/4}$，体窗只付 $d^{1/2-a/3}$，严格小于 $d^{1/3}$。以下论证用连续端，依时钟稿也给出沿实际原格列的固定测试上盖。体窗的[时钟证明](clock.md#实时钟的误差幂)中，归一 $R^{-2}$ 改为 $R^{-3}$，近端行和 $L^2 g_L^2$ 改为 $L^3 g_L^2$，误差正幂条件由 $2b<2$ 放宽为 $2b<3$。其余格层转移及复偏差估计不变。

## 用一枚线性磁窗剥掉全部断开项

单层测试场的谱密度记为 $c(p)$，按[面谱 (2)](../../20261211-ising-kac-fold/generator/spectrum.md)或[体谱 (6)](../intertwine/momentum.md)，在非零动量上
$$
   c(p)\asymp |p|^{-n} A_{1/|p|}^2,\qquad
   |\partial^\alpha c(p)|\le C_\alpha |p|^{-|\alpha|}c(p).
$$
取 $\chi$ 为固定光滑紧支函数，在 $B$ 邻域为一。先设其支撑与 $q$ 分离。置
$$
      u(x)=\chi(x) x_1\partial_1 (K*q)(x),\qquad
                      \widehat w(p)=\frac{\widehat u(p)}{2c(p)} .
$$
则 $E[D(w)D(f)]=\int u f=\mathcal C_X^{(m)}(D(f))$ 对所有测试窗成立，且 $\|D(w)\|_2\le C_q$。确实 $\operatorname{Cov}(D)=2K$，单轴相反伸缩时根的每层各给一半相同导数。$w$ 为光滑实窗，各阶导数有一致的 $L^1$ 与 $L^\infty$ 上盖。大动量用 $\widehat u$ 快速衰减，小动量第 $P$ 档 $|p|\asymp P\le1$ 上，$\widehat w$ 的 $j$ 阶导数至多 $C_{j,q} P^{n-2b-j}$。二幂分割后，逆变换零阶至多 $C_{N,q}P^{2n-2b}(1+P|x|)^{-N}$，各次导数再多相应的 $P$ 幂，故断言成立。$D(w)$ 可按紧支截断取均方极限。

只须处理奇部。考察
$$
            \mathcal R(G)=\mathcal C_X^{(m)}(G)-E[D(w)G(D)].
$$
它杀掉线性项。在三次项的槽 $(x,y,z)$ 上，写
$$
    C_v(x,y,z)=\int v(u)\,\kappa_4^X(u,x,y,z)\,d^n u,\qquad
    J= x_1\partial_{x_1}+y_1\partial_{y_1}+z_1\partial_{z_1}.
$$
则 $\mathcal R$ 的核恰为
$$
                       \frac1m\big(J C_q-2 C_w\big).                \tag{2}
$$
按独立副本拆分真实四点累积量，每组共同缩放给 $m/m^2=1/m$。单轴运动里第一、二组的负号分别由三枚差场腿的乘积及相反速度给出，故两组相加。断开项中，差场二点在 $t\mapsto-t$ 下不变，且根与零时差场的二点为零。因此每次只剩一枚根到差场的二点导数乘原差场二点，全部由同一枚 $D(w)$ 精确扣除。$D(w)$ 与三个差场的累积量有两份同号贡献，给 (2) 的二。

## 三个位置的两种距离

对 $(x,y,z)$ 在 $\operatorname{supp}\chi$ 内的互异点，按最近的一对分三类。以下写
$$
          |x-y|\asymp s,\qquad |z-x|\asymp |z-y|\asymp R,\qquad
                              0<s\le R\lesssim 1 .
$$
允许 $s,R$ 同阶；有限个大于一的档由常数吸收。对 $v=q,\partial_1 q,w$，以及任意固定有限阶的混合偏导，令
$$
        \mathscr D^\alpha=(s\partial_x)^{\alpha_x}
                         (s\partial_y)^{\alpha_y}
                         (R\partial_z)^{\alpha_z}.
$$
则对任意 $\epsilon>0$，有
$$
        |\mathscr D^\alpha C_v|
                \le C_{\alpha,\epsilon,q} A_R^2 (R/s)^\epsilon .
                                                                    \tag{3}
$$
$J C_q$ 同样成立。下面核对近距消去、外端可重叠和导数费用。

### 零阶消去

由 GKS 和 Lebowitz，在四个分离点上有
$$
      0\le-\kappa_4^X(u,x,y,z)
         \le K(|x-z|)K(|u-y|)+K(|y-z|)K(|u-x|).
$$
右边特意没有 $K(|x-y|)$。与 $|v|$ 积分后至多 $C_q A_R^2$，因 $K$ 在所用维数局部可积且远处有界。支撑不分离时也成立，先用分离点再去小带。原矩与各配对都无碰撞质量，由 Wick 和近对可积即知。

### 任意固定高阶先付 $A_s^2$

对 $C_v$ 的各个原矩和断开项分别证明 $|\mathscr D^\alpha|\le C_{\alpha,q} A_s^2$。两点项直接由点磁腿导数和 $K*v$ 的光滑性。对原四点，在 $x,y$ 各取半径 $c_0s$ 的小球，$z$ 取半径 $c_0R$ 的小球，$c_0$ 固定充分小。用光滑截断将 $u$ 的积分分到三个更小同心邻域及其余部分。微分所作用的截断只付与 $\mathscr D$ 相应的半径倒数。估计在这些位置的固定小比例邻域内一致。

* $u$ 在 $x$ 的小邻域时，写 $u=x+v'$，用平移转移 $x$ 导数，令靠近的两点一起动。先将两点各自换成半径 $c|v'|$ 的有界壳代表，乘积上确界至多 $C A_{|v'|}^2$。这对点磁窗逐次收缩成立。刚性平移整对的导数由[片区平移 (1)–(2)](../../20261211-conformal-locality/local/translation.md)给出，只用 $s$ 单位的导数，因该对可包在与另两点分开的半径 $O(s)$ 球内。$y,z$ 另外各取半径 $c s,c R$ 的代表，乘积范数至多 $C A_s A_R$。各处的平移过渡壳取为互不相交，故混合导数也只按这些固定比例的半径计价。$v$ 本身改作 $v(x+v')$，其导数有界。最后 $\int_{|v'|\le c_0 s} A_{|v'|}^2\,d^n v'\lesssim s^n A_s^2\lesssim1$，故总上盖为 $C A_s A_R\lesssim A_s^2$。$y$ 周围相同。$z$ 周围用 $R$ 换 $s$，其余两个代表只付 $C A_s^2$。
* $u$ 在剩余区且距 $x$ 至多 $C_0 R$ 时，三枚固定点各按比例小壳取代表，导数费用付清后是 $C A_s^2 A_R$。给 $u$ 用最近点距离 $d$ 的小比例壳，增加 $C A_d$。在该区对 $u$ 积分至多再付 $C R^n A_R$，故仍有上盖 $C A_s^2$。这里对任何固定位置组可在稍小邻域先固定 $u$ 的小壳，随位置对三个磁点作导数。邻域内 $d$ 可比，故积分的支配不随差商变化。
* $u$ 在 $C_0 R$ 以外时，三枚点的代表及导数的总上确界仍为 $C A_s^2 A_R$，支在半径 $O(R)$ 的球内，整体翻号奇。可用[点磁腿](../../20261211-conformal-locality/local/point.md)的外侧条件代表逐腿取导，保持奇性。对 $u$ 用半径 $c|u-x|$ 的代表，费用 $C A_{|u-x|}$。用[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)的未扣首项界，两处配对再乘 $C A_{|u-x|}/A_R$。故积分只付 $C A_s^2\int |v(u)| K(|u-x|)\,d^n u\lesssim C_q A_s^2$。$C_0$ 取充分大即可用此投影。

这些操作可先在各点彼此分离的光滑磁窗上实施。第一项先在 $|v'|>\delta$ 的外侧取点极限，再用上面的同一积分包络去掉 $\delta$。对混合导数，固定区域外的条件单点代表有全部阶的 $L^\infty$ 导数，另一种等价取法是按前引平移稿各小壳另加有限个互不重叠的过渡层。两者都允许其余腿在各自的小球内任意收缩。

### 插值与轴向运动

在以 $s,s,R$ 为三个位置单位的固定小立方内，当阶数为零有 $C A_R^2$，任意高阶有 $C_l A_s^2\lesssim C_l (R/s)^{2b} A_R^2$。对固定 $\alpha$ 取足够高阶的有限差分插值，即得 (3)。例如沿各固定单位向量用步长 $c(s/R)^{2b/l}$、精确到 $l-1$ 阶的差分即可，混合方向由极化得到。最后由共同平移不变性，
$$
     J C_q=(y_1-x_1)\partial_{y_1} C_q+
            (z_1-x_1)\partial_{z_1} C_q+x_1 C_{\partial_1 q}.
$$
这只用 $s,R$ 单位的导数。故 $J C_q$ 满足 (3)。对原来沿单轴运动的窗微分，可以先在互异点作实际运动再对运动参数积分，三点间距始终只改固定倍。估计 (3) 局部可积，允许送回零参数；不会产生接触项。

## 白化后的三腿算子

将 (2) 括号内的核乘三个位置上的 $\chi$。在三种最近点选择上作光滑二幂分割，记当前项为 $L_{s,R}$，其支撑符合 (3) 的距离条件，$\mathscr D^\alpha$ 作用在分割上只付常数。具体可先按三条边长分别作二幂分割，另两边的长档只差有界格数。令
$$
     B_{s,R}=(1-s^2\Delta_x)(1-s^2\Delta_y)(1-R^2\Delta_z)L_{s,R},
        \qquad W_t=(t^{n/2} A_t)^{-1}.
$$
$B_{s,R}$ 的上确界至多 $C_\epsilon A_R^2(R/s)^\epsilon$，支撑不变。把它当作从 $L^2(d^n x)$ 到 $L^2(d^n y\,d^n z)$ 的积分算子，有
$$
 \begin{aligned}
    \|B_{s,R}\|_{\rm HS}&\le C_\epsilon A_R^2(R/s)^\epsilon (sR)^{n/2},\\
    \|B_{s,R}\|_{\rm op}&\le C_\epsilon A_R^2(R/s)^\epsilon (sR)^{n/2}s^{n/2} .
 \end{aligned}                                                       \tag{4}
$$
第一项由支撑体积 $O(s^n R^n)$。第二项用固定 $x$ 后的体积乘积 $O(R^n s^n)$、固定 $(y,z)$ 后 $x$ 的体积 $O(s^n)$，对两种行和用 Schur。选取最近点对的**一端**作为输入单槽至关重要。

对窗的方差内积用 $\widehat f\mapsto \sqrt{2c}\,\widehat f$ 等距嵌入普通频率二次空间。故表示三次响应时，各槽须把核的 Fourier 变换乘 $(2c(p))^{-1/2}$，复共轭依配对约定处理。由谱估计及滑动幂，
$$
     \sup_{p\ne0}\frac{c(p)^{-1/2}}{1+t^2|p|^2}\le C W_t .
$$
可分别在 $t|p|\le1$ 及其外代入谱估计，用到 $b<n/2$ 和 $n/2-a<2$。于是从 $B_{s,R}$ 到所需张量，各个 Fourier 乘子算子范数的乘积至多 $C W_s^2 W_R$，(4) 的两种范数都可照乘。将每腿投影到所给窗口的 $d$ 维像上，Hilbert–Schmidt 范数既受原上盖，也受 $\sqrt d$ 乘上述单槽算子范数上盖。故投影后的范数至多
$$
 \begin{aligned}
   C_\epsilon (R/s)^\epsilon A_R^2 W_s^2 W_R\,(sR)^{n/2}\min(1,\sqrt d s^{n/2})
       &\le C_\epsilon (s/R)^{a-\epsilon}
                      \frac{\min(1,\sqrt d s^{n/2})}{s^{n/2} A_s}.
 \end{aligned}                                                       \tag{5}
$$
这里仅使用 $A_R/A_s\lesssim(s/R)^a$，并且没有把原磁首项的平方当成局部可积。取 $0<\epsilon<a$。先对 $R\ge s$ 求和，再在 $s=d^{-1/n}$ 的两侧分别按滑动幂 $a>0,b<n/2$ 求几何和，整个投影张量的范数至多 $C\sqrt d/A_{d^{-1/n}}$。对任意有限窗表，(5) 确保投影后的各部分可绝对求和，故未假定整份白化张量在无穷维上平方可积。

## 回到物理方差

在白化窗坐标上，三次系数张量的 Hilbert–Schmidt 范数至多为 $C\sqrt{\operatorname{Var}G}$，常数对 $2m\ge3$ 一致，直接用[副本投影 (3)](rank.md)。与 (2)、(5) 配对即得
$$
       |\mathcal R(G)|
             \le \frac{C_q\sqrt d}{m A_{d^{-1/n}}}
                         \sqrt{\operatorname{Var}G}.
$$
再对剥去的 $E[D(w)G(D)]$ 用 Cauchy 即为 (1)。偶部的响应为零，且与奇部正交。这一步没有用普通梯度的方差下盖。对一对副本可保留投影张量界 (5)，但未由此得到三次系数和物理方差之间的同一估计。

该上盖还不能排除 C 失败。以边长 $h$ 的面片或体盒铺开固定域，秩为 $h^{-n}$ 量级、$m$ 固定时，(1) 中允许的响应平方与方差之比仍可达 $1/(h^n K(h))$ 量级。且本稿只处理总次数三，未断言每个无尺度律场都可由三次响应检出。
