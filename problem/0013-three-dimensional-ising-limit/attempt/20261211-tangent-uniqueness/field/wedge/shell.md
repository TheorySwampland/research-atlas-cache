# 角频带的首项等于光面接触波的位置谱

采用[迹窗 (1)–(2)](frame.md)、[角带 (2)](band.md)、05 [余项 (1)、(5)](../../../20261211-ising-c4-05/evolution/defect.md)、t16w [线段配对 (1)–(4)](../../../20261211-conformal-locality/shellflux/bridge.md)、02 [小幂回归 (1)](../../../20261211-ising-c4-02-entropy/infinite/weight.md)及各自候选输入。沿用 $U_r,\Pi_j,F,h$，$\mu_{\rm int}$ 是光向内部位置概率。写 $D_X(r)=D_X(r e)$，$e$ 是任意水平方向，$Z_X$ 是光面正长度上的接触波。角频率的符号约定不影响下面的等式。

## 单切线与回归平均

取 $\alpha\in C_c^\infty(0,\infty)$，$\phi\in C_c(\mathbb R\setminus\{0\})$。在每一枚实际切线上，
$$
 \boxed{\quad
 \lim_{R\to\infty}\int\alpha(s)\sum_j \phi(j/(Rs))
                              \|\Pi_j D_X(Rs)\|^2\,ds
               =2\int\alpha(s)ds\
                   \langle Z_X,\mu_{\rm int}(\phi)Z_X\rangle .
 \quad}                                                            \tag{1}
$$
右边先对非负 $\phi$ 用 $\sqrt{\mu_{\rm int}(\phi)}Z_X$ 的范数平方解释。有限质量衔接在下文给出。未在单切线上把 $s$ 平均删去。

若 C 失败，取 02 的小幂回归测度 $\pi$，$b_j=\int\|\Pi_jD_X(1)\|^2d\pi(X)$。存在 $0<c_*<\infty$，使
$$
 \boxed{\quad
       \lim_{R\to\infty} R\sum_j b_j\phi(j/R)
            =2\int\langle Z_X,\mu_{\rm int}(\phi)Z_X\rangle\,d\pi(X)
            =c_*\int\phi(z)\,\frac{dz}{z^2}.
 \quad}                                                            \tag{2}
$$
特别可对任一固定 $0<A<B<\infty$ 取区间指示，极限为 $c_*(A^{-1}-B^{-1})$，端点开闭无关。还得到
$$
       \lim_{\theta\to0}\frac1{|\theta|}
          \int\|D_X(U_\theta e)-D_X(e)\|^2d\pi(X)=2\pi c_* .         \tag{3}
$$
(3) 中的 $U_\theta$ 指平面旋转。没有推出单个 $j$ 的渐近，也没有排除 $c_*>0$。

## 全质量的望远镜和

对 $T\in2^\mathbb Z$ 记 $h_T(m)=h(m/T)$。$X_{[s]}$ 表按长度 $s$ 换单位。按 05 余项 (5) 末的换元，单点标架的等距识别下有
$$
             U_{X,p}h_T=\sqrt T\, U_{X_{[1/T]},p/T}h.
$$
此式先在 $m^2 e^{-t\sqrt{|p|^2+m^2}}$ 上由迹点标定验证，再用等距和 Laplace 唯一性。两侧平面旋转相容。固定 $0<c<C$，写 $P_R=\sum_{cR\le |j|\le CR}\Pi_j$。由[迹窗 (1)](frame.md)，对任意固定正紧段 $I$，
$$
 \begin{aligned}
     \int_I\|P_R U_{X,Rs}h_T\|^2ds
                  &\le C_I T^{-1},\\
     \int_I\|P_R U_{X,Rs}h_T\|^2ds
                  &\le C_I T\,a(X_{[1/T]})^2,\qquad
            a(X)=\|h\|_{L^2(d\rho_{0,X}/2)}\le C .
 \end{aligned}                                                      \tag{4}
$$
确实当 $Rs/T\ge1$ 时，用大动量角矩，再除以 $c^2R^2$。在较小段用 $\partial_\theta$ 是半径乘一阶动量导数，得同一个 $T(R/T)^2/R^2$ 上盖。$I$ 可用固定多个倍比段覆盖。次式直接用等距。

对每个固定 $R>0$，在这个角带内有
$$
              P_R D_X(Rs)=\sum_T P_R U_{X,Rs}h_T
                                      \quad\text{于 }L^2(I,ds).
                                                                    \tag{5}
$$
先把 05 余项 (1) 的高度保留为 $\delta>0$。减项 $Q_\delta$ 在角零次，被 $P_R$ 消去。剩下的质量函数是 $e^{-\delta\sqrt{m^2+R^2s^2}}$，可乘以 $\sum_T h_T=1$，因为 $F(0)=1$ 且无零质量原子。有限和的极限先用高度和等距。去掉高度时，$T$ 小端可用 (4) 次式，$T$ 充分大时第一式仍一致成立，因小动量界允许任意正高度，换元后高度为 $\delta T$。中间只剩有限档。两头按范数可和，得到 (5)。去高度后的 (4) 与 $R$ 无关，故 (5) 两端可对所有 $R$ 一致舍去。

## 反射谱中保留离零位置

先在 (5) 只用 $T\le L$，$L$ 为二幂数，所得质量窗正好是 $F(m/L)$。式 (1) 左边的测试只用 $j$ 的一个 $P_R$ 带。按 (4)，对平方范数积分及有界权的截断误差为 $O(L^{-1/2})$，对 $R$ 一致。固定 $L$ 时由[迹窗 (2)](frame.md)读到
$$
       \tfrac12\int\alpha(s)ds\
       \langle J_\ell[F(m/L)],\mu_{\rm int}(\phi)J_\ell[F(m/L)]\rangle .
$$
取 $\phi\ge0$。按质心和二阶矩，$0\le V=\sqrt{\mu_{\rm int}(\phi)}\le C_\phi\min(1,\Lambda)$，$\Lambda$ 为内部长度。于是
$$
                   V J_\ell[F(m/L)]\longrightarrow -2 V Z_X
                                      \quad\text{于内部二次空间}.    \tag{6}
$$
先取 $F$ 为紧支光滑偶函数的 Fourier 变换，支撑指变换前，半宽 $K$。t16w 线段配对 (3) 给 $\Lambda>K/L$ 处的精确等式，右端多因子 $F(0)$。在 $\Lambda\le K/L$ 用
$\|J_\ell[F(m/L)]\|\le C_F\sqrt L$ 及
$\|\mathbf1_{\Lambda>d} Z_X\|\le C d^{-1/2}$ 的二幂和，误差至多
$C_\phi L^{-1/2}(K C_F+\sqrt K |F(0)|)$。对所取的 Schwartz 函数 $F$，将其 Fourier 原像按位置二幂光滑分割，$K\ge1$，各层的 $C_F$ 和零点值对 $K$ 任意幂快降。由质量累计至多线性，$C_F$ 只用固定有限次 Schwartz 半范数。相加后得 (6)。这证明 (1)。一般测试分解成非负测试的线性组合。也可令 $\phi$ 随 $s$ 在共同离零紧带上连续变化，取有限个分离变量函数一致逼近，(4) 给一致上盖。

## 在无限测度下去掉高质量

取 $0<r<1$ 使 $\int b_X(1)^{r/2}d\pi<\infty$，$b_X(1)$ 为单位距应力迹二点。则
$$
                          \int a(X)^r d\pi<\infty .
$$
确实由 $b_X(t)=(4\pi t)^{-1}\int e^{-tm}m^4d\rho_{0,X}(m)$ 可得
$\rho_{0,X}([J,2J])\le C J b_{X_{[1/J]}}(1)$。用 $(\sum t_i)^{r/2}\le\sum t_i^{r/2}$，再按 $J\in2^\mathbb Z$ 积分和求和。高端用 $h$ 迅降，低端有 $h(0)=0$。

对 $T\ge1$ 用 (4) 首式的 $1-r/2$ 次和次式的 $r/2$ 次，对 $T<1$ 直接用次式。得
$$
       \int d\pi(X)\int_I\|P_R U_{X,Rs}h_T\|^2ds
                    \le C_I\min(T,T^{r-1}).
                                                                    \tag{7}
$$
两端平方根仍可和。故在 (1) 中可取回归平均。具体地仍先只取 $T\le L$，此时 $\int\|J_\ell[F(m/L)]\|^2d\pi<\infty$ 由平均谱 $d\bar\rho_0=(\pi/6)dm$，因此弱极限可直接支配收敛。由 (7) 对高端的一段作同一极限，$V J_\ell[F(m/L)]$ 在 $L^2(d\pi)$ 亦 Cauchy，极限由 (6) 识别。只涉及范数时可用各个有限段的 Gram 表。标架的可测性来自正高度迹点的 Gram 积分和 Laplace 逼近，光面配对也可由 (2) 前所用的[迹窗 (2)](frame.md)取极限获得。这样不须在有限谱外选定任何质量密度。

## 齐次系数

在平均版本的 (1) 改用 $\phi_s(z)=\phi(sz)$ 和 $\alpha(s)/s$，取 $\int\alpha=1$。因为 $\int\|\Pi_j D_X(Rs)\|^2d\pi=Rs\,b_j$，左边成为 (2) 的第一份极限。右边对 $s$ 在固定正紧段连续，由共同离零紧带的有限质量即得。让 $\alpha$ 向一点 $s=1$ 收缩，得到 (2) 中间的等式。极限泛函为偶正测度，$\phi(z)$ 换成 $\phi(tz)$ 后乘子为 $t$，故密度为 $c_* |z|^{-2}$。系数严格正由[一次逆尺度下盖 (1)](crest.md)的无伸缩版本。也可直接用该稿的非零检验，$G_c Z\ne0$ 蕴含某个离零紧带上 $\sqrt{\mu_{\rm int}(\phi)}Z\ne0$。后者证明不需要双楔定量误差。

极限测度不含离零原子，给区间版本。最后，(2) 在 $1\le |j|/R\le2$ 的上盖使
$R\sum b_j(1-\cos(j/R))$ 的高端 $|j|>KR$ 至多 $C/K$，低端 $0<|j|<R/K$ 亦至多 $C/K$。直接按二幂段使用 $1-\cos u\le\min(2,u^2/2)$ 即可。因此 (2) 允许测试 $2(1-\cos z)$，用 $\int_\mathbb R(1-\cos z)dz/z^2=\pi$ 得 (3)。
