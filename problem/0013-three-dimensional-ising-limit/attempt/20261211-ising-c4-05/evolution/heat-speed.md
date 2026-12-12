# 普通速率一热浴的物理时间标定

**ising-05，条件证明。** 用[边提升 (1)–(5)](heat-edge.md)、[固定微观时间 (1)–(4)](heat-root.md)、07 [披露 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/shell/reveal.md)、[双后验 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/shell/metric.md)、[有号标定 (2)–(7)](../../20261211-ising-c4-07-radial-comparison/shell/calibration.md)及所列输入。07 的[加权热浴 (1)](../../20261211-ising-c4-07-radial-comparison/shell/heat.md)允许速度读取整面其它自旋。下文改用**普通速率一**。对远端预测的型常数见[本目录标定 (1)](calibration.md)，那里的常数是零微观时间读取的，不能直接移到这里。

## 结论

$L$ 为原面单站热浴，$B=I-T^2$。用[固定微观时间](heat-root.md)的 $\mathscr U,P,\rho$ 和 07 双后验 (2) 的 $U_0$。置
$$
        m=\frac{E_\pi[U_0\mid\eta_{\ne0}]}{a_0},\qquad
        c=\frac{\langle P1,Pm\rangle_{\mathscr U}}{\|P1\|_{\mathscr U}^2}.
$$
$m$ 的版本由对 $U_0$ 用 07 双后验 (3) 的连续逼近再按原点两值取平均确定。$0<c<\infty$ 只依赖原格。$0<t_0<t_1<\infty$ 时
$$
 \boxed{\qquad
   \lim_{R\to\infty}
     \sup_{\substack{t_0\le t\le t_1\\ |f|\le1,\ f\text{ 仅读半宽 }R\text{ 的面片}}}
      \|e^{-ctRL/2}f-T^{\lfloor tR\rfloor}f\|_2=0 .
       \qquad}                                                       \tag{1}
$$
各实际切线上，$(cR/2)\mathcal E$ 因而 Mosco 收敛到真实法向型，其中 $\mathcal E(f)=\langle f,Lf\rangle$。还可传递用普通热浴正边演化计算的位置、面记录与上端选择的联合信息，见[耗散稿](heat-entropy.md)。未证 (1) 的幂次速度。

## 物理一步的边表示

记 $\mathcal B_{ij}$ 为 07 双后验稿定义的非负配对测度，$\eta,\zeta$ 为其两侧上层图样，$R_{ij}$ 为同稿的正比值。定义 $\mathscr E$ 上的有界算子 $\mathcal N$，
$$
    \langle v,\mathcal N w\rangle_{\mathscr E}
             =\sum_{i,j} \mathcal B_{ij}(\overline{v_i(\eta)}w_j(\zeta)).
$$
确实两边际分别受 $C H_{ij}\pi$ 上盖。由 07 披露 (1)，两个核除以一份未披露负概率后受 $C e^{-2s}H_{ki}H_{kj}$ 控制，对时间积分求 $k$ 的和即可。故删去 $|i-j|>l$ 的误差在算子范数至多 $C\sum_{|j|>l}H_{0j}$。$a_i$ 有统一正下界。由 07 双后验 (1)，
$$
                  \langle v,B f\rangle
                     =\langle Dv,\mathcal N Df\rangle_{\mathscr E}
                         \qquad(v,f\in\operatorname{Dom}D).         \tag{2}
$$

补足 (2) 的型域说明。柱函数在普通 $L$ 的最大型域是型核。事实上柱 $v$ 在有限更新集 $\Lambda$ 下有
$$
 \|D_i e^{-s L_\Lambda}v\|_\infty\le
       (e^{C s H} z)_i,\qquad z_j=\|D_jv\|_\infty .
$$
对 $i$ 求半差，用[边提升 (1)](heat-edge.md)即得。$i$ 不更新时只少速率一的衰减，其余更新给正压缩的条件平均和 $C H_{ij}$ 控制的项。按有界时间段，右侧有固定可和上盖，Duhamel 比较两更新集时，较大集多出的每个 $(I-P_j)$ 作用在小集解上的上确界至多两倍该上盖。故有限更新集解一致趋于连续函数 $e^{-s L}v$，连续性用原面条件概率连续及有限矩阵指数。其半差上确界仍有可和上盖。把盒外记录填正给柱逼近，逐站支配即有型收敛。最后由 $\sqrt L e^{-sL}$ 有界，先固定 $s>0$ 对二次空间逼近，再在型域送 $s\to0$。故柱式延至 (2)。

对[固定微观时间稿](heat-root.md)的 $f_R$ 和 $x=Df_R$，有
$$
 \boxed{\qquad
                    \mathcal N x\ \text{表示}\ m .
       \qquad}                                                       \tag{3}
$$
这里表示指该稿 (2) 下的定义，依 $f_R$ 取 $J_R$。先限制 $|i-j|\le l$ 固定。07 双后验 (2) 的 $U_i$ 同样限制该距离，写作 $U_{i,l}$。则
$$
  R\sum_i\ \sum_{|j-i|\le l}
             \mathcal B_{ij}\!\left(|x_j(\zeta)-R_{ij}x_i(\eta)|^2\right)
                                  \longrightarrow0 .               \tag{4}
$$
逐固定距离用 07 有号标定 (6)–(7)。在给定下层 $\xi$ 后，将第 (7) 式括号乘 $\sqrt{R_{ij}}$，用 (6) 的四次矩及 Hölder，平方均值至多 $C_l R^{-\epsilon} H_i(\xi)^2$，此处 $H_i=h_i^{n_i}/g_{n_i}$ 是该稿单根振幅。两个核乘权用上述 $Ce^{-2s}H_{ki}H_{kj}$，再用该稿 (2) 求和即得 (4)。直径、最低高度只须有固定比例的余量，下文均按此用。

在配对中将 $x_j(\zeta)$ 换成 $R_{ij}x_i(\eta)$，对误差用 Cauchy、(4) 和第一边际上盖得到 $\sqrt R$ 倍边范数误差趋零。所得向量为
$$
             \frac{x_i}{a_i} E_\pi[U_{i,l}\mid\eta_{\ne i}].
$$
撤 $l$ 时，$\mathcal N$ 用算子范数尾。$U_{i,l}$ 的尾在 $\rho_{2,i}^{n_i}$ 和 $\rho_{2,i}$ 的二次范数一致趋零，由 07 双后验 (4) 的逐项可和界及该稿 (3) 证明末段换元。两种环境给定 $i$ 外记录时 $i$ 仍按 $\pi$ 的条件概率取值，因为 $h_i^N$ 不读 $i$，条件律连续。故同一尾部界用于条件平均。在 $x_i^2d\pi$ 下至多另付 $C d_i^{-3}$，由 $|x_i|\le C H_i$ 及 $E H_i^2\lesssim d_i^{-3}$，总和 $O(R^{-1})$。用 07 双后验 (3) 同样把 $U_i$ 换成固定大尺度的连续近似，最后送该尺度到无穷，证 (3)。同一输入给 $0<m<\infty$ 几乎处处及 $m\in\mathscr U$。由于 $P$ 秩一且不动方向严格正，$Pm=cP1$ 且常数如前。

## 消去快速部分

固定一个微观时间 $s>0$，记 $C_s=e^{-sL}$。由 (3)、[固定微观时间 (2)](heat-root.md)和 $S_sD=DC_s$，
$$
 \lim_{s\to\infty}\limsup_R
       \sqrt R\,\|S_s(\mathcal N-c I) D f_R\|_{\mathscr E}=0.        \tag{5}
$$
确实该列表示 $S_s^\circ(m-c)$，后者因 $Pm=cP1$ 在 $s\to\infty$ 时强趋零。注意 $S_s$ 作用在整个通量上。只把远端预测换成自己的热浴平均，不能直接把 $\mathcal N$ 与 $S_s$ 交换。

对于任意 $v\in\operatorname{Dom}D$，(2) 和交织给
$$
 \left|\langle v,C_s B f_R\rangle
               - c\langle Dv,D C_s f_R\rangle\right|
       \le \|Dv\|_{\mathscr E}
                         \|S_s(\mathcal N-c I) D f_R\|_{\mathscr E}.
                                                                    \tag{6}
$$
这一步不要求 $U_i$ 在全部记录上有统一上盖，也不用带 $U$ 速率的热浴。

## 时间积分

取 (1) 中的 $f$，先以固定 $\delta>0$ 置 $g=T^{\lceil\delta R\rceil}f$，$u_r=e^{-rB}g$。在 $0\le r\le t_1R$，(5) 对 $u_r$ 仍然一致成立。确实 $u_r$ 是 $T^{\lceil\delta R\rceil+2n} f$ 的 Poisson 凸组合，$n$ 的均值为 $r$。各项的最低高度至少 $\delta R$，面片直径为 $O(R)$。统一估计可按 $d_i=\delta R+\operatorname{dist}(i,\text{面片})$ 取下盖，或只留 $n\le(2t_1+1)R$ 的部分，余尾指数小，$DT^h$ 在 $h\ge1$ 二次有界由[层热浴 (1)](../layer.md)给出。由凸性得所称一致性。另有 $\|D u_r\|^2\le C_\delta/R$。

比较 $C_s u_r$ 与 $z_r=e^{-crL}C_sg$。差 $v_r=C_su_r-z_r$ 在零时为零，按 (6)
$$
   \tfrac12\partial_r\|v_r\|^2
        \le -c\|Dv_r\|^2
             +\|Dv_r\|\cdot\|S_s(\mathcal N-cI)D u_r\| .
$$
吸收一半负项后积分，(5) 给
$$
   \lim_{s\to\infty}\limsup_R\left[
    \sup_{r\le t_1R}\|v_r\|^2+
                \int_0^{t_1R}\|Dv_r\|^2dr\right]=0 .               \tag{7}
$$
固定 $s$ 时 $\|C_su_r-u_r\|^2\le C_\delta s/R$，$\|C_sg-g\|^2$ 同样，故半群二次比较成立。

最后去掉初始的 $T^{\lceil\delta R\rceil}$，在 $r\ge t_0R/2$ 时，用 $(1-x^h)^2\le h(1-x^2)$ 和 $B\preceq C L$ 给
$$
          \|(I-T^h)e^{-crL}\|_{2\to2}^2\le C h/r ,
$$
转置即可，$L$ 换为 $B$ 亦然。先令 $R\to\infty$，再令 $\delta\downarrow0$。对 $r=tR/2$，谱上一致有 $e^{-tR(1-x^2)/2}-x^{\lfloor tR\rfloor}=O_{t_0,t_1}(R^{-1})$ 于 $0\le x\le1$，即 (1)。实际切线上的半群强极限和 Mosco 上下界逐字采用 07 [加权稿 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/shell/heat.md)的变空间论证，替换为本稿的 (1) 及固定速度 $c$。
