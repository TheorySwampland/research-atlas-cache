# 由所有固定弧得到一次反对称差上盖

接[解析图 (1)](rigidity-jet.md)与[沿弧 Ward (1)](rigidity-induction.md)。这里不要求一般有限环上的分块矩阵已经自伴。所有一参数**复**固定弧足够。保留一次关于有限个实变量的解析逼近。没有为无限维核参数求解析共轭。

## 共同的有限阶检验

设 $T$ 是所取解析分块图表，基点记作零。$U$ 是单位圆上的广义空间，已由[线性谱](rigidity-spectrum.md)知 $A|_U=1$。若 $U=0$，直接取双曲长度估计。以下 $\dim U=m>0$。写

$$
  z(x)=i x+\psi(x),\qquad
       T(z(x))-z(x)=i f(x),\qquad J=Dz,\qquad
       (DT(z)-1)J=i Df .
$$

取每个 $N\ge1$ 的有限环 $A_N=\mathbb C\{x\}/((f)+\mathfrak m^N)$。实线性构造可先于实环进行再复化，$\mathfrak m=(x_1,\ldots,x_m)$。在 $q=\bar z$ 上用[标记读出 (1)](rigidity-mark.md)，有 $\mathscr L DT(q)=B_1\mathscr L$，$B_1=B^3 C_3$，并有[两点核](rigidity-profile.md)在固定两点 $0,p$、$|p|=1$ 上的矩阵 $H$。令

$$
             G_N=(\mathscr L\bar J)^{\mathsf T}H(\mathscr L i).
$$

其常数项 $G_0$ 与 $N$ 无关且实对称正定，因为读出的常数项是[无穷远坐标](rigidity-primary.md#与分块微分的同构)，二点的常数项是同一内积。选取任一次数小于 $N$ 的多项式提升。

对任一复形式弧 $x(t)\in t\mathbb C[[t]]^m$，置 $r=\min(N,\operatorname{ord}_t f(x(t)))$，向量阶数取各分量最小值，零向量为无穷。此弧诱导 $A_N\to\mathbb C[t]/t^r$。**先在 $A_N$ 上选的数据可以直接送入该弧**。条件重抽、$R_q$、$\ell_q$ 均由固定实算子的有限阶系数得到。$L_d,M_d,C_d$ 的等式逐项保持，特别 $L_d$ 消去弧上的全部不可见读数，由[提升 (7)](rigidity-null.md)保证。$\sigma_q$ 的可和式逐系数保持，因此弧上的不可见读数由基点的同一批提升生成。分离核也在有限多个实坐标逐一取极限，故与代入交换。这样无需针对每条弧另选一枚基。

按[沿弧 Ward](rigidity-induction.md)和[二点消元](rigidity-ward.md)，到弧上有 $H=H^{\mathsf T}$、$H B_1=B_1^{\mathsf T}H$。若 $r=1$，这些式子直接由基点成立。将 $(DT(q)-1)\bar J=i\overline{Df}$ 代入，得到

$$
                  G_N\,\overline{Df}
               =(\mathscr L\bar J)^{\mathsf T}
                       H(B_1-1)(\mathscr L\bar J)
$$

在此弧上对称。故对 $\mathscr A(g)=g Df-(g Df)^{\mathsf T}$，

$$
      \operatorname{ord}_t\mathscr A(G_N)(x(t))
              \ge\min(N,\operatorname{ord}_t f(x(t))).             \tag{1}
$$

这里 $Df$ 先在原变量中求导，不是对 $t$ 微分。

## 拼成形式矩阵

次数小于 $N$、常数项为 $G_0$ 且满足所有 (1) 的矩阵是一非空有限维仿射子空间 $V_N$，因每个条件对未知系数均是线性。到较低阶的截断将 $V_N$ 送入相应的 $V_j$。固定 $j$，这些像是递减的非空仿射子空间，故最终相等，记最后的像为 $W_j$。$W_{j+1}\to W_j$ 满射，取一个在两层都已稳定的 $N$ 即得。逐层选择相容截断，得到形式矩阵 $\widehat G$，常数项为 $G_0$。对每个项 $h$ 属于 $\mathscr A(\widehat G)$，有

$$
                   \operatorname{ord}_t h(x(t))
                          \ge\operatorname{ord}_t f(x(t))
                                  \quad\text{对所有复形式弧}.       \tag{2}
$$

这个论证只在**矩阵未知量**上用线性条件，并不要求两份不同阶数的标记构造本身相容。

## 弧判据

在 $\mathcal O=\mathbb C[[x_1,\ldots,x_m]]$ 内，(2) 给出某个 $l\ge1$ 和形式系数 $a_{j,\alpha}$，使

$$
               h^l+\sum_{j=1}^l
                      \sum_{|\alpha|=j}a_{j,\alpha} f^\alpha h^{l-j}=0 .
                                                                    \tag{3}
$$

给出证明以说明为何使用复弧。$h=0$ 时已得。否则在 $\mathcal O$ 的分式域中取有限型代数 $D=\mathcal O[f_1/h,\ldots,f_m/h]$，令 $I=(f_i/h)D$。若 $I=D$，把一表示为该理想组合、乘 $h$ 的足够高次幂即得 (3)。若 $I$ 真，则 $D/I$ 是 $\mathcal O$ 的非零商，故 $\mathfrak p=I+\mathfrak m D$ 是极大理想，剩余域为 $\mathbb C$。$h\in\mathfrak p$，因为 $h(0)=0$。

在 Noether 局部整环 $D_{\mathfrak p}$ 中取一个不含 $h$ 的极大于此性质的素理想，取商为 $D'$。它维数为一。否则可在极大理想中选一元素，避开 $h$ 上方有限个极小素理想。由[主理想定理](https://stacks.math.columbia.edu/tag/00KD)它上方任一极小素理想高度一，若含 $h$ 就只能是刚才避开的那些，矛盾。因而有更大的仍不含 $h$ 的素理想。这里也用了 $h$ 非零且为非单位，排除零维。

$D'/hD'$ 是零维 Noether 局部环，故是有限维 $\mathbb C$ 向量空间。取 $h$ 进完备化 $\widehat D'$，逐次按这有限组基的提升展开，知它是 $\mathbb C[[h]]$ 的有限模。由[Krull 交定理](https://stacks.math.columbia.edu/tag/00IP)，$D'$ 注入其完备化，故 $h$ 非幂零，$\mathbb C[[h]]$ 也注入。反演 $h$ 后取一极大理想的商，得到 $\mathbb C((h))$ 的有限域扩张。由[形式 Newton–Puiseux 定理](https://www.csd.uwo.ca/~mmorenom/Publications/Polynomials_over_power_series_and_their_applications_tutorial.PDF#page=35)可将它放入某个 $\mathbb C((t))$，$h=t^a$，$a\ge1$。有限扩张可取有限个生成元，因而分母可同时清掉。$\widehat D'$ 的像对 $\mathbb C[[h]]$ 整，故没有负 $t$ 次幂，直接比较首项即可。$D'$ 极大理想中的元素都有某个正幂落在 $(h)$ 内，故像在 $(t)$ 中。于是 $\mathcal O\to D'\to\mathbb C[[t]]$ 是一条中心为零的弧。所有 $f_i/h$ 都进 $(t)$，而 $h\ne0$ 在弧上仍成立，违反 (2)。这就证明 (3)。

## 回到解析上盖

对反对称矩阵的每个项各取一份 (3)，把 $h$ 写作 $\mathscr A(g)$ 该项，未知量为矩阵 $g$ 和有限多个系数 $a_{j,\alpha}$。这是有限组解析方程，已有形式解。由[解析 Artin 逼近，Rond 定理 1.2](https://arxiv.org/pdf/1506.04717#page=4)，有保持常数项的收敛复级数解。缩小实球，各 $a_{j,\alpha}$ 有界，因此 $|h(x)|\le C|f(x)|$。在 $f=0$ 时直接由 (3) 得到，其它点可除以 $|h|^l$ 并排除 $|f|/|h|$ 足够小的情况。

在实变量上取 $g$ 的实部为 $G$，则 $G(0)=G_0$，而 $Df$ 是实矩阵，故

$$
             \boxed{\ |G Df-(G Df)^{\mathsf T}|\le C|f|.\ }           \tag{4}
$$

由[反对称差 (1)–(8)](rigidity-curl.md)及[端点求和](rigidity.md)得到局部无漂移。**这是从所列候选格点、解析分块、基点场论输入到长度上盖的条件性纸面推导**。没有验证所有输入，也没有将有限环构造、弧归纳或上述解析几何步骤当作 Lean 已证。
