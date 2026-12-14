# 任意低场方向的压力体，真实轨道上热与非热增量的区别

## 1　任意向量的结论

只在一枚**实际固定端** $Q$ 上取所有能量 $1<k_a<3/2$ 的磁偶、空间反演偶初级标量的实正交标准基，空表则下文没有非零方向。采用[局部作用第 2 节](entropyjumpaction.md)中只用 $Q$ 的构造、[远壁与条件估计](tracebalancegibbs.md)中只用 $Q$ 的部分、[初级场换元](tracebalancemap.md)和[熵体积稿第 4 节](entropyjumpvolume.md)中 $Q$ 的二点计算及相应候选输入。本节至第 3 节均不需要非固定切线存在。以下都是纸面候选。

置 $Y_A=(\mathcal O_a(\mathbf1_A))_a$，$p_a=3-k_a$，$\delta_s v=(s^{p_a}v_a)_a$。则对任意实向量 $v$ 存在
$$
  P(v)=\lim_{R\to\infty}\frac1{|B_R|}\log E_Q\exp(v\cdot Y_{B_R}),
                 \qquad P(\delta_s v)=s^3 P(v).                    \tag{1}
$$
$P$ 在任意紧球上一致强凸，且
$$
         c\sum_a |v_a|^{3/p_a}
                  \le P(v)\le C\sum_a |v_a|^{3/p_a}.               \tag{2}
$$
对 $v\ne0$ 令
$$
        F_v(s)=\log E_Q\exp\left(\sum_a s^{p_a} v_a
                                           \mathcal O_a(\omega^{p_a})\right).
$$
则[圆三球稿 (1)–(5)](tracebalancesphere.md)中的严格单调性和总量恒等式对每一 $v$ 都成立，只需取 $c_a=p_av_a$，归一化 $-c_0 V=3V P(v)$。也即整个压力可由球谐方差差值沿各条加权射线的严格正积分恢复，无须事先知道运动轨道。

## 2　体积极限

对实系数函数 $f=(f_a)_a$，模至多固定 $M$，支于 $N$ 个单位格立方，记 $A(f)=\sum_a\mathcal O_a(f_a)$。[实源上盖的证明](entropyjumppressure.md)只用 $Q$，给
$$
        0\le\log E_Q e^{t A(f)}
                       \le C_M (|t|+t^2) N .
$$
若 $f,g$ 的总支撑在 $N$ 只单位立方内，差的支撑在 $m\le N$ 只内，两对数配分的差至多 $C_M\sqrt{Nm}$。确实两倾斜律相对 $Q$ 的熵均至多 $C_M N$，因二倍配分上盖及凸性。对两份律分别用熵不等式和 $|t|=\sqrt{N/m}$ 控制作用差的均值，夹住对数配分差，$m=0$ 直接成立。若全域系数差模至多 $\epsilon$，将差除以 $\epsilon$ 用同一论证，费用至多 $C_M N\epsilon$。

先看大立方，内按步长 $(1+\eta)L$ 排边长 $L$ 的小立方，$0<\eta<1$，$L\ge1/\eta$。保留小立方的作用。删去的单位体元数占比至多 $C(\eta+1/L+L/R)$，其中 $R\gg L$ 为大立方边长。保留的小立方间有正缓冲，由[原格赔率](fielddisk.md)第 2 节传到 $Q$，逐只条件化，对数配分与小立方对数配分之和相差至多每只 $C_\eta$。故大立方单位体积对数配分的上、下极限都在小立方单位体积值的
$$
                  C_M\sqrt{\eta+1/L}+C_\eta L^{-3}
$$
以内。按 $L\to\infty$ 再 $\eta\downarrow0$ 得极限。大球也可同排，多出的边界项仍为 $O(L/R)$，故极限相同。加权齐性由 $Q$ 的缩放立得。对连续紧支的任意向量剖面 $f$，用同一分块及小立方上冻结系数，得到
$$
             R^{-3}\log E_Q e^{A(f(\cdot/R))}
                         \longrightarrow \int P(f(x))\,dx.         \tag{3}
$$
具体地，小立方单位对数配分在紧向量集上一致收敛，由前述 Lipschitz 估计及有限网。冻结误差按模连续性消去，保留和为 Riemann 和，删缝后再送 $\eta\downarrow0$。因此[圆三球稿第 4 节](tracebalancesphere.md)的反演截断同样适用 $f_a=v_a\omega^{p_a}$，给 $F_v(s)/s^3\to V P(v)$。该稿第 2–3 节只用 $Q$ 和 $v$，故单调性和总量如第 1 节所述。

## 3　对任意球壁的条件协方差下盖

令 $B$ 为单位球，$\mathcal S$ 其球面。对任意有界段 $|v|\le M$，按给定 $\mathcal S$ 后的 $Q$ 核再以 $e^{v\cdot Y_B}$ 倾斜归一化，记为 $\rho_v$。有统一矩阵不等式
$$
                    \operatorname{Cov}_{\rho_v}(Y_B)
                               \ \succeq\ c_M I                    \tag{4}
$$
在 $Q$ 球面几乎处处成立。

先取 $v=0$。在 $B$ 中取同心半径 $1/4$ 内球 $B'$，球面为 $\mathcal S'$。按更细的 $B'$ 外条件分解协方差，下界为
$$
      E_Q[\operatorname{Cov}_Q(Y_{B'}\mid\mathcal S')\mid\mathcal S].
$$
由正缓冲赔率，这个正半定矩阵至少为未给定 $\mathcal S$ 的平均乘一固定正常数。后者严格正定，由[反演二点计算](entropyjumpvolume.md)第 4 节及固定缩放。这里由小球的平均正性升为大球的一致正性，未假设每份小球边界都非退化。

对一般 $v$，由[条件次高斯 (3)](tracebalancegibbs.md)用于 $Q$，给定 $\mathcal S$ 后，$Y_B-E_{\rho_0}Y_B$ 的所有固定指数矩一致有界，故 $D=d\rho_v/d\rho_0$ 的倒数在 $\rho_0$ 下有一致二次矩。对单位向量 $u$，取两份条件独立副本，$Z=u\cdot(Y_B-Y'_B)$，则
$$
       (E_{\rho_0^{\otimes2}} Z^2)^2
       \le E_{\rho_v^{\otimes2}} Z^2\,
              E_{\rho_0^{\otimes2}}\big[ Z^2/(DD')\big].
$$
末因子一致有界，得 (4)。有限维可先取可数稠密表，再按指数矩延拓。

大球内排固定正比例体积的互离单位球，给定补集，其内独立且各为上述倾斜核。对数配分的 Hessian 为总场的协方差，条件分解及 (4) 给单位体积下界 $c'_M I$。传极限即得局部一致强凸性。$P(0)=0$ 且 $P\ge0$，故 $P(v)>0$ 对所有非零 $v$。在 $\sum |v_a|^{3/p_a}=1$ 取上下界，再用齐性得 (2)。

## 4　真实耦合的不同方向

本节另用[实际有限信息分支的局部作用](entropyjumpaction.md)、[面积级指数矩 (6)](entropyjumppressure.md)、[体积熵 (1)–(3)](entropyjumpvolume.md)、[热荷和秩一](criticalchannel.md)及其候选输入。把未出现的高于 $h$ 而低于 $3/2$ 的低场系数置零。取 $v_a=c_a/p_a$，$m_a=E_{\mu_1}Y_{[0,1]^3,a}$。若 $Y$ 的单位立方积分在方向 $u$ 上中心化后，给定同心 $L$ 球外的预测模至多 $C L^{-b}$，$b>1$，则对 $0<|t|\ll1$，
$$
 \boxed{\quad
 c_u t^2\le P(v+tu)-P(v)-t\,m\cdot u
        \le C_u
          \begin{cases}
             |t|^{3/(3-b)},&1<b<3/2,\\
             t^2\log^2(e/|t|),&b=3/2,\\
             t^2,&b>3/2 .
          \end{cases}
 \quad}                                                             \tag{5}
$$
下界取 $u\ne0$。一般方向可用偶部的 $d_->1$，在热荷 $\Lambda(u\cdot Y_{[0,1]^3})=0$ 的方向可用 $d_-+\gamma$，缩小秩一余幂 $\gamma>0$ 亦可。这里用[单通道稿第 2 节](criticalchannel.md)的两端预测估计中单端的热荷扣除，即远传至固定倍率前层的二次上盖，再以缓冲赔率变成上确界。它适用于单位盒的偶局部读数，低场由局部磁二次逼近，配对与热荷都连续。以下证明对任何直接给定的 $b$ 都适用。

证明。取 $B_R$ 中的整单位立方，令 $H_i=u\cdot(Y_i-m)$，按半径 $L=4,8,\ldots$ 给定同心球外的预测 $P_{i,L}$。以
$$
        H_i=(H_i-P_{i,4})+
          \sum_{4\le L<L_*}(P_{i,L}-P_{i,2L})+P_{i,L_*}
$$
分解。首差给定对应球外有统一居中次高斯界，由局部似然矩、$Q$ 的低场界及固定缓冲赔率。后差给定更大球外均值零，且模至多 $C L^{-b}$。差只读相应闭球。按 $O(L^3)$ 色分开互离扩大球，同色逐片条件化，异色 Hölder，故各档和的次高斯尺度至多 $C R^{3/2} L^{3/2-b}$。首项用常数档。末项直接用 $C R^3 L_*^{-b}$。余下碰球壁的 $O(R^2)$ 个单位立方部分积分只需每个固定剂量的对数矩为总计 $O_t(R^2)$，可用固定分色、缓冲赔率及单位球指数矩，中心化也如此。合并即得对中心化总积分 $\overline H_R=u\cdot(Y_{B_R}-m|B_R|)$，
$$
  \limsup_{R\to\infty}R^{-3}\log E_{\mu_1} e^{t\overline H_R}
        \le C\left(t^2\Big(1+\sum_{L<L_*}L^{3/2-b}\Big)^2
                        +|t| L_*^{-b}\right).
$$
$1<b\le3/2$ 时取 $L_*\asymp|t|^{-1/(3-b)}$，$b>3/2$ 时送至无穷。由[边界余项 (6)](entropyjumppressure.md)，
$$
       \log(d\mu_1/dQ)|_{B_R}
            =v\cdot Y_{B_R}-P(v)|B_R|+H_R^\partial ,
         \qquad \log E_{\mu_1} e^{2|H_R^\partial|}\le C R^2.
$$
故 $Q$ 上的压力增量由 $\mu_1$ 上的二倍剂量上盖与边界项按 Cauchy 控制。对两号 $t$ 得 (5) 上界，由凸性 $\nabla P(v)=m$，再用强凸性给下界。固定 $v$ 上一般方向的常数可在单位球一致。由齐性，$\nabla P(\delta_s v)_a=s^{k_a}m_a$。

特别对 $u=c=(p_av_a)_a$ 的**直线**增量有精确二阶式
$$
     P(v+tc)-P(v)-t m\cdot c
             =\tfrac12 t^2\sum_a k_a c_a m_a+o(t^2).
$$
确实在曲线 $\delta_{e^t}v$ 上 $P$ 严格按 $e^{3t}$ 乘，曲线与直线相差 $\tfrac12 t^2(p_a c_a)_a+O(t^3)$。在可微点附近全部次梯度趋于该点梯度，由局部 Lipschitz 及支撑不等式。于是直线校正正好减去 $\tfrac12 t^2\sum_a p_a c_a m_a$，用 $3P(v)=m\cdot c$ 即得。该系数的两倍为[真实迹协方差积分 (3)](entropyjumpvolume.md)。

本稿得到的是任意实低场耦合的压力体，以及真实临界轨道在其中的必要性质。没有把任意 $v$ 的有限体积倾斜认作实际临界切线，亦未排除在热方向之外存在其它临界耦合。
