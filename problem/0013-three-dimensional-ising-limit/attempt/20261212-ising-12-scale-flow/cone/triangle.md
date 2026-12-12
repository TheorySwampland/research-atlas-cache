# 小盘 Hardy 两端给出真光荷上谱的三角不等式

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的任一实际磁切线，取增广网。采用 06 [外正则盘交 (1)](../../20261211-c4-06-exterior-response/disk/intersection.md)、[Hardy 图交 (1)–(4)](../../20261211-c4-06-exterior-response/disk/hardy.md)、t16y [全方向谱带 (1)–(3)](../../20261211-scale-rigidity/traceprobe/band.md)、[实群换元 (5)](../../20261211-scale-rigidity/traceprobe/tube.md#一组共同光滑向量)及各自候选前提。坐标用[公共倍数](multiple.md#复方向曲线)的实二重覆盖。只用变权图和实 Lorentz 变换，不用余弦传播。

## 结论

把 $r\in\mathbb R^2\setminus0$ 对应到未来零向的矩阵 $rr^t$，令 $n(r)$ 为其空间单位方向。取
$$
       Q(r)=|r|^2Q_{n(r)},\qquad
       q_v(r)=\inf\{l\ge0:\mathbf1_{[0,l]}(Q(r))v=v\}.
$$
约定 $q_v(0)=0$，空集下确界正无穷。正负两方向记法按[条带稿 (4)–(5)](../strip.md#共向极限)识别。$U(g)Q(r)U(g)^*=Q(gr)$ 对 $g\in SL_2(\mathbb R)$ 成立，$Q_{n(r)}$ 的时间分量规范为一。对任意给定 $v$，

$$
  \boxed{\quad
      \sqrt{q_v(xr+yt)}
                \le |x|\sqrt{q_v(r)}+|y|\sqrt{q_v(t)}
                            \qquad (x,y\in\mathbb R).
         \quad}                                                     \tag{1}
$$

右边只需两条相异光线上的谱上端有限，平行时由齐次性。故两方向有界已经给出所有方向一致有界，$r\mapsto\sqrt{q_v(r)}$ 是实平面半范数。特别 t16y 的 $\mathscr B=\bigcup_{\lambda>0}\mathcal B_\lambda$ 对任意固定两个线性无关的 $r,t$ 满足

$$
   \boxed{\quad
      \mathscr B=\bigcup_{a,b<\infty}
               \big(\mathbf1_{[0,a]}(Q(r))\mathcal H
                    \cap \mathbf1_{[0,b]}(Q(t))\mathcal H\big).
       \quad}                                                       \tag{2}
$$

在任一正交单位基 $r,t$ 上，括号内的交空间包含于 $\mathcal B_{a+b}$。以下未将谱上端的和等同于算子和。

## 小盘变权图的下盖

取空间 $x$ 轴，用 $Q_+,Q_-$ 指两相反光荷，$B$ 是右楔推进。以原点为切点、中心 $s e_x$、半径 $s$ 的外正则盘记作 $D_s$，$c=1/(2s)$。设 $Q_+,Q_-$ 在 $v$ 上的谱分别支在 $[0,a],[0,b]$，其中 $a,b$ 有限。选取 $\alpha_s=s^{1/4}$，归一 Gaussian
$$
     \varphi_s(u)=(\pi\alpha_s^2)^{-1/4}
                           \exp\left(-\frac{u^2}{2\alpha_s^2}\right).
$$
在条带 $-\pi<\Im z<0$ 令
$$
       F_s(z)=\exp\{ic(ae^{-z}-be^z)\}\,\varphi_s(z)v .
$$
由两份标量预算，$F_s$ 分别属于
$e^{ic e^{-z}Q_+}\mathscr H$ 和 $e^{-ic e^z Q_-}\mathscr H$。例如提出第一因子后 $a-Q_+$ 在 $v$ 上为非负谱，另一因子只是标量。没有向量经一枚荷搬运后再由另一枚荷测谱。由 06 精确 Hardy 交，取
$$
       f_s(\xi)=\mathcal F_{u\to\xi}
                            \big[e^{iuB}F_s(u)\big],\qquad
                 T_s=\frac{s}{\pi}\log\Delta_{D_s} .
$$
该稿图范数等式给
$$
 \int\|f_s(\xi)\|^2d\xi=\|v\|^2,\qquad
 \int e^{2\pi\xi}\|e^{\pi T_s/(2s)} f_s(\xi)\|^2d\xi
             =e^{\pi^2/\alpha_s^2}\|v\|^2 .                        \tag{3}
$$

写 $h_s$ 为只把上式 $e^{iuB}v$ 换成 $v$ 后的标量 Fourier 系数，即
$h_s=\mathcal F[\exp(ic(a e^{-u}-b e^u))\varphi_s(u)]$。由推进强连续和实 Gaussian 集中，$\|f_s-h_s v\|_2\to0$，$\|h_s\|_2=1$。另有
$$
          \|(2s\xi+a+b)h_s(\xi)\|_2
                       \le C_{a,b}(\alpha_s+s/\alpha_s)\to0 ,
$$
直接微分相位和包络即可，实轴相位导数为 $-c(ae^{-u}+be^u)$。

任取 $\epsilon>0$。在 $2s\xi\ge-(a+b+\epsilon)$ 且 $T_s>a+b+2\epsilon$ 的联合谱段，(3) 第二式中的平方权至少为 $e^{\pi\epsilon/s}$，超过 $e^{\pi^2/\alpha_s^2}$。其余 $\xi$ 段由上段的集中式给 $o(1)$。故先得该 $T_s$ 高端在 $f_s$ 中的二次质量趋零，再以 $h_s v$ 替换得
$$
     \boxed{\quad
       \|\mathbf1_{\{T_s>a+b+2\epsilon\}}v\|\to0
                                           \qquad(s\downarrow0).
           \quad}                                                  \tag{4}
$$
将盘平移回原点只使固定输入多付趋零的强误差。选一列非例外半径，06 稿保证开盘和外正则盘一致。由 (4) 在 t16y 的 $R_{s,\lambda}$ 上对每个 $\lambda>a+b$ 得 $R_{s,\lambda}v\to v$。其任一弱聚点均由该稿 (3) 被 $P_\lambda$ 上盖，故 $v\in\mathcal B_\lambda$。谱族从右连续给 $v\in\mathcal B_{a+b}$。若 $a+b=0$，取所有正阈值的交。也可直接在外正则盘对每份截锥用单侧上盖证明。

## 换两方向

现在 $r,t$ 线性无关。翻转一枚的符号使 $\det(r,t)>0$。任取 $\alpha,\beta>0$ 满足 $\alpha\beta=\det(r,t)$，选 $g\in SL_2(\mathbb R)$ 使 $gr=\alpha e_1$、$gt=\beta e_2$。把上一节用于 $U(g)v$ 的两标准轴，得

$$
         q_v(xr+yt)
            \le(\alpha^2 x^2+\beta^2 y^2)
                    \left(\frac{q_v(r)}{\alpha^2}
                                    +\frac{q_v(t)}{\beta^2}\right).
$$
$\alpha/\beta$ 可以遍历全正半轴，取下确界即得 (1)，零值由极限处理。式 (2) 跟随。以上仅用精确交与必要谱上盖，没有声称小盘的变权图强趋到 $\mathcal B_\lambda$ 的投影。

## 高谱交的反向估计

对 $u$ 假定 $Q_+\ge a$、$Q_-\ge b$ 的两份谱支撑，$a,b$ 非负有限。则对任意 $0<\lambda<a+b$，有
$$
  \boxed{\qquad
     \|\mathbf1_{\{T_s\le\lambda\}}u\|\longrightarrow0,\qquad
            (1+e^{\pi(T_s-\lambda)/s})^{-1}u\longrightarrow0 .
         \qquad}                                                    \tag{5}
$$
先约定 $\|u\|=1$。设 $\mathscr S_s$ 是 06 的盘 Hardy 交。记标量内函数
$\Phi_s(z)=\exp(ic(a e^{-z}-b e^z))$。对任一 $F\in\mathscr S_s$，$\langle u,F(z)\rangle\in\Phi_s H^2$。确实以 $u$ 的高支撑将两个指数各自的下限先提到标量槽外，按单侧的收缩得到两个商均在 Hardy 空间。再像[公共倍数的同向交](multiple.md#弱极限方向)一样，依 $\Re z$ 的正负在两商中选择，另一个逆因子只付固定 $s$ 下的有限常数，即可同时除去。由边上等距，标量商范数不超过 $\|F\|$。

在条带两边 $L^2\oplus L^2$ 上取测试，只有上边分量，值为 $g_s(t)u$，其中
$$
           g_s(t)=e^{-ic\eta t}\varphi_s(t),\qquad
                        \lambda<\eta<a+b .
$$
其到 $\mathscr S_s$ 的投影范数至多为 $(\overline{\Phi_s(t)}g_s(t),0)$ 到标量 Hardy 空间的投影范数。后者的平方为
$$
    \int\frac{|\mathcal F(\overline{\Phi_s}g_s)(\xi)|^2}
                       {1+e^{2\pi\xi}}\,d\xi .
$$
按 (3) 后的相位导数估计，$2s\xi$ 集中于 $a+b-\eta>0$，故极限零。这里两边空间使用相同 Fourier 规范。

另一方面，用 06 的图等距，向量投影范数平方精确为
$$
        \int\langle x_s(\xi),
                (1+e^{2\pi\xi}\Delta_{D_s})^{-1}x_s(\xi)\rangle d\xi,
     \qquad x_s=\mathcal F\big[g_s(t)e^{itB}u\big].
$$
只要对图范数使用一次 Riesz 表示即可。因 $x_s-\widehat g_s u\to0$ 于二次空间，且 $|\widehat g_s|^2d\xi$ 使 $2s\xi$ 集中在 $-\eta$，上式下盖 $\|\mathbf1_{\{T_s\le\lambda\}}u\|^2-o(1)$。将 $\lambda$ 稍加大再用第一式给出 (5) 第二式。推导只处理每个门槛的两侧余量，未偷换变动图的弱极限与投影。

## 同一正定矩阵的两种分解

给定任一实正定二阶矩阵 $D$，写成
$$
      D=rr^t+tt^t=r'r'^t+t't'^t .
$$
取 $v$ 满足 $Q(r)\le a,\ Q(t)\le b$ 的谱支撑，$u$ 满足 $Q(r')\ge a',\ Q(t')\ge b'$ 的谱支撑。则
$$
      \boxed{\qquad
          a+b<a'+b'\quad\Longrightarrow\quad
                               \langle u,v\rangle=0 .
             \qquad}                                               \tag{6}
$$
确实 $g=(\det D)^{1/4}D^{-1/2}$ 把两份分解各送到一对正交基乘 $(\det D)^{1/4}$。把 $u,v$ 都用 $U(g)$ 搬运，四个门槛同除 $\sqrt{\det D}$。取严格中间值，分别用 (4) 和 (5)。将两份切盘各自平移回中心零只对固定输入引入趋零的范数误差，因而使用的投影是**同一份**中心盘的谱投影。这证明 (6)。

等价地，令 $G^D_\lambda$ 为所有上述高谱交在 $a'+b'>\lambda$ 时的闭线性张成，$L^D_\lambda$ 为所有上述低谱交在 $a+b<\lambda$ 时的闭线性张成。两种张成都允许遍历 $D$ 的全部两项分解。取缩放后再以 $g$ 搬回的中心盘，固定 $\lambda$ 的变权图第一块的每个弱聚点 $R^D_\lambda$ 满足
$$
       P_{L^D_\lambda}\le R^D_\lambda\le 1-P_{G^D_\lambda}.
                                                                    \tag{7}
$$
其中变权图使用门槛 $\lambda/\sqrt{\det D}$。两个闭空间是否互为正交补仍待证。上端正交性不是两荷可交换性的代用。

## 任意多个方向的共同矩阵

令 $0\ne v\in\mathscr B$，$u\ne0$ 可任意。写 $p_u(r)$ 为 $Q(r)$ 在 $u$ 上的谱下端。若 $\langle u,v\rangle\ne0$，则有一枚实对称非负矩阵 $X_{u,v}$ 使
$$
    \boxed{\qquad
           p_u(r)\le r^t X_{u,v}r\le q_v(r)
                           \quad\text{对全部 }r\in\mathbb R^2 .
           \qquad}                                                  \tag{8}
$$
特别上、下两列 $r_i,t_j$ 只须满足
$\sum_i r_i r_i^t=\sum_j t_j t_j^t$，便有
$\sum_i p_u(r_i)\le\sum_j q_v(t_j)$。
常数权可并入各向量。取 $u=v$ 时可在同一向量的全部上、下谱端之间选取一个二次型。选取可依赖两向量，没有给出公共算子值测度。

证明先限制到有限个方向。每份不等式是
$\langle X,N_j\rangle\le c_j$，其中内积取迹配对，$N_j$ 为正或负的秩一矩阵，$c_j$ 相应取 $q_v$ 或 $-p_u$。若不可行，有限维分离给一组 $a_j\ge0$ 满足
$$
              \sum_j a_j N_j=0,\qquad \sum_j a_j c_j<0 .
$$
具体地向量 $(c_j)$ 不在映射 $X\mapsto (\langle X,N_j\rangle)_j$ 的像加非负正交象限内，此锥闭，因为投到像的正交补后是有限生成锥。有限生成锥的闭性可逐次删去线性相关的非负系数，归约为有限个无关子族的锥。将 $a_j$ 归一到和一，在这组线性约束下最小化 $\sum a_j c_j$，取非零系数最少的最优解。至多四个系数非零，因为对称二阶矩阵加上和一约束只有四维，若更多，可沿一条保持约束的直线向两侧小动，由最优性保持目标值，走到首次一项为零。

两符号都需出现。若某侧只有一项，则秩一矩阵等于若干非负秩一矩阵之和，所有非零方向平行。此时同一算子谱上、下端的严格分离使两向量正交。否则每侧恰有两项。吸收 $\sqrt{a_j}$ 后，若共同矩阵秩一仍用前述论证，若正定则直接违反 (6)。故有限组可行。最后始终加入 $e_1,e_2,e_1+e_2$ 三个方向的上下限，使候选矩阵属于固定紧盒，因 $v\in\mathscr B$ 且下端均非负。有限交性质给全部方向同时成立的矩阵，下盖还给非负定性。

等价说法是，凡两有限族的预算冲突能由这种矩阵不可行性检出，低谱交和高谱交均正交。没有沿某一固定分解将 $Q(r)+Q(t)$ 的真实谱投影识别为 (7) 的任一端，也未证明该和不依赖于分解。
