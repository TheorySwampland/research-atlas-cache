# 第四累积量齐次时的热指数与光锥长度

## 结果

沿用[单窗稿][one]及各引文的候选前提。对单条实际磁切线 $X$ 取 $K(1)=1$，$K$ 为径向磁二点，$U=-\kappa_4$。这里只假定
$$
            U(sx_1,\ldots,sx_4)=s^{-4d}U(x_1,\ldots,x_4)
                      \quad(s>0)                                    \tag{1}
$$
于全部分离点。无须二点齐次、整场伸缩酉、回归测度或四点反演协变。

* $K(r)=r^{-2d}$。t1 真热场的分离二点也有精确幂律，热维数 $2d<h<2$。真应力、热场和双磁在反射空间里共用一群伸缩酉，限于它们的向量闭包。若非固定，迹二点是严格正的 $B r^{-6}$，整条轨道闭包不交固定集。
* 02 真截锥长度的平方压缩在取对数半径后有标量乘子 $m$，在 $|\Im z|<1$ 全纯、模不超过一。非固定时，**每个非零参考波**严格损失长度平方，且
$$
             1-m(\xi)\ge (1-m(0))e^{-\pi|\xi|/2}
                    \qquad(\xi\in\mathbb R).                         \tag{2}
$$
  即使只知二点纯幂也有单波严格性，所需波的范围见第 4 节。若截锥模期望有有限极限，则每个固定倍率的高频带各自有精确亏损质量，见 (10)。

这里第 2 项的伸缩对称只通过磁四点传给一个二次型。没有把整场的尺度律当前提。也没有证出 $m=1$。

## 1　两点碰撞与真热标

对任意实际切线，取一张非负光滑紧支概率窗 $w$，$w_{r,x}=r^{-3}w((\cdot-x)/r)$。若 $f,g$ 支撑离 $x$ 有正距，则
$$
 U(w_{r,x},w_{r,x},f,g)
    =2K(w_{r,x},f)K(w_{r,x},g)+O_{f,g}(r^\gamma).                   \tag{3}
$$
这里 $K$ 也表二线性型。误差正是磁平方与外部磁对的负协方差。按 [t1 输入 (1)–(2)][in] 和结果库 `thermal-arm-sliding-bounds`，先在原格把磁平方投到固定正距离外，绝对一阶矩费用 $O(q_{rR}/q_R)$，偶投影另给 $O((q_R/q_{rR})r^\gamma)$。原格先取 $R\to\infty$。故四阶单独确定任意正距离二点，(1) 对 (3) 两边换单位、取 $f=g$ 再收窗给出 $K(r)=r^{-2d}$。特别 $1/2<d<3/4$，完整二、四阶矩齐次。

以 [t1 (3)–(5)][in] 的径向概率窗 $\phi$ 为热基准，$F_r=X(\phi_{r,0})^2$，$L(r)=\Lambda_X(F_r)>0$，$L(1)=1$。远热秩一给
$$
              L(r)=\lim_{a\to\infty}
      \frac{\operatorname{Cov}(F_r,\tau_{ae}F_1)}
           {\operatorname{Cov}(F_1,\tau_{ae}F_1)} .                 \tag{4}
$$
亦可把右侧两处远标同时换成 $F_s$，$s>0$ 固定。用 [热秩一 (3)][rank] 和[热荷上下盖][charge]，近远两标各自热荷均有相应正下界，故先传原格极限，余项相对大小 $O_{r,s}(a^{-\gamma})$。在 $L(sr)/L(s)$ 的比值中同用远标 $F_s$，按完整四阶齐次换单位，得 $L(sr)=L(s)L(r)$。局部有界，故 $L(r)=r^{h-2d}$。由热荷界 $L(r)\asymp r^{-2d}\limsup_R p_R/p_{rR}$（沿实现列），[滑动幂 (2)][in] 即给 $2d+\gamma\le h\le d_+<2$，$d_+$ 记该稿的热上指数。

按 [t1 (4)][in] 把中心化 $F_r$ 除以 $L(r)$ 作真热场 $\epsilon$ 的替身。立即得分离核 $\epsilon XX$、$\epsilon\epsilon$ 各自齐次，磁权 $d$、热权 $h$。特别 $\langle\epsilon(0)\epsilon(x)\rangle=c_\epsilon|x|^{-2h}$，$c_\epsilon>0$。这里只说分离核。

## 2　反射空间中的伸缩

取某一时间方向，反射空间中记 $\mathcal H_2$ 为开正半空间双磁测试向量的闭线性张成并加真空。按 (1)、(3)，
$$
       D_s[X(f)X(g)]=s^{2d}[X(f_s)X(g_s)],\qquad
                  f_s=s^{-3}f(\cdot/s),\quad D_s\Omega=\Omega       \tag{5}
$$
保持 Gram 矩阵。有逆 $D_{1/s}$，在测试向量上连续，因此为强连续酉群。对面内平移和正时间半群，交织参数乘 $s$ 的变换。分离点向量可先收窗，反射内积只用分离核。上一节的替身在反射空间强收敛，因为取任意两种近似尺度的内积有相同极限，用两侧独立投影和 [t1 分离替换][ins]。故 $D_s[\epsilon(x)]=s^h[\epsilon(sx)]$。

[单窗稿 (4)、(6)][one] 只需用伸缩，得到 $q(sr)/q(r)\to1$。$r^{-3}P_{r,A}(x)/q(r)$ 的反射极限为 $[T^0(x):A]$，同样由两端 (4) 的误差得强收敛。故 $D_s[T^0(x)]=s^3[T^0(sx)]$。守恒给 $\partial_j\Theta=-3\partial_i T^0_{ij}$。对 $j$ 取时间方向，右端在 $\mathcal H_2$ 中可由正时间和空间微分获得。积分到正无穷，因点迹向量范数 $O(t^{-3})$，即给 $[\Theta(x)]\in\mathcal H_2$ 且权为三。由此 $TXX,TT,T\epsilon$ 齐次。以上先对被一平面隔开的两组测试成立，分离点可在任意方向取时间轴，或用分离核解析性。

所以 $\langle\Theta(x)\Theta(0)\rangle=B|x|^{-6}$。若非固定，按[迹判据][trace]有 $B>0$。轨道闭包各场共享同一磁四点，故由 (3)–(5) 及守恒共享同一 $B$，闭包也不含固定点。特别，若题定原格在固定探针方差单位下**所有负第四累积量有全极限**，则各切线有同一 $U$。缩放任一切线时只改变磁单位，故 $U$ 在伸缩下乘一正连续标量，乘性给 (1)。按 (3) 所有切线二点相同。由 [t1 (3)–(5)][in]，原格 $q_R$ 和单位近邻积在间距 $R$ 的平行键协方差各自正则变化，指数分别为 $-2d,-2h$。后者在同一条列上以间距 $sR$ 和 $R$ 取分离双热标比即可。若此时仍有非固定标签，**全体**标签有共同 $B>0$。

## 3　线段传到截锥

用 [07 半空间实现 (1)–(4)][half] 的 $Q(x;y,z)$，定义域 $x\notin[y,z]$。由 (5) 知
$$
            Q(sx;sy,sz)=s^{-1-2d} Q(x;y,z).
$$
确实在任一严格分隔平面，$Q$ 把 $[\Theta(x)]$ 乘以质量平方的倒数，再与双磁配对。$\mathcal H_2$ 约化面平移与正时间半群，故 (5) 交织质量谱投影，质量倒数增加两次长度幂。先截谱再用半空间稿 (4) 撤截断。对每条内段用 [06 线段 (1)、(6)][seg] 的对数奇点系数，得 $\Lambda(sr,s\ell)=s^{-1-2d}\Lambda(r,\ell)$。对数换单位所加常数不影响该系数。

由 [t16w 单条线段 (1)][light]，记 $P(r,w)$ 为该稿中端点零值的二次原函数，$r\Lambda(r,rw)=-\partial_w^2P(r,w)$。于是 $P(sr,w)=s^{-2d}P(r,w)$。以 $D(a,b)$ 表该稿 Gaussian 波的参考长度与真长度平方差，则
$$
 P(r,w)=2\sqrt\pi\int_0^\infty l^{1/2}e^{-r^2 l}
          D\left(\frac{w}{4l},\frac{1-w}{4l}\right)\,dl,
 \qquad D(ta,tb)=t^{3/2-d}D(a,b).                                 \tag{6}
$$
第二式由第一式的 Laplace 唯一性及连续性，$a,b,t>0$。

按 [02 标量 (3)–(5)][scalar] 及 [t16w 单条选择第一步][sel]，采用半径空间 $L^2(\mathbb R_+,dR)$，$L$ 为参考 Bessel 变换后向实际内部空间的等距嵌入，$\Lambda$ 以下改指真截锥内部长度。单条纯幂二点已给
$$
                   \mathbf1_{\Lambda>l} L\mathbf1_{R\le l}=0.       \tag{7}
$$
不调用 02 标量稿 (6) 的伸缩酉。定义 $C=\Lambda L R^{-1}$，$R$ 同时指半径乘法算子。由 (7) 及尾积分，$C$ 延为压缩。写 $\delta=d-1/2$，(6) 的 $D(a,b)$ 是 $I-C^*C$ 在 $R F_a,R F_b$ 的配对乘共同正常数，其中
$$
             F_a(R)=(2a)^{-\delta}R^{d-1}e^{-R^2/(4a)} .
$$
$R F_{ta}=t^{(3/2-d)/2}V_{\sqrt t}(R F_a)$，$V_s g=s^{-1/2}g(\cdot/s)$。这些向量稠密张成，由变元 $R^2$ 的 Laplace 唯一性可见。因此 (6) 给 $C^*C$ 与 $V_s$ 对易。转到 $x=\log R$ 的单位坐标 $g\mapsto e^{x/2}g(e^x)$，$C^*C$ 就是 Fourier 乘子 $m$，$0\le m\le1$。

## 4　复权与任意单波严格性

先只要求二点纯幂。令
$$
 C_z=\Lambda^{1+iz} L R^{-1-iz},\qquad
 M(z)= C_{\bar z}^* C_z ,\qquad |\Im z|<1 .                        \tag{8}
$$
在真长度零谱上取零。$C_z$ 为压缩。事实上 (7) 给 $\|\mathbf1_{\Lambda>l} LF\|\le\|\mathbf1_{R>l}F\|$，乘 $2a l^{2a-1}$ 对范数平方积分，对任意 $a>0$ 得 $\|\Lambda^a LF\|\le\|R^a F\|$。先在半径支撑离零且有界的向量上验证弱全纯，(7) 给输出长度有共同上界，零端由正实幂控制。稠密及共同界给全空间全纯。故 $M$ 是条带内全纯的算子压缩，且
$$
                    M(t)=R^{it} C^*C R^{-it}\qquad(t\in\mathbb R).
$$

若一枚非零 $g$ 满足 $\|Cg\|=\|g\|$，则 $\langle g,M(z)g\rangle/\|g\|^2$ 由最大模恒为一。于是 $C^*C$ 在每个 $R^{-it}g$ 上为恒等。若 $g$ 几乎处处非零，Fourier 唯一性给这些向量稠密张成。所以 $D(a,b)=0$ 对全部正参数成立，[单条选择第一步][sel] 的轴图取等即给整场固定。特别可用任意单个 $R F_a$，不需要 (1)。

再取 (1)。用 Fourier 核 $e^{-i\xi x}$，则 $M(t)$ 的符号为 $m(\xi-t)$。取单位向量 $g_n$ 的 Fourier 模平方为零点的光滑偶近似单位。条带内的 $\langle g_n,M(-z)g_n\rangle$ 构成模不超过一的正规族，每个极限在实轴 Lebesgue 点均等于 $m$。故 $m$ 有模不超过一的全纯代表。若 $m$ 在实轴任一点等于一，即恒为一，上段给固定性。非固定时 $1-\Re m$ 是条带上的正调和函数。经 $z\mapsto\tanh(\pi z/4)$ 送到单位盘，Harnack 不等式给 (2)。于是每个非零 $g$ 都有 $\|Cg\|<\|g\|$，无须对 $g$ 的零点作任何假设。

## 5　有限模期望时每一倍率带的极限

取 [02 截锥稿 (1)][cone] 的**增广网**版本，沿 [单条选择][sel] 所用同一轴和同一单位时间点波，写 $p=d\,2^{-2d-1}$，$k(s)=ps-q(s)/s$。按该稿的模单调性 $K_*=\lim_{s\to\infty}k(s)$ 存在，容许正无穷。用 [02 Mellin (3) 及末节][mellin] 的 Gaussian 计算。这里以 (6)–(8) 得到的乘子 $D_0=1-m$ 代替该稿用群平均得到的亏损乘子。计算只用了二次型的 Mellin 对角化、点波与 $Q=b(Y^2+\Lambda^2)$，故可在单标签使用。具体地
$$
 p+s k(s)=C_d(1+s^2)^{(1-\delta)/2}
 \int_{\mathbb R} D_0(\xi)e^{\xi\arctan s}
      \left|\Gamma\left(\frac{1+\delta-i\xi}{2}\right)\right|^2
                  \frac{d\xi}{2\pi},\qquad
 C_d=2^{-\delta-2}/\Gamma(\delta).
$$
若非固定，(2) 给右侧至少 $c s^{1-\delta}$，故 $K_*>0$。同上引稿用 Stirling 式，令 $t=1/\arctan(1/s)$，则
$$
       t^{-\delta}\int_1^\infty\xi^\delta e^{-\xi/t}D_0(\xi)d\xi
              \longrightarrow 2^\delta K_*/C_d .                    \tag{9}
$$
若 $K_*<\infty$，则对每个 $0<a<b<\infty$，
$$
       \lim_{N\to\infty}\int_{aN}^{bN}(1-m(\xi))\,d\xi
                   =2^{2d+1}K_*\log(b/a).                          \tag{10}
$$
事实上将 $t=N/u$ 代入 (9)，得测度 $\mathbf1_{x\ge1/N}N x^\delta D_0(Nx)dx$ 的每个正实 Laplace 值趋于 $2^\delta K_*u^{-\delta}/C_d$。乘 $e^{-x}$ 后质量有界，尾由 $u=1/2$ 控制，故由唯一性收敛到 $2^{2d+1}K_*e^{-x}x^{\delta-1}dx$。在 $[a,b]$ 去权得 (10)。若 $K_*=\infty$，不把 (9) 升为逐带结论。

**剩余问题。** 除了给出短距离热指数，(1) 还强迫一条非固定切线在光锥上亏掉每一枚磁波的部分二次长度。但只靠 (7) 和伸缩并不矛盾。例如抽象取 $L=1$、$\Lambda=cR$、$0<c<1$ 就有 $m=c^2$，且上式给 $k(s)=p(1-c^2)s-c^2 p/s$，仍非降。此例不声称具备真实局域网。第 2 节的 $D_s$ 已搬运每一枚局部热场的真空向量。即使用[热生成全偶网][hot]，仍缺把热场的**作用**搬运到已有向量上的一步。两个热插入与一个磁对的矩阵元一般用六条磁腿。把 $D_s$ 延成整个偶网的几何作用并没有由 (5) 得到。

[one]: single.md
[in]: ../../20261212-ising-cft-independent/input.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[charge]: ../../20261211-tangent-uniqueness/thermal/charge.md
[ins]: ../../20261211-tangent-uniqueness/thermal/insertion.md
[trace]: ../../20261211-conformal-locality/stress/trace.md
[half]: ../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md
[seg]: ../../20261211-c4-06-exterior-response/filter/segment.md
[light]: ../../20261211-conformal-locality/light/single.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[sel]: ../../20261211-conformal-locality/light/selection.md
[cone]: ../../20261211-ising-c4-02-entropy/charge.md
[mellin]: ../../20261211-ising-c4-02-entropy/mellin.md
[hot]: ../../20261213-single-source-dynamics/work/hotnet.md
