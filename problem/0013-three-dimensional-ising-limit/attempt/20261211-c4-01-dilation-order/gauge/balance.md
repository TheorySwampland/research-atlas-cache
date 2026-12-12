# 重叠磁矩的速度与轨道两端的平衡

本端 `ising-c4-01`，条件推导。使用 c4-07 [不变测度 (1)–(2)][avg] 的**强版**和[单倍率速度稿][speed]，含其全部未独立核验的前提。另用 t13t [应力与磁插入的壳表示 (1)–(4)][shell]、[有号行列式 (6)][det]、[基本混合 (1)、(3)][mix]。此页把分离磁矩的零积分推到实光滑紧支窗的任意固定阶混合矩，随后允许在不变测度总质量无穷时比较轨道两端。应用见[乘积判据](product.md)。

## 输入与结论

在全部实际方差归一切线的紧集 $\mathcal K$ 上记 $\sigma_t$ 为伸缩 $X(e^t\,\cdot)$ 后重取单位的流，$\mathcal F$ 为全流不动点，$\mathcal U=\mathcal K\setminus\mathcal F$。固定 $\tau>0$，设
$$
                       \operatorname{Fix}(\sigma_\tau)=\mathcal F.   \tag{P}
$$
取一对固定非负非零、光滑紧支、支撑有正距的参考窗 $u_0,v_0$。记
$$
  C_0(X)=E_X X(u_0)X(v_0),\qquad
  M_{\mathbf f}(X)= C_0(X)^{-n/2} E_X\prod_{i=1}^n X(f_i).
$$
令 $\mu$ 为 $\mathcal U$ 上的伸缩不变正 Radon 测度，对每组**两两分离**的测试有
$$
      \int |\dot M_{\mathbf f}|\,d\mu<\infty,\qquad
      \int \dot M_{\mathbf f}\,d\mu=0,\qquad
      \dot M_{\mathbf f}(X)=\left.\partial_t M_{\mathbf f}(\sigma_tX)\right|_{t=0}.
                                                                    \tag{1}
$$
假设 (P)，则对任意实光滑紧支窗列 $\mathbf f$，支撑容许任意重叠，仍有 (1)。特别地对 $T=\sigma_\tau$，
$$
     \int |M_{\mathbf f}(TX)-M_{\mathbf f}(X)|\,d\mu(X)<\infty,
     \qquad \int [M_{\mathbf f}(TX)-M_{\mathbf f}(X)]\,d\mu(X)=0 .  \tag{2}
$$
这里没有对两项分别积分。只使用强版测度的 (1)，下文不另用 $r<1$ 次可积性。

## 速度的可积上盖

令 $\Theta$ 是应力迹。用[单倍率稿 (2)、(7) 及末段][speed]的 $A(X)$，即单位盒内 $C^6$ 范数至多一的迹测试在四倍盒外的条件预测二范数上确界。给充分小的 $\rho>0$，有固定有限组分离窗列 $\mathcal P$ 满足
$$
 \begin{aligned}
       A(\sigma_w X)&\le C e^{\rho |w|} H(X),\\
       H(X)&=\sup_{j\in\mathbb Z} e^{-\rho |j|\tau}
                 \max_{\mathbf p\in\mathcal P}
                 |M_{\mathbf p}(T^{j+1}X)-M_{\mathbf p}(T^jX)| .
 \end{aligned}                                                       \tag{3}
$$
若原稿先得到某个指数，减小它时先保留 $A(\sigma_w X)\le C\sup_j e^{-\rho|w-j\tau|}d_j$，再用三角不等式。因 $\mathcal P$ 中每项有 (1)，沿流积分并用不变性，$\int H\,d\mu<\infty$。

下文计算时按轴距一二点为一取场单位，$g_X(s)=\sqrt{E_X X(0)X(s e_1)}$。依滑动幂，$g_X(s)\le C s^{-\beta}$ 于 $s\le1$，$g_X(s)\le C s^{-\alpha}$ 于 $s\ge1$，其中 $1/2<\alpha\le\beta<3/4$。$C_0(X)$ 在正紧区间。$n$ 取正偶数，奇数恒为零。取同一固定有界盒内互异点 $\mathbf x=(x_i)$，写
$$
 d_i=\min\left(1,\min_{j\ne i}|x_i-x_j|\right),\qquad
 d=\min_i d_i,\qquad W(\mathbf x)=\prod_i d_i^{-\beta}.
$$
以 $C_n^X$ 为分离磁矩密度。若 $\zeta$ 为[行列式 (6)][det]的余幂，取
$$
             0<\rho<\min(\zeta,2\alpha,3-3\beta).
$$
则有
$$
 \boxed{\qquad
 \left|\partial_t\left[C_0(\sigma_t X)^{-n/2}
          C_n^{\sigma_t X}(\mathbf x)\right]_{t=0}\right|
             \le C_n H(X) W(\mathbf x) d^{-\beta-\rho}.
        \qquad}                                                     \tag{4}
$$
常数允许依赖盒、参考窗及磁阶。这里 $C_0$ 与 $C_n$ 采用同一磁单位，故时间导数不要求预先微分换单位因子。

## 逐圈证明 (4)

按[单倍率稿 (4)][speed]，速度是带 $n$ 枚磁点的迹积分减去 $n C_n^X(\mathbf x)/(2 C_0(X))$ 倍的参考双窗迹积分，再乘 $C_0^{-n/2}$。两项都在所有磁点周围挖去相同半径 $\epsilon$，大半径 $N$ 处截断，用同一枚径向 $\chi$，它在单位球恒一，二倍球外恒零。对给定互异点可直接用该稿的收缩窗推导，或在分离邻域上把核与各侧的光滑窗配对后再缩窗。以下只须取 $\epsilon\downarrow0,N\uparrow\infty$ 的二幂列。

在半径可比 $r$ 的小片上，若迹测试在该尺度的 $C^6$ 范数有界，且固定倍扩大仍不碰磁腿，则用 (3) 换成邻壳上的中心化翻号偶读数 $Z$，有
$$
                    \|Z\|_1\le\|Z\|_2\le C H(X)\max(r^{-\rho},r^\rho).
                                                                    \tag{5}
$$
这里先按[壳表示][shell]放到内壳，再预测到四倍盒外。开壳条件独立使外预测的版本可取在四倍盒外的任意固定比例薄壳，平移和缩放即给 (5)。磁腿用自身小盒的壳条件均值替换，在半径 $l$ 处上确界至多 $C g_X(l)$。两种替换均在原分离配对上成立。特别地 $|C_n^X(\mathbf x)|\le C_n W(\mathbf x)$。

**近圈。** 取二幂 $r_0\asymp c d$，其中 $c$ 是足够小的绝对常数，并取小于参考窗间距的固定小倍。若参考距离很小可相应缩小 $c$。对每条磁腿的 $\epsilon\le r<r_0$ 二幂圈，使用相邻截断之差 $\chi((z-x_i)/(2r))-\chi((z-x_i)/r)$。按 (5) 分成固定多片后合回 $Z_{r,i}$。其支撑可取在距 $x_i$ 可比 $r$ 的环带，同一 $r$ 时对每条腿用相同的平移布置。把第 $i$ 腿投在更小的同心内壳，得奇读数 $Y_i$，$\|Y_i\|_\infty\le C g_X(r)$。其余腿分别投在 $c' d_j$ 小壳，乘积记为 $G$，有 $\|G\|_\infty\le C_n\prod_{j\ne i}d_j^{-\beta}$，且在距 $x_i$ 至少固定倍 $d_i$ 外。

取距 $x_i$ 为一的平移参考小概率窗磁读数 $V_i$，按[迹判据 (7)][det]，$E[Y_i V_i]\ge c_*>0$。在点腿的磨光版本用**全部腿相同的磨光半径**，对固定的 $\epsilon$ 先取充分小，最后送零。设
$$
                  a_r=\frac{E[Z_{r,i}Y_i V_i]}{E[Y_i V_i]} .
$$
它与 $i$ 及所求磁矩无关。对两枚内读数 $Z_{r,i}Y_i,Y_i$ 和两枚外读数 $G,V_i$ 用[行列式 (6)][det]，得
$$
 \begin{aligned}
  |E[Z_{r,i}Y_iG]-a_r E[Y_iG]|
      &\le C_n (r/d_i)^\zeta
                 \frac{g_X(d_i)^2}{g_X(r)^2}
                 \|Z_{r,i}\|_1\, g_X(r)^2\prod_{j\ne i} d_j^{-\beta}\\
      &\le C_n H(X) W(\mathbf x)\,r^{-\rho}(r/d_i)^\zeta d_i^{-\beta}.
 \end{aligned}                                                       \tag{6}
$$
对每条参考腿同样扣 $a_r$。主项按腿数在商微分中精确消掉，因参考项有 $n/2$ 倍的两条腿。若先用磨光腿，商中主项与点核的差先对固定 $\epsilon$ 的有限圈取磨光极限，故仍消掉。由 $\rho<\zeta$，对 (6) 求和得到 (4) 的上盖。

**中间区域。** 取固定够大 $R_0$ 包含全部点及参考支撑，令
$$
                   L_r(z)=\prod_i[1-\chi((z-x_i)/r)] .
$$
在 $r=r_0$ 这恰是 $1-\sum_i\chi((z-x_i)/r_0)$。将 $L_{r_0}$ 与 $L_{R_0}$ 的差逐二幂求和，$R_0$ 可预取二幂。每层变化支在 $\operatorname{dist}(z,\{x_i\})\asymp r$，在 $r$ 单位下有 $C_n$ 的 $C^6$ 界，分成至多 $C_n$ 片即可。若 $x_i$ 离该片中心最近，则对 $j\ne i$ 有 $|z-x_j|\ge |x_i-x_j|/2$（先在片心使用）。又 $r\ge r_0\gtrsim d$，但可能 $d_i\gg r$。此时只需将第 $i$ 腿改投半径 $c'\min(r,d_i)$，费用相对 $W$ 多至多 $C r^{-\beta}$ 于 $r\le1$。其余腿仍可各投 $c' d_j$。故每层由 $C_n H W\max(1,r^{-\rho-\beta})$ 上盖，求和得 (4) 的量。若使用额外的大盒光滑截断，固定尺度余片同样有此界。

**远圈。** $L_{R_0}$ 在大盒之外恒一，在全体点附近恒零。可将 $\chi(z/N)-1+L_{R_0}(z)$ 分为固定尺度余片和半径 $r\gtrsim R_0$ 的二幂圈。各圈将磁腿投在 $c'd_i$ 小壳，迹用 (5)。外迹中心化，内乘积翻号偶，由[偶混合 (3)][mix]上盖 $C_n H W r^{\rho-2\alpha}$，可求和。此处只用原格 (3) 按滑动幂传到切线，不用尺度律。参考两窗按相同论证付固定常数再乘 $C_n W$。这完成 (4)。

## 碰撞与极限

(4) 右边除 $H$ 后在每个有界盒内可积。确实 $d^{-\beta-\rho}\le\sum_i d_i^{-\beta-\rho}$。每点指向一枚最近邻，除去距离平局的零测集，有向环只能为互指的二点环。删去重复边后是森林。固定最近邻图，把每个 $d_j^{-\beta}$ 和唯一额外的 $d_i^{-\beta-\rho}$ 分摊到相应边，任何边的幂至多 $3\beta+\rho<3$。放松最近邻限制，逐叶积分即可。图只有有限多种。

在 $\sigma_t X$ 处用 (4) 时，$t$ 在任一紧区间可改用同一个 $C H(X)$。这是因为 (3) 首行可直接用于 $w+t$，其后证明不使用 $H$ 的其它性质。因此在任意紧支光滑窗、允许支撑重叠时，能将缩放微分传过磁坐标积分。将 $\prod_i f_i$ 在去对角配置上用有限组分离窗张量和作有界逼近，逐点几乎处处收敛。一种选法是将每枚窗乘同一细网格的光滑非负单位分割，只保留支撑两两有正距的那些指标组。乘积符号保持，上盖为 $\prod_i |f_i|$，每个固定互异构形在足够细时不再丢项。对 (4) 先积空间再积 $\mu$，用 $\int H\,d\mu<\infty$ 支配收敛，得 (1)。沿长度 $\tau$ 的轨道积分，用不变性和 Fubini 得 (2)。

## 每条轨道只计一次

假设对每个 $X\in\mathcal U$，$T^j X$ 在 $j\to\pm\infty$ 分别趋于 $X_\pm\in\mathcal F$。取连续的 $B\ge0$ 恰在 $\mathcal F$ 为零，例如[不变测度稿][avg]的迹二点，或到该紧集的距离。对每条双向 $T$ 轨道，$B$ 的正最大值在有限非空指标集取得。令 $W_0$ 为在指标零首次取得最大值的点集，即所有过去值严格更小，未来值不超过当前值。这是 Borel 集，$\mathcal U$ 为 $T^j W_0$ 的可数不交并。若 $\mu\ne0$，必有 $\mu(W_0)>0$。

对 (2) 的绝对可积函数在这个不交并上求和，故 $\mu$ 限在 $W_0$ 上时有
$$
       \boxed{\quad
         \int_{W_0} \big[M_{\mathbf f}(X_+)-M_{\mathbf f}(X_-)\big]\,d\mu(X)=0 .
       \quad}                                                      \tag{7}
$$
确实在几乎每条轨道，逐步差绝对可和，再按正负端望远镜。这个结论允许 $\mu(W_0)=\infty$，不能从不变性直接写两个无穷积分相减。

[avg]: ../../20261211-ising-c4-07-radial-comparison/orbit/average.md
[speed]: ../../20261211-ising-c4-07-radial-comparison/orbit/trace.md
[shell]: ../../20261211-conformal-locality/stress/separated.md
[det]: ../../20261211-conformal-locality/stress/trace.md
[mix]: ../../20261211-conformal-locality/field/base.md
