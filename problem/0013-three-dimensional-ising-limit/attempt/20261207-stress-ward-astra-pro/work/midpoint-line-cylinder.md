# 两枚固定磁端之间逐条格线的 Ward 抵消

取原磁窗的上端 $y$、下端 $z$，$q=e_1$ 为平移方向，横截面坐标为 $(t,n)=(e_2,e_3)$。写 $M=(y+z)/2$，$M_\perp=(M_t,M_n)$。在原非零接触记录上 $G(y,z)\asymp a_R=\chi_R/R^3$，$\delta_R=Ra_R$。对 $E=-(B_4+B_6),-B_4,B_6$，用同一固定端点对测量完整 $q$ 线
$$
 V_E(u)=\frac{R}{2G(y,z)}\sum_{m\in\mathbb Z}
          \langle E(mq+u)\sigma_y\sigma_z\rangle,\qquad u\in\mathbb Z^2 .
$$
四次、六次各自都包含全连通项及所有分裂。在两端法向缓冲中，逐线有
$$
 |V_E(u)|\le C\delta_R\,(1+|u-M_\perp|_\infty)
                 \frac{\log^2(2+R)}{R^2}+CR^{-6},
 \qquad |u-M_\perp|_\infty\le cR .                                   \tag{1}
$$
因此在横截面半径 $b\le cR$ 的整根无限柱中，
$$
 \sum_{|u-M_\perp|_\infty\le b}|V_E(u)|
  \le C\delta_R(b+1)^3\frac{\log^2(2+R)}{R^2}+C(b+1)^2R^{-6}.        \tag{2}
$$
对每条线先独立求和即可取绝对值，两枚磁端也分别固定。横截面可取任意子集，可与原物理上半空间相交，三个 $E$ 使用同一选择。取
$$
 b_R=\left\lfloor (R^2/\delta_R)^{1/3}/\log(2+R)\right\rfloor        \tag{3}
$$
使 (2) 为 $O(1/\log(2+R))$。$\delta_R\gtrsim R^{-2/3}$、$\delta_R\le C$ 给 $R^{2/3}/(C\log R)\le b_R=o(R)$。

## 横截面中两个通量分量的离散散度

在磁端之外，原局部条件均值给 $E$ 的两磁端矩等于
$d_X(k_E\sigma_X+\ell_E\sum_{i=\pm t,\pm n}\sigma_{X+i})$ 的矩，$d_X=\sigma_{X-q}-\sigma_{X+q}$。[原系数的条件代数](fixed-root-cancellation.md) 对 $i=t,n$，记 $U=u+i/2$，定义 $q,i$ 面元的整线剪切
$$
 H_i(U)=\frac{R}{2G(y,z)}\sum_{m\in\mathbb Z}
  \left\langle (\sigma_X\sigma_{X+q+i}-\sigma_{X+q}\sigma_{X+i})
                         \sigma_y\sigma_z\right\rangle,\qquad X=mq+u .
$$
将整根线上 $m\mapsto m\pm1$ 的平移作完，$k_E$ 项为零；$+i,-i$ 两横邻正好留下相邻面的差：
$$
 V_E(u)=\ell_E\sum_{i=t,n}\big[H_i(u+i/2)-H_i(u-i/2)\big].           \tag{4}
$$
从每个普通四点矩先减去真空配对，移项的端点误差由两条跨组磁腿上盖而趋零。在缓冲内，(4) 中每份面对角差的绝对值乘 Ward 权前至多 $C a_j^2/j$，$j\asymp R+|m-M_q|$。事实上仅沿 $q$ 过键镜折叠，两个面对角的差给一枚奇端及一枚偶端，两枚磁源各接其一；即使 $i=t$，每枚磁端距局部表面的法向距离仍为 $\gtrsim R$。普通腿与一格差的上盖在同、异镜侧均有效。[两腿比较](cut-connected-response.md) · [格差界](translation-current-estimate.md) 因 $a_j\le C\delta_R/j$，只计每个二倍壳的 $O(j)$ 枚面元，有
$$
 |H_i|\le C\delta_R,\qquad
 |H_i-H_i^{(L)}|\le C R^2\delta_R/L^2,\quad L\ge CR.                 \tag{5}
$$
这里 $H_i^{(L)}$ 以 $|m+1/2-M_q|\le L$ 截断；第一个界也控制其面元绝对和。格上反演 $X\mapsto y+z-X$ 保持两个面对角各自的取向，并交换 $y,z$。甚至在截断后，合法的横截面格点上也有
$H_i^{(L)}(U)=H_i^{(L)}(2M_\perp-U)$。这是对两个横截面坐标的**同时反演**；一个坐标单独反射时可以没有此对称性。

## 两个坐标的 Hessian 界

取 $L=R^4$。在 $U$ 的两个坐标以 $M_\perp$ 为中心各取半宽 $\asymp R$ 的闭区间，端点在对应面中心网格，法向区间始终有两侧的正磁缓冲。与[整面通量的一变量插值](fixed-pair-midplane-slab.md)相比，此处还要平移一整根面元线的第二切向坐标。两个变量在同一乘积邻域中有多项式增长的解析插值，具体如下。

用法向 OS 转移 $T=e^{-H}$。在固定的参考横坐标放置截断线上的面对角差算符和，范数至多 $2(2L+2)$。$i=n$ 时每项由两个点乘子夹一步 $T$；$i=t$ 时两乘子在同一法向层。两枚外点磁态在上、下侧各有 $cR$ 层传播。移动整线的法向坐标 $v$，就将上下转移幂分别减、加同一实位移，允许 $v$ 复化而两幂实部仍 $\gtrsim R$。第二切向的平移可全部移到两个外点态，同向改变其物理位置；在矩阵元两侧用相反的解析算符 $e^{\pm i w P_t}$。在整数相对位移处恢复原格平移。$P_t$ 取第一 Brillouin 区的分支。仅在单磁态的联合谱空间用 $|P_t|\le C H$，故 $|\operatorname{Im}w|\le c_1R$ 的增长由两端各自的 $e^{-cRH}$ 吸收；法向幂的虚部保持收缩。[单磁态的谱锥](cut-transfer-cone.md) 可先在两端采用联合谱表示，由上述共同缓冲对复幂和平移作解析延拓。所得函数在两坐标等比缩放后的固定 Bernstein 椭圆乘积上由 $CR^D$ 上盖，$D$ 为固定常数；归一化只多乘 $R/[2G(y,z)]$。切向与法向的半格中心偏移均可并入参考位置。

令 $N=\lceil C_0\log(2+R)\rceil$。两个变量的 Chebyshev 级数分别截到 $N$，椭圆 Cauchy 估计使缩放方形上的一致误差不超过 $R^{-10}$。将多项式按上述同时反演取偶，保持所有格点上的这一误差。网格上 (5) 给 $C\delta_R+R^{-10}$ 的界。每个方向的 Markov 不等式给相邻网距内至多 $CN^2/R$ 倍全方形上确界的变动，所以多项式在整方形也由 $C\delta_R$ 上盖。在内部固定比例子方形，分别对两坐标使用三角多项式 Bernstein 导数界；纯、混合二阶导数在原格坐标均至多 $C\delta_R N^2/R^2$。同时反演使两个一阶导数在 $M_\perp$ 都严格为零。故对 $u\pm i/2$ 作差至多花 $C\delta_R N^2(1+|u-M_\perp|_\infty)/R^2$，另加两次近似误差和 (5) 的截断尾。代回 (4) 得 (1)，数横截面格点即得 (2)。两个源的第二切向坐标不需要相同。

## 原窗中确有发散的单向贡献

只取 (3) 的一个偏向角区，例如
$$
 \tfrac12 b_R\le u_t-M_t\le b_R,\qquad
 \tfrac12 b_R\le u_n-M_n\le b_R,\qquad u_n>c_R,
$$
$c_R$ 为原物理切口。这个角区的反演像不在其中。每条保留格线分为 $m>y_q$ 的右射线和其补集。两个二点分支上，存在原窗磁权有固定正下界的一批实际端点对，每一对的整个角区均在半空间内，其右射线的总读数满足
$$
 V_E(\mathrm{右射线})\ge c b_R^2\delta_R/R
       \ge c' (R\delta_R)^{1/3}/\log^2(2+R).                         \tag{6}
$$
同一角区内射线补集给反号发散，二者之和由 (2) 上盖。由于 $R\delta_R\gtrsim R^{1/3}$，右侧趋于无穷。正 Coulomb 分支上，每条有效线的右射线下界对原窗每个固定端点对成立；角区被物理切口截去时按实际线数计。

为证，右射线的三种原核分别下盖轴键协方差的正望远镜和。在 $x=y_q q+u$ 处取其首键，四点开关下界为
$|G(x-y)G(x+q-z)-G(x+q-y)G(x-z)|$。[射线的首键与原系数](fixed-pair-midplane-slab.md) 在该文 (6) 的端点选取中，可再将 $|y_t-z_t|$ 限于任意给定、充分小的 $c_2R$。实际原磁权仍有固定正下界；轴向良好位移的选择只用 $w_n=y_n-z_n$。在这些端点对上 $M_n>c_R+c_3R$。$|u_t-z_t|\le c_2R/2+b_R$，$u_n-z_n=w_n/2+O(b_R+1)$。取 $c_2$ 足够小，[同一轴向磁落差及混合二阶差](fixed-pair-midplane-slab.md)便给整个角区的 $G(x-z)-G(x+q-z)\ge c a_R/R$。在 $x_q=y_q$，近腿的一步差只有 $O(a_R/R^2)$，普通两腿均为 $\asymp a_R$。故首键至少为 $c a_R^2/R$，乘逐对 Ward 权为 $c'a_R$。角区有 $\asymp b_R^2$ 条线，这给出 (6)。在正 Coulomb 分支，缓冲区内远腿的轴向导数有固定符号及同阶下界，免去良好轴向位移的筛选。各实际端点对的右射线均非负，因而合回全磁窗也保留 (6) 的下界。原完整半空间在删去这些格线后，仍须由其余锚点达到与固定接触的阶一匹配。
