# 真实局域实空间的跨切线紧性

采用[两面核](kernel.md)的记号、强收敛与条件，以及 t13v 的[楔与菱形 (5)][wedge]。给定一列 $X_j\to Y$ 的实际切线，对每个 $t,R>0$ 有
$$
      z_j\in V_{X_j}(Q_R),\quad\|z_j\|\le1
         \quad\Longrightarrow\quad e^{-tD_j}z_j
                \text{ 沿子列强收敛到 }\mathcal H_Y\text{ 中某向量}. \tag{1}
$$
这里 $D_j$ 是 $X_j$ 上的物理正能量，强弱收敛都用零时面有界连续片迹柱函数比较。该证明也给[单切线紧性](compact.md)的另一条路线。

## 纤维算子和真空分离

在[两面核](kernel.md)的零时面分割中取内方片 $u$ 严格包含半径 $R$ 圆盘，$m$ 为固定正宽方环，$v$ 为外部。下文省略随 $j$ 变动的概率下标。乘以 $\theta=\sqrt r$ 后，整份向量用
$$
        d\pi(m)\,\nu_m(du)\,\rho_m(dv)
$$
读二次范数。真空变为 $\theta_v(u)=\theta(u,m,v)$。内圆盘自伴元作用为 $J_m\otimes1$，故可先取 $z_j$ 在该表示中为 $J_m\theta_v$，$J_m=J_m^*$，
$$
       \int \|J_m\theta_v\|_{\nu_m}^2\,d\pi(m)d\rho_m(v)\le1 .        \tag{2}
$$
确实对片内乘法显然，重采样投影的参考律换成 $\nu_m$ 后平方根密度消去 $v$，见[半壳稿 (3)][split]。闭包中的向量按各自的二次范数以 $o(1)$ 逼近并稍作归一即可。

在极限 $Y$，有稠密值域
$$
    T:g(m,v)\ \longmapsto\
       \int\theta_v(\cdot)g(m,v)\,d\rho_m(v)
                  \quad\text{于 } L^2(d\pi(m)d\nu_m(u)).            \tag{3}
$$
该算子有界。若 $h(m,u)$ 与值域正交，则几乎处处 $\langle h_m,\theta_v\rangle_{\nu_m}=0$。取逐 $m$ 投到 $h_m$ 张成的正交投影，零向量时取零。它属于更大圆盘的代数。确实该代数包含 $u,m$ 的全部乘法，以及以 $u$ 为更新片、$u\cup m$ 为参考片的重采样投影，后者在上述表示中正是对 $u$ 投到常数。这些算子产生所有按 $m$ 分解的内侧矩阵单位，用可数柱表的逐纤维 Gram–Schmidt 或对 $h$ 作截断即可。该投影消去真空，由大圆盘的真空分离性得 $h=0$，证 (3)。没有要求 $J_m$ 在列上一致有界。

取固定有界连续柱 $g(m,v)$，则 $Tg$ 是
$$
             E[\,g(m,v)/\theta(u,m,v)\mid u,m\,]
$$
在真实面律下的读法。由[两面核末节](kernel.md)对 $\theta$ 和片条件期望的强收敛，$T_j g$ 强收敛到 $T_Y g$。特别，任何固定有界连续 $\phi(u)$ 都可在极限及列尾按同一精度由某个 $T_j g$ 在 $L^2(m,u)$ 逼近。只需先在极限用 (3)，再按 $\|T\|\le C$ 将 $g$ 取成有界连续柱。

## 虚时向量按内片展开

取任意弱零面向量 $b_j$，$\|b_j\|\le1$。记 $w_j=e^{-tD_j}b_j$，仍乘平方根密度读取。由 Bayes 公式及单面转移，
$$
       w_j(u,m,v)=\int b_j(G)\,
             \frac{r_*(u,m,v,G)}{\theta(u,m,v)}
                                      \,d\lambda_{m,v}(G).          \tag{4}
$$
$G$ 是高度 $t$ 的整面。以下证对任意精度，可以有限和
$$
 \sum_i\phi_i(u)w_{i,j}(m,v), \qquad
 w_{i,j}(m,v)=\chi_i(m,v)\int b_j(G)h_i(G)\,d\lambda_{m,v}(G)          \tag{5}
$$
在列尾的二次范数中一致逼近 (4)。$\phi_i,\chi_i,h_i$ 为固定有界连续局域柱测试，可取实值。

先按[两面核 (2)](kernel.md) 把 $r_*/\theta$ 换为 $r_{*,L}/\sqrt{r_L}$，误差逐样本至多 $CL^{-\alpha}$，故在 (4) 中二次代价至多同阶。固定 $L$ 后，按[两面核 (3)](kernel.md) 的强收敛，以有限个 $\phi_i(u)\chi_i(m,v_L) h_i(G_L)$ 的和逼近此比值。需要核实 $b_j$ 不有界时的代价。记比值的逼近误差为 $\delta(u,m,v_L,G_L)$，且 $dB=d\pi(m)d\nu_m(u)d\rho_m(v)$。由 Cauchy–Schwarz，
$$
 \left\|\int b_j\delta\,d\lambda_{m,v}\right\|_{L^2(B)}^2
 \le \int dB
       \left(\int |b_j|^2\,d\lambda_{m,v}\right)
       \left(\int |\delta|^2\,d\lambda_{m,v}\right).
$$
$G_L$ 与零时整面正距，给定 $m,v$ 后它对原局部边际的密度至多 $C_{L,t}$。故第二括号可改为同一常数乘 $G_L$ 的边际积分，余下依赖 $v$ 的部分仅用 $v_L$。第一括号对 $v$ 的其余记录积分后为 $E[|b_j(G)|^2\mid m,v_L]\le C_{L,t}$，由有界零时片和高整面的密度界。最后 $d\pi(m)d\nu_m d\rho_m(v_L)d\mathbb P(G_L)$ 与实际的有限记录联合律双向有界。故固定 $L$ 后，右端至多 $C'_{L,t}E|\delta|^2$，可以任意小。先截远端、再提高有限逼近精度的次序避免了对整张 $G$ 给定整张零时面作密度比较。

## 利用自伴性对换外记录

对 (5) 的每一项，有
$$
 \sup_m^{\rm ess}\int|w_{i,j}(m,v)|^2 d\rho_m(v)\le C_i
$$
因为 $m$ 与整面 $G$ 正距。于是与 $z_j$ 配对时，可以先将 $\phi_i$ 经 (3) 换成 $T_j g_i$，误差至多 $C_i^{1/2}\|\phi_i-T_j g_i\|_{L^2(m,u)}$。在每个 $m$ 处，内积取第二槽线性，换后的配对恰为
$$
 \begin{split}
 \int \langle J_m\theta_v,(T_jg_i)_m\rangle_{\nu_m}\,
                     w_{i,j}(m,v)\,d\rho_m(v)
   =\left\langle
      \int \overline{w_{i,j}(m,v)}\theta_v d\rho_m(v),
      \int g_i(m,v')J_m\theta_{v'}d\rho_m(v')
                       \right\rangle_{\nu_m}.                      \tag{6}
 \end{split}
$$
第二槽的 $L^2(m,u)$ 范数由 (2) 至多 $\|g_i\|_\infty$。第一槽趋零。为此，先将 $\theta$ 在 $dB$ 下以固定有限和 $\sum_l\alpha_l(u)\beta_l(m,v)$ 逼近，由[两面核](kernel.md) 的强收敛和密度双向界可行；测试均为有界连续局域柱。上一式的 $w_{i,j}$ 条件二次界让误差至多 $\sqrt{C_i}$ 乘该逼近误差。每项剩余的 $v$ 积分取共轭后，除去 $\alpha_l$ 与共轭符号，即为
$$
   E[\overline{\beta_l(m,v)}\chi_i(m,v)b_j(G)h_i(G)\mid m].
$$
先给定包含 $m$ 和 $\beta_l,\chi_i$ 的全部零时支撑的一枚有界方片。由[两面核 (4)](kernel.md)，$b_j(G)h_i(G)$ 对这枚方片的投影强趋零。再用有界乘法与条件压缩得结论。故 (6) 对 $m$ 积分趋零。各层精度先固定再送列，最后依次去掉误差，得到
$$
                   \langle z_j,e^{-tD_j} b_j\rangle\to0             \tag{7}
$$
对任意有界弱零 $b_j$ 成立。

## 紧性

任意有界向量列可对共同可数稠密柱表取弱收敛子列，因柱测试的 Gram 矩阵收敛，极限给 $\mathcal H_Y$ 中向量。对 $e^{-tD_j}z_j$ 这样取列，再用柱测试的对角列强逼近其弱极限。两者之差为有界弱零 $b_j$。由 (7) 以及弱零列与强收敛列的配对趋零，$\|b_j\|^2\to0$。这证明 (1)。特别，若 $z_j$ 另满足
$$
     \lim_{H\to\infty}\limsup_j
              \|\mathbf1_{\{D_j>H\}}z_j\|=0,                        \tag{8}
$$
则 $z_j$ 本身可取强收敛子列。沿 $t\downarrow0$ 的可数表对角抽取，用 (8) 得 $e^{-tD_j}z_j$ 在列尾一致逼近 $z_j$ 即可。

[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[split]: ../../20261211-ising-kac-fold/modular/split.md
