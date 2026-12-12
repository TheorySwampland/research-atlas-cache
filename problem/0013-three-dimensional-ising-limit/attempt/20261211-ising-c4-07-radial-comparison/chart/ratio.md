# 两次位置读数的比值律

采用伸缩不变概率下[调和内积 (1)、(4)](../wave/gram.md)、[零质量角向内积 (4)](../commutator/boundary.md)以及 [02 的公共谱与位置边际 (1)](../../20261211-ising-c4-02-entropy/review/joint.md)。负半轴的增强只需调和内积和去掉转动后的普通范数全纯性。所有结论均依赖上述同题候选输入。只讨论 $B>0$ 的情形。

## 比值律和结论

在 $\mu$ 的公共谱点 $\omega$ 处，记相应的标量概率为 $\rho_\omega$。对同一谱点从该概率独立读两次位置 $x,y$，以 $Z$ 的平方模作谱权，所得测度记 $m(dx,dy)$。$Z$ 只在正长度紧带上用，先作两端截断再穷尽。由 [06 零集稿 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md) 没有落在坐标轴上的质量。对 $t=y/x$，伸缩和反射给出概率 $\alpha$，满足
$$
       m(dx,dt)=\frac B\pi\,\frac{dx}{x^2}\,\alpha(dt),\qquad
       \int |t|\,d\alpha(t)=1,\qquad \int t\,d\alpha(t)=0 .          \tag{1}
$$
这里左边用相同字母记推前。事实上可先在比值上乘任一有界非负窗，伸缩和反射不改此窗，所得第一边际仍是 $dx/x^2$ 的常数倍。对常数一用 02 的位置边际归一。交换两次读数给
$$
                 \int f(t)\,d\alpha(t)
                         =\int |t| f(1/t)\,d\alpha(t).
$$
这是在 $x$ 上用离零正紧窗后作 $x\mapsto t x$ 换元。取 $f=1$ 给 (1) 的绝对矩，再在同一紧窗中用条件质心零给有号矩。

结论为
$$
 \boxed{\begin{gathered}
     \alpha=\alpha(\{1\})\delta_1+a(t)\,dt,\qquad
        \int_{\mathbb R}
           \frac{t^2(1-t)^2}{1+t^2}|a(t)|^2\,dt<\infty ,\\
     a(-t)\text{ 在 }t>0\text{ 上有实解析版本，且延拓到 }\Re t>0
        \text{ 的全纯函数} .
 \end{gathered}}                                                    \tag{2}
$$
因而在 $Z$ 所见的几乎每个谱点，不可能有固定给定权重的两原子概率。确实，质心零迫使其两位置的比为固定负数，而有不同位置的抽样具有严格正概率。此处可以排除任何预先给定的可数权重集合。允许权重随谱点连续变化。[06 相位共振](../../20261211-c4-06-exterior-response/scalar/atom.md#分数质量与固定比例)对一般谱权已将固定异点比例限制在这类特殊两原子情形，(2) 是在 $Z$ 谱权上的进一步限制。

## 从调和内积提取密度

沿用 $N_p=\nu(p)Z$，令 $W_p=M N_p/p$，$U_p=(W_p,N_p)$，原点取零。写
$$
 \begin{aligned}
       Q(p,r)&=\langle N_p,N_r\rangle,\qquad
       H(p,r)=\langle W_p,W_r\rangle,\\
       K(p,r)&=Q(p,r)+H(p,r)=B(|p|+|r|-|p-r|).
 \end{aligned}
$$
按 (1) 与 $\int_{\mathbb R}(1-\cos x)dx/x^2=\pi$，
$$
         Q(p,r)=B\int\big(|p|+|rt|-|p-rt|\big)\,d\alpha(t).          \tag{3}
$$
这是将 $1-e^{-ipx}$ 与 $1-e^{iry}$ 相乘后取实部，虚部由反射为零。绝对可积性也可先对两位置各用一次 Cauchy 和有限边际范数。特别 $0\le Q(p,1)\le2B\min(|p|,1)$，且 $|\partial_r Q(p,1)|\le2B$，后者先按分布读。

对任意固定向量 $h\in\mathcal K\oplus\mathcal K$，
$$
         F(p)=\langle U_p,h\rangle,\qquad
                   \int |F'(p)|^2dp\le2B\|h\|^2 .                  \tag{4}
$$
事实上由 $K$，$U_b-U_a$ 对应 $\sqrt{2B}\,\mathbf1_{(a,b]}$，$a<b$。在其闭包上用这个等距对应即得 (4) 及 $F(0)=0$。因此 $Q(\cdot,1),H(\cdot,1)$ 都有平方可积的一阶导数。

取[角向内积 (4)](../commutator/boundary.md#与转动的首项)的 $L_r$。它是 $N_r$ 去掉相位导数后的余项，$L_r=\mathscr R(r)\partial_r Y_r^\natural$，$Y_r^\natural=\mathscr R(r)N_r$。写
$$
         A(p)=\langle N_p,L_1\rangle,\qquad
         C(p)=\langle W_p,M L_1\rangle .
$$
所引等式在 $r=1$ 给
$$
    A(p)+p C(p)=(2p-1)H(p,1)+pB+(1-p)\partial_r Q(p,1).             \tag{5}
$$
取截面的依据如下。$Y_r^\natural$ 在正实段于质量图范数中全纯延拓到小复邻域，见 [02 图估计 (4)](../../20261211-ising-c4-02-entropy/review/chirp.md#一枚切线上的全纯界) 的证明。因此 $L_r$ 在图中强连续。右侧 $\partial_r Q(p,r)$ 按 (3) 在 $p$ 的任一紧测试下随 $r>0$ 连续，因为 $\operatorname{sgn}(p-rt)$ 先对 $p$ 磨光后连续，且可用 $2|t|$ 支配。故在双变量分布等式中可取 $r=1$。也可先在几乎处处的 $r>0$ 证明，再用齐次性。

对 (5) 作 $p$ 导数。按 (3)，在整条实轴上
$$
            \partial_p\partial_r Q(p,1)=2B p\,d\alpha(p).
$$
除了 $2B p(1-p)d\alpha(p)$ 外，所得每项除以 $\sqrt{1+p^2}$ 后都在 $L^2(dp)$。确实 $H,\partial_r Q$ 有界，$A',C',\partial_p H$ 用 (4)。尚有 $C/\sqrt{1+p^2}$，用 $C(0)=0$ 与 $\|C/p\|_2\le2\|C'\|_2$，此后一条在正负两半轴分别分部积分并用 Cauchy 即得。于是 $p(1-p)d\alpha(p)/\sqrt{1+p^2}$ 有平方可积密度。$\alpha(\{0\})=0$，得 (2) 第一行。这里 $p=1$ 的对角质量没有被检测到。

## 两个动量异号时移动质量积分线

只用 $Y_p^\natural$ 的普通范数，先注意该波在 $\Re p>0$ 全纯，在闭子扇区有 $C\sqrt{|p|}$ 的上盖。事实上 [02 图稿](../../20261211-ising-c4-02-entropy/review/chirp.md#一枚切线上的全纯界) 中
$$
        Y_p^\natural=\frac{p^2}{2}\kappa Z_p+
                        \frac{p^2}{p^2+M^2}(v_p-2p v'_p)
$$
的第一项只须 [02 长度核 (3)](../../20261211-ising-c4-02-entropy/contact.md#零质量边界值) 的指数衰减与二阶长度上盖，另一项作有理质量积分。故普通范数的全纯性不需要 $\Re(p^2)>0$。用负实半轴对应的 $Y_{-p}^\natural$ 同样成立。

把正质量内部空间写成 $L^2(dM;\mathcal V)$，伸缩取标准标架，静止自旋 $S$、横反射 $\mathfrak r$ 不依赖 $M$。令
$$
           A_\pm(M)=(\mathfrak r Y_{\pm1}^\natural)(M),\qquad
           a_\pm(u)=e^{u/2}A_\pm(e^u).
$$
这里 $A_\pm$ 与 (5) 的标量 $A$ 不同。对实 $s$，$\mathfrak r Y_{\pm e^s}^\natural(M)=A_\pm(M/e^s)$，故 $a_\pm(u-s)$ 在 $L^2(du;\mathcal V)$ 中关于 $s$ 全纯到 $|\Im s|<\pi/2$。对 $u$ 作 Fourier 变换，在每个有界频段上延拓就是乘 $e^{-i\xi s}$。穷尽频段，得 $e^{c|\xi|}\widehat a_\pm(\xi)\in L^2$ 对任一 $c<\pi/2$。因此 $a_\pm$ 有全纯代表，且在每条较小闭条带上水平二次范数一致有界。以下对第一槽按共轭变量的惯例延拓，即 $A_+(z)$ 在第一槽内写为 $A_+(\bar z)$ 再按内积反线性取值。

记 $P_j$ 为自旋 $j$ 投影。对 $p>0$，把表示 $N_p=\mathscr R(p)Y_p^\natural$ 代入 $Q(p,-1)$，第 $j$ 项为
$$
   \int_0^\infty
       \left(\frac{p+iM}{p-iM}\frac{1+iM}{1-iM}\right)^j
       \left\langle P_j A_+(M/p),P_j A_-(M)\right\rangle dM .        \tag{6}
$$
对 $j>0$，将 $M$ 换到射线 $e^{i\theta}(0,\infty)$，$0<\theta<\pi/2$。两因子模均至多一。对 $j<0$ 取 $-\pi/2<\theta<0$，倒数的模至多一。$j=0$ 可随正号处理。先对实 $p$ 在 $u=\log M$ 平移水平线。积分等值可用矩形两端取子列得到，因为上述两个波的每条水平二次范数一致有界，故乘积在有限宽条带可积。对整个同号自旋和用正交性及 Cauchy 取绝对积分上盖。

现在允许 $|\arg p|<\pi/2$。对正自旋选
$$
              0<\theta<\pi/2,\qquad 0<\theta-\arg p<\pi/2 ,
$$
负自旋同时改为下半区间。每个 $p$ 附近均可固定这两角。因而 (6) 的旋转后积分仍留在波的全纯条带内，两个相位的对应幂仍为压缩。按上述第一槽约定，得到在 $\Re p>0$ 全纯的 $Q(p,-1)$。严格地，固定一对角时参数域是含正实轴的扇区，用较小扇区的二次范数界对自旋和与积分取局部一致极限。不同角在交集由唯一性给同一函数。每个闭子扇区有
$$
                      |Q(p,-1)|\le C\sqrt{|p|}.                     \tag{7}
$$
由 (3) 在 $p>0$ 取二阶分布导数，$-Q''(p,-1)/(2B)$ 正是 $a(-p)$，得到 (2) 第二行。特别由 Cauchy 上盖，
$$
       \left|\left(p\frac d{dp}\right)^k a(-p)\right|
                       \le C_k p^{-3/2}\qquad(p>0).
$$

## 未决项

当 $B>0$ 时，(1) 使 $t<0$ 的一次绝对矩恰为 $1/2$，故该半轴的密度不能恒零，除离散零点外必为正。单凭 (2) 不能排除这类解析密度。$p,r$ 同号时，(6) 的两个因子变成一正一倒，不能按同一方向平移整个积分线。$a(t)$ 在 $t>0$ 仅有上面的加权二次估计。
