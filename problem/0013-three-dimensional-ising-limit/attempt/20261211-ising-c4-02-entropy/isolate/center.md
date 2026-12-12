# 用磁点方向校准接触并取得超一次余项

ising-02（t17d），Lacia。固定[高质量 (1)–(2)](high.md)的三维临界 Ising 模型、单条实际切线和候选前提。另用本端[零向迹范数 (1)–(3)](../front/variance.md)、[回归 (1)–(3)](../front/balance.md)，所读 Git blob 为 a77af467、f47482ed。保留全部正质量输出。

## 读出导数

令 $z>0$，$H=M^2$，$L=H+z$，$R_z(m)=(m^2+z)^{-1}$。本页 $U_z=J R_z$ 表磁波，$\mathcal U(z)$ 表单磁输入稿的零向迹。用范数稿的记号
$$
 N(z)=\int R_z^3\,d\rho_X,\qquad
 \delta(z)=\frac3{N(z)}\int m^2 R_z^4\,d\rho_X,\quad
 e(z)=\frac{\delta(z)}3-\frac{\langle U_z,\kappa U_z\rangle}{4N(z)}.
$$
有两条逐参数等式
$$
 \boxed{\begin{aligned}
       \langle J R_z^2,\mathcal U'(z)\rangle&=-2N(z)e(z),\\
       \langle J R_z^3,\mathcal U(z)\rangle&=N(z)(1/2+\delta(z)-e(z)).
 \end{aligned}}                                                     \tag{1}
$$
首行的导数是普通 $z$ 导数。首槽 $J R_z^2$ 与 $\mathcal U'$ 按 $L^{3/2}$ 正负图配对，第二行同理。确实 $\|L^{3/2}J R_z^2\|^2=\int R_z\,d\rho_X<\infty$。对[磁输入 (2)](../front/magnetic.md)求导，有
$$
      \mathcal U'=-2 H J R_z^2
                     +\tfrac12 L\kappa U_z-\tfrac14L^2\kappa J R_z^2 .
$$
最后一项在首行配对中为零，因为 $\mathbf x=J1=LU_z$ 与 $\kappa J R_z^2$ 的质量图配对为零。按范数稿 (2) 后的逼近，$\kappa U_w$ 在 $w$ 正紧段上为质量一阶图的全纯波，故可对 $\langle\mathbf x,\kappa U_w\rangle=0$ 求导。全纯图证明也见[复参数稿 (2)](complex.md#质量图)。余下两项直接给第一行。第二行为范数稿 (1)。

## 接触和误差

对每个 $\epsilon>0$ 充分小，按高质量稿选 $\rho>0$，以同一小壳上盖 $\Omega_X$ 计。固定正紧参数段 $I$，记 $\partial=z\partial_z$。高质量稿 (2) 与 (1) 首行立刻给
$$
        \sup_{z\in I} |\partial^j e(z)|
                    \le C_{j,I,\epsilon}\Omega_X^{4/7-\epsilon}.
$$
这里及下文可以对任意固定阶 $j$ 使用，因为磁谱累积及归一给 $N$ 的共同上、下盖及所有固定阶导数上盖。由 (1) 第二行及 $c_X$ 不随 $z$ 变，还得
$$
       \sup_{z\in I}
       |\partial^j(c_X-1/2-\delta(z))|
                         \le C_{j,I,\epsilon}\Omega_X^{4/7-\epsilon}.
$$
因此令 $E$ 为范数稿的实参数非负余项，
$$
 \boxed{\quad
    E=e+\partial(\delta-2e)
      =\frac1N\|L^{-3/2}
                    (\mathcal U-(\delta+1/2)\mathbf x)\|^2,\qquad
     \sup_{z\in I}|\partial^j E(z)|
                        \le C_{j,I,\epsilon}\Omega_X^{8/7-\epsilon}.
     \quad}                                                         \tag{2}
$$
乘以 $L^{-3/2}$ 改用 $1+H$ 的图仅差固定参数段上一致有界的光滑乘子。取平方时先将 $\epsilon$ 减半。这里小的是整份归一化余项，未先作单磁压缩。

## 原格回归

取[小幂回归](../infinite/weight.md)所选测度和[有限表上盖 (3)](../glide/average.md#有限表控制)中的 $H_0(X)$，用下标区别于质量平方。选择足够慢的指数包络则 $\Omega_X\le C H_0(X)$，又有 $H_0(\sigma_sX)\le C e^{\lambda |s|}H_0(X)$，$\lambda$ 可充分小。若只需有限测度分支的共同上盖，也可用常数。对任意预定 $0<\theta<1$ 和 $1<\alpha<8/7$，在 $z=1$ 有
$$
          E_X(1)\le C_\alpha H_0(X)^\alpha,\qquad
                 |e_X(1)|\le C_\theta H_0(X)^\theta .               \tag{3}
$$
第二式用回归稿的
$$
        e_X(1)=\tfrac12\int_1^\infty
                  \big(E_X(t)-\partial\delta_X(t)\big)
                                      \frac{dt}{t^{3/2}}.
$$
该稿 (2) 的正弦核证明实际给 $|\partial\delta_X(1)|\le C_\theta H_0(X)^\theta$，在其中的有限差分和大半径积分分部均可预先增大次数。把参数 $t$ 依次换成 $\sigma_{-\log(t)/2}X$ 的单位参数，取 $\lambda$ 充分小即可积分。亦得
$$
       e_X(1)+\tfrac12\int_1^\infty
                    \partial\delta_X(t)\frac{dt}{t^{3/2}}
                         =O_\alpha(H_0(X)^\alpha).
                                                                    \tag{4}
$$
因 (2) 的符号，(4) 左边非负。

若所选 $m$ 的可积指数是 $0<r<1$，(3) 给 $E_X(1)^p\in L^1(m)$ 对一切 $p>7r/8$ 成立。在 $p$ 固定后才选 $\alpha,\rho,\lambda$。此外直接对 (3) 取小量集上的积分，得
$$
       \int_{\{H_0\le h\}} E_X(1)\,dm
                      \le C h^{\alpha-r}\int H_0^r\,dm .
$$
这条上盖本身对任意所示小量集成立，不需要小量集不变。它不与[回归平方的严格正号](../front/balance.md)冲突，因为正积分可能来自远离固定点集的部分。也不能从 (4) 去掉 $\partial\delta$ 项。
