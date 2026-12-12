# 固定有限距离的原格协方差比

Lacia，ising-09。用[有限表稿](table.md)及其候选输入，另用[远端读数 (2)–(3)][charge]和[滑动幂 (1)][local]。本页将远端换成固定有限倍距的另一枚同形窗。读数都在题面原格无限体积自由态上定义。**仍未证所需单侧符号。**

## 原格上只检验有限张图样

取[有限表](table.md#有限表)的 $p,I,m$。对正整数 $R$ 令
$$
  S_R(f)=\sum_{x\in\mathbb Z^3}\sigma_x
                   \int_{(x+[0,1)^3)/R}f,\qquad
  P_R=S_R(p),\quad v_R=(E_0 P_R^2)^{1/2},\quad W_{i,R}=S_R(w_i).
$$
令 $L$ 为充分大且固定的整数，使 $q=\tau_{Le_1}p$ 和全部其它窗分离，记 $B_R=S_R(q)$。在零场律上以 $\exp(s W_{i,R}/v_R)$ 归一倾斜，写
$$
 \begin{aligned}
   F_i(R,s)&=\frac{\operatorname{Cov}_{s W_{i,R}/v_R}(P_R,B_R)}
                           {E_0[P_R B_R]},\\
   A_{ij}(R)&=[s^{2j}] F_i(R,s)
     =\frac{\kappa_0(P_R,B_R,\underbrace{W_{i,R},\ldots,W_{i,R}}_{2j})}
                 {(2j)!\,E_0[P_R B_R]\,v_R^{2j}},\\
   D_i(R,s)&=F_i(k_iR,s)-F_i(R,s),\qquad
   D_{ij}(R)=A_{ij}(k_iR)-A_{ij}(R).
 \end{aligned}                                                      \tag{1}
$$
$\kappa_0$ 表零场联合累积量，公式由带两个探针源的对数配分求导得到。常数项为一，翻号使奇次项为零。各式的分母均正。$k_i R$ 处的倾斜必须使用 $v_{k_i R}$，两个格宽的场各自取方差一。

有一个有限 $L_0$，对每个先固定的整数 $L\ge L_0$，若 C 失败，则存在固定的 $i\in I,\ 1\le j\le m,\ c>0,\ s_0\in(0,1]$ 及两列整数 $R^\pm_n\to\infty$，使
$$
 \boxed{\begin{aligned}
  &\lim_n D_{hl}(R^\pm_n)=0
                       &&(h\in I,\ 1\le l<j),\\
  &\pm\lim_n D_{ij}(R^\pm_n)\ge 2c,\\
  &\pm\lim_n D_i(R^\pm_n,s)\ge c s^{2j}\ge c s^{2m}
                       &&(0<s\le s_0).
 \end{aligned}}                                                     \tag{2}
$$
所选行、阶、见证列和常数均可依赖 $L$。两列不随 $s$ 改变。也可让 $R^\pm_n$ 都为全部有理位置的公共分母的整数倍。若 C 成立，则 (1) 中各差趋零，包括任意固定实剂量的差。

## 先固定远窗，再找两列

在实际切线 $X$ 上写
$$
  f_i^L(X,s)=
        \frac{\operatorname{Cov}_{sX(w_i)}(X(p),X(q))}
                          {E[X(p)X(q)]},\qquad
  a_{ij}^L(X)=[s^{2j}] f_i^L(X,s).
$$
沿 $S_R/v_R\to X$，原格的 $F_i(R,s)$ 和 $A_{ij}(R)$ 分别趋于 $f_i^L(X,s)$ 和 $a_{ij}^L(X)$。固定 $L$ 时分母除以 $v_R^2$ 有正下界。普通混合矩及指数倾斜的传递由固定光滑窗的 Wick 上盖、紧性和指数矩一致可积得到。同样得到各 $a_{ij}^L$ 在 $\mathcal K$ 上连续。格胞积分与常见的格胞中心采样相差 $O(R^{-1})$ 的归一均方根误差，由光滑窗差和二点行和得到。沿相同列在 $k_i R$ 处取得 $T_{k_i}X$，将实现列圆整到固定整数的倍数不改变极限。

另有 $\epsilon>0$ 和 $r\in(0,1]$ 使
$$
 \sup_{X\in\mathcal K,\ i\in I,\ |s|\le r}
      |f_i^L(X,s)-b_X(s w_i)[p]|\le C L^{-\epsilon},\qquad
 \sup_{X\in\mathcal K,\ i\in I,\ 1\le j\le m}|a_{ij}^L(X)-a_{ij}(X)|\le C_m L^{-\epsilon}.
                                                                    \tag{3}
$$
第一式取复盘，第二式取正阶。为核对一致性，记 $\ell$ 为原格的远端磁泛函。令
$$
   H=sW_{i,R}/v_R,\quad Z=E_0e^H,\quad
   V=(P_R-E_0[P_R e^H]/Z)e^H/Z.
$$
因表有限，$W_{i,R}/v_R$ 有统一高斯型矩上盖。可取 $r$ 使 $|Z|\ge1/2$，且 $E_0|V|\le C v_R$，后者用 Cauchy 不等式。$V,P_R$ 都在原点附近固定倍 $R$ 的盒内。以 $g_R=\sqrt{G(0,Re_1)}$ 记零场二点的根，$v_R\asymp g_R$。对 $B_R$ 中每个站 $y$ 用[远端读数 (2)][charge]，实虚部分开，得
$$
 \frac{E_0[V\sigma_y]}{G(0,y)}
      =\ell(V)+O(L^{-\epsilon}),\qquad
 \frac{E_0[P_R\sigma_y]}{G(0,y)}
      =1+O(L^{-\epsilon}).
$$
$\ell(P_R)=1$ 用窗质量，$|\ell(V)|\le C$ 用同稿局部一次界。按 $B_R$ 的非负权相加再取商即有 $F_i(R,s)=\ell(V)+O(L^{-\epsilon})$。[远端传递 (3)][charge]对归一变量 $V/v_R$ 给 $\ell(V)\to b_X(s w_i)[p]$，这是对磁荷沿 $p$ 求导的中心化式。固定复盘也可先在零点逐阶求导，统一指数矩给解析传递。这样得到 (3)，系数用 Cauchy 公式。

取 $L_0$ 使 $C_m L_0^{-\epsilon}<\delta/4$，其中 $\delta$ 是[无符号选表 (4)](table.md#无符号选表)的余量。补集为空时已得 C。对每个固定 $L\ge L_0$，上述 $a_{ij}^L$ 仍检出全部非固定轨道。对这些**有限距离的系数本身**应用[独立取向 (5)](table.md#逐行逐阶独立取向)，得到该 $L$ 的 (1) 型首阶双侧差，取两枚切线的原格实现列即得本页 (2)。这里先固定 $L$，再得到恰为零的低阶极限差。若先从无穷远得到见证后再用 (3) 替换，残留的低阶误差可能大于 $s^{2j}$。

为量化剂量选择，设 $M$ 上盖所有 $f_i^L$ 在 $|s|\le r$ 上的绝对值，由上述证明可取有限值。$0<s\le r/2$ 时两场差在第 $2j$ 阶以后的余项至多 $4M r^{-2m-2}s^{2j+2}$。故 (2) 可用
$$
          s_0=\min\left(r/2,\sqrt{c r^{2m+2}/(4M)}\right).
$$
这是对两枚极限切线的计算。未声称两列原格在固定 $n$ 时对 $s\downarrow0$ 仍有相同的首项符号。

## 真正需要的符号与误差

对一列实数 $x=(x_R)$ 记
$$
           J(x)=\max\{0,\min(\limsup_R x_R,-\liminf_R x_R)\}.
$$
先固定上述 $L$。两种检验各自足够。相应统计量为
$$
   \Gamma_0=\max_{i\in I,\ 1\le j\le m}J(D_{ij}),\qquad
   \Gamma_s=\max_{i\in I}J(D_i(\cdot,s)).
$$
C 成立时两者为零。C 失败时 $\Gamma_0\ge2c$ 且对任一固定 $0<s\le s_0$ 有 $\Gamma_s\ge c s^{2m}$。这给出以下原模型目标。

* 零场版只须对每个所选 $(i,j)$ 证明 $\limsup_R D_{ij}(R)\le0$ 或 $\liminf_R D_{ij}(R)\ge0$。方向可逐项独立选取。只涉及最高 $2m+2$ 阶的有限组原格矩。
* 正场版只须对表中每行在同一枚足够小的固定正剂量证明 $\limsup_R D_i(R,s)\le0$ 或 $\liminf_R D_i(R,s)\ge0$。方向也可逐行独立选取。若未预先得到剂量门槛，沿任意趋零的正剂量列在每个剂量先做格宽极限亦足够。

二者都不另要求对全部切线、平移、场形、辅助时间或另一个远窗距离的符号检验。所需的符号来自**同一行在两个格宽、分别按真实方差换单位后的差**。单个格宽上的 GHS 符号或固定原剂量的几何拉开并不给出该符号。

以正场版为例，若原格 $F_i(R,s)$ 的近似值在表内每行满足误差绝对值的上极限至多 $\eta$，则统计量误差至多 $2\eta$。取 $\eta\le c s^{2m}/8$，C 成立时近似统计量至多 $c s^{2m}/4$，失败时至少 $3c s^{2m}/4$。等价地，若每行都能选一个方向使有向近似差的上极限至多 $c s^{2m}/2$，便足够。零场版以 $2c$ 代 $c s^{2m}$ 同理。若分别近似正场比值的分子、分母，两者误差均不超过真实零场分母的 $\lambda<1$ 倍，则 $0\le F_i\le1$ 给单次误差至多 $2\lambda/(1-\lambda)$。这些容限按真实读数给出，$c,L_0$ 的数值未知。有限性针对图样表，格宽仍须趋于无穷。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[local]: ../../20261211-tangent-uniqueness/transport/local.md
