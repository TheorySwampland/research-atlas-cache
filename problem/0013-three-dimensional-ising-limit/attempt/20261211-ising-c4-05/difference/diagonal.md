# 等差对角线上的有限阶格差

**候选，待复核。** 用[共同点表 (7)–(8)](pair.md)、[一致实解析 (1)–(4)](analytic.md)、[原格单坐标差分 (4)–(5)](step.md#原格单坐标的两阶差分)、t16w [格差的 Fourier 论证](../../20261211-conformal-locality/fold/difference.md)及其上游。得到 C 仍需 07 端[消漂](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。双向结论另用 07 端[强版不变测度 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)。

## 格上读数

固定 $v=(1,1,1)$、$e=e_1$。$\Delta_j\sigma_x=\sigma_{x+e_j}-\sigma_x$，$\Delta^\lambda=\prod_{j=1}^3\Delta_j^{\lambda_j}$，允许零阶。取正奇数 $n$，$\alpha=(\alpha_1,\ldots,\alpha_n)$，各 $\alpha_i\in\mathbb N_0^3$，记 $|\alpha|=\sum_i|\alpha_i|,\ d=1+|\alpha|$。在题设临界自由原格上取
$$
  \boxed{\quad
       J_R(\alpha)=R^d
           \frac{E[(\sigma_e-\sigma_0)
                       \prod_{i=1}^n\Delta^{\alpha_i}\sigma_{Ri v}]}
                {E[\sigma_0\prod_{i=1}^n\sigma_{Ri v}]},
          \qquad R\in\mathbb N_{>0}.
      \quad}                                                         \tag{1}
$$
原点只用同一条单位格键。所有远端中心都在同一条体对角线上，间隔相等，差分仅在各自中心附近固定格数内进行。分母由 GKS 严格正。没有待选的几何站表、磁单位或微观平滑长度。

存在 $n_0$，对每个固定奇数 $n\ge n_0$，存在有限 $k=k(n)$，使下列条件分别等价于完整 Comparator C。

* 每个 $|\alpha|\le k$ 的 $J_R(\alpha)$ 均有极限。
* 只要求相邻半径的下式成立。
  $$
                  \boxed{\quad
       \max_{|\alpha|\le k}|R[J_{R+1}(\alpha)-J_R(\alpha)]|
                                  \longrightarrow0 .
                  \quad}                                             \tag{2}
  $$
* 加用强版不变测度时，只要求每个 $|\alpha|\le k$ 的 $R[J_{R+1}(\alpha)-J_R(\alpha)]$ 下极限非负或上极限非正，方向可随 $\alpha$ 选。

确切地，加用强版且 C 失败时，对每个这样的 $n$，有同一项 $\alpha$ 及 $c>0$，使
$$
 \begin{aligned}
          R[J_{R+1}(\alpha)-J_R(\alpha)]&\ge c ,\\
          R[J_{R+1}(\alpha)-J_R(\alpha)]&\le-c
 \end{aligned}                                                       \tag{3}
$$
分别在无穷多个 $[R_l,(1+c)R_l]$ 的全部整数半径上成立。两行各自有其区间列。这里没有有效的 $n_0,k$，也未证 (2)。若希望完全不引用未知的阶数，取任意大的奇数 $n$，各自对全部固定 $\alpha$ 要求上述逐项性质即可。

## 伸缩导数在一条线上检出

令 $N=n+1$，固定 $\mathbf p=(0,v,2v,\ldots,nv)$，对 $\mathbf x=(x_0,\ldots,x_n)\in\mathcal O_N$ 定义
$$
 \begin{aligned}
   P_X(\mathbf x)&=C_X(\mathbf x)/C_X(\mathbf p),\\
   W_X(\mathbf x)&=\left.\partial_t P_{\sigma_t X}(\mathbf x)\right|_{t=0}
        =P_X(\mathbf x)[V_X(\mathbf x)-V_X(\mathbf p)],\\
   \partial_\alpha^*&=\partial_{x_{0,1}}\prod_{i=1}^n\partial_{x_i}^{\alpha_i},
 \qquad
   Z_\alpha(X)=\partial_\alpha^* P_X(\mathbf p),\qquad
   \dot Z_\alpha(X)=\partial_\alpha^* W_X(\mathbf p).
 \end{aligned}
$$
$V_X$ 为[一致实解析稿](analytic.md)的对数伸缩导数。磁矩比的分母在变动 $\mathbf x$ 时始终固定。由[分离核连续性](../../20261211-conformal-locality/trace/compact.md)，这些有限阶导数随 $X$ 连续。对充分小的 $\rho>0$，常数 $k,c_1>0$ 可选到当
$$
        A(Y)>0,\qquad A(\sigma_sY)\le(1+\rho)e^{\rho|s|}A(Y)
                                                     \quad(s\in\mathbb R)
$$
时，对每个 $u\in[-1,1]$ 都有
$$
                \max_{|\alpha|\le k}
                     |\dot Z_\alpha(\sigma_u Y)|\ge c_1 A(Y) .      \tag{4}
$$

先用[共同点表](pair.md#共同模板与参考导数)的 $N=|D|+2$。对每个上述 $Y$ 至少有一对固定构形 $\mathbf x,\mathbf x'$ 使
$$
                    |V_Y(\mathbf x)-V_Y(\mathbf x')|\ge c_2 A(Y).
                                                                      \tag{5}
$$
构形来自有限张表，确实 $\dot F_j(\sigma_{s_j}Y)$ 就是将相应两点表共同放大 $e^{s_j}$ 后的 $V_Y$ 之差。更大的偶数 $N$ 可在每个构形中补上相同的固定数量单位对，彼此及距原组相隔大固定距离。按[远隔偶组 (8)](pair.md#远隔偶组的导数)对两构形分别拆组，所有新对的贡献在差中抵消，误差可小于 $c_2 A(Y)/2$。故每个充分大的偶数 $N$ 都可用 (5)，常数允许依赖 $N$。

反设 (4) 不成立，取 $Y_l$ 和 $u_l\to u$ 使每个固定 $\alpha$ 的左项除 $A(Y_l)$ 后趋零。置 $X_l=\sigma_{u_l}Y_l$。由[一致实解析 (2)](analytic.md)与普通分离核的解析上盖，$V_{X_l}/A(Y_l)$、$W_{X_l}/A(Y_l)$、$P_{X_l}$ 同时可在 $\mathcal O_N$ 的每个紧集上抽出共用小复邻域的局部一致收敛子列，极限分别记作 $V,W,P$。用可数紧集耗尽及 Cauchy 即可。$P$ 处处正，$W=P[V-V(\mathbf p)]$。各函数均对整个自变量构形的平移、正交变换及置换不变。

极限满足所有 $\partial_\alpha^*W(\mathbf p)=0$。故函数
$$
              (x_1,\ldots,x_n)\longmapsto
                   \partial_{x_{0,1}} W(0,x_1,\ldots,x_n)
$$
在一处的 Taylor 系数全部为零。穿孔三维空间内的互异构形空间连通，所以该函数处处为零。平移、旋转及点置换使 $W$ 的每一偏导为零。又 $W(\mathbf p)=0$，于是 $V$ 恒定。另一方面，(5) 的构形可固定为同一对，将它们缩放 $e^{-u_l}$ 就是 $V_{X_l}$ 的对应差，极限中仍有正下盖，矛盾。这证明 (4)。

如[共同点表 (1) 的选峰](pair.md#共同模板与参考导数)，对任意 $X$，取 $e^{-\rho|w|}A(\sigma_w X)$ 接近最大，再取最近整数作为读出时间。由 (4) 有
$$
             \sqrt{b_X(1)}\le C\sup_{j\in\mathbb Z}
                    e^{-\rho |j|}\max_{|\alpha|\le k}
                                |\dot Z_\alpha(\sigma_j X)| .       \tag{6}
$$
这里不再需要附加的有限时间表。

## 格上多坐标差分

在 $\mathbf p$ 的小固定坐标方框内，各站在三个方向的投影都分别互异，且在各方向有共同分隔。对相应格点表 $\mathbf z$，写 $C^{\rm lat}(\mathbf z)=E\prod_{i=0}^n\sigma_{z_i}$，$g_R^2=E[\sigma_0\sigma_{Re}]$。每个固定多重指标 $\beta$ 都满足
$$
       |\Delta_{\mathbf z}^{\beta} C^{\rm lat}(\mathbf z)|
                         \le C_\beta R^{-|\beta|} g_R^{N}            \tag{7}
$$
于略小的方框。纯坐标任意阶已见[转移证明 (4)–(5)](step.md#原格单坐标的两阶差分)。混合版给出细节。取支于原方框、在略小方框为一的光滑截断 $\psi$，令 $f(\mathbf z)=\psi(\mathbf z/R) C^{\rm lat}(\mathbf z)$。设 $M=3N$，$l=|\beta|+M+1$。由离散乘法式，
$$
   \|f\|_{\ell^1}\le C R^M g_R^N,\qquad
   \|\Delta_i^l f\|_{\ell^1}\le C_l R^{M-l}g_R^N
$$
于每个单坐标 $i$。在基本频盒中 $\max_i|e^{ip_i}-1|\ge c|p|$。故 $|\widehat f(p)|\le C_l R^M g_R^N(1+R|p|)^{-l}$，乘 $|\beta|$ 个格差乘子后积分即得 (7)。

沿 $R$ 读出轴距一单位的实际切线 $X$，若 $\mathbf z/R\to\mathbf x$ 在上述小方框内，则
$$
          R^{|\beta|}g_R^{-N}
                        \Delta_{\mathbf z}^\beta C^{\rm lat}(\mathbf z)
                         \longrightarrow \partial^\beta C_X(\mathbf x).
                                                                      \tag{8}
$$
零阶用[分离点收敛](../../20261211-tangent-uniqueness/fk/defect.md#从相离点传到整函数)。将每个单位差换成长度 $\lfloor hR\rfloor$ 的差除以该长度，等价于在所有相应偏移上平均原混合差。由 (7) 再加一阶，归一后的误差至多 $C_\beta h$。先取格极限，再送 $h\downarrow0$ 即得 (8)。

## 半径加一

将 $\partial_\alpha^*$ 的各导数换成格差，记为 $\Delta_\alpha^*$。分子和分母分别是 $\Delta_\alpha^* C^{\rm lat}(R\mathbf p)$ 与 $C^{\rm lat}(R\mathbf p)$。由 (8) 得
$$
       J_R(\alpha)\to Z_\alpha(X),\qquad
       R[J_{R+1}(\alpha)-J_R(\alpha)]\to\dot Z_\alpha(X).            \tag{9}
$$
核对第二式。用同一个 $g_R$ 作两半径的计算单位，分子另用同一个 $R^d$。对 $\Delta_\alpha^* C^{\rm lat}$ 和 $C^{\rm lat}$ 各把 $R\mathbf p\to(R+1)\mathbf p$ 展为固定个单位格步，乘 $R$ 后按 (8) 变成沿 $\mathbf p$ 的方向导数。商法则中分母下盖由 GKS 保证。另从 $(R+1)^d/R^d$ 得 $d Z_\alpha$。合起来正是
$$
           \left.\partial_t\left[
              e^{dt}\frac{(\partial_\alpha^* C_X)(e^t\mathbf p)}
                                    {C_X(e^t\mathbf p)}
                                      \right]\right|_{t=0}
              =\dot Z_\alpha(X) .
$$
这里 $g_{R+1}/g_R$ 的导数从未出现。因而 C 成立时，每项 $J_R$ 收敛且 (2) 成立。反过来有 (2) 则用 (9)、切线族的重标闭性及 (6) 得所有 $b_X(1)=0$。如果各 $J_R$ 有极限，则所有 $Z_\alpha$ 在全切线族上恒定，同样得 $\dot Z_\alpha=0$。由[迹判据](../../20261211-conformal-locality/stress/trace.md)和 07 端消漂即得两种逆向。

## 同一有限差分的两个严格符号

加用 07 端强版不变测度。C 失败时在非定常部分取 $\mu$ 满足 $\int b_X(1)d\mu=1$。有
$$
                        \int|\dot Z_\alpha|\,d\mu<\infty,
                     \qquad\int\dot Z_\alpha\,d\mu=0 .             \tag{10}
$$
对 $\dot P_X(\mathbf x)=W_X(\mathbf x)$ 先逐个固定点表用[一步稿 (8)](step.md#严格双向变号)的证明。$P_X$ 是同阶分离磁矩之比，未取对数。微分时每个紧集有统一正分母。在无穷测度情形，沿该稿使用可积 $H(X)$ 的常数倍作为[一致实解析稿 (1)](analytic.md)的 $a$。由同稿 (2)，$W_X$ 的每个固定阶导数在 $\mathbf p$ 附近均由 $C_\alpha H(X)$ 控制。故可在零积分内对 $\mathbf x$ 作相应导数。若取有限不变概率，则普通分离核导数有共同上盖。这证明 (10)。

由 (6)，某个固定 $\alpha$ 的 $\dot Z_\alpha$ 在正测度集上非零，故 (10) 给严格双向。再用 (9) 及[一步稿末段](step.md#严格双向变号)的伸缩小区间得到 (3)。目前未知能否由原格排除这种双向变化。
