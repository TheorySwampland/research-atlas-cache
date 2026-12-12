# 无迹应力的两个伸缩系数均为负三加迹误差

Lacia，`ising-trace`。取[伸缩通量 (1)–(8)](dilation.md)全部候选前提，另用[原格多磁 Ward (7)](background.md)、[旋转 (1)–(7)](rotate.md)和[纵横比 (4)–(7)](log.md)。记 $h_j$ 为伸缩稿的指数加权和，$\rho>0$ 可取充分小。以下是条件性格点估计，未假定 C。

## 结论

对充分大的 $j$，
$$
       \boxed{\quad
       |\lambda_{D,j}+3|+|\lambda_{F,j}+3|\le C h_j .
       \quad}                                                       \tag{1}
$$
特别对任意真无迹分量 $B_{ab}$ 和 $B_{cd}$，在 $r\asymp 2^j$，$n$ 为任意单位方向，
$$
 \begin{aligned}
 \left|\partial_{\log r}\left\{r^6 E[B_{ab}(0)B_{cd}(rn)]\right\}\right|
          &\le C h_j,\\
 \left|\partial_{\log r}^2\log E[\sigma_0\sigma_{rn}]\right|
          &\le C h_j .
 \end{aligned}                                                       \tag{2}
$$
位置非整数用[求和稿](sum.md)的局部光滑插值。第一式中的真无迹分量取[单位稿 (1)](unit.md)，没有给任意六个磁单端仿射读数同样结论。系数 $-3$ 将由两枚磁点上的**平移** Ward 定出，伸缩带来的一阶接触已在前稿单独保留。

## 三点伸缩

以大实数 $R$ 为尺度。将位置核作局部光滑插值，简写
$$
 \begin{aligned}
       q(R)&=E\sigma_0\sigma_{R e_1},&
       K_R(y,z)&= E[\sigma_{Ry}\sigma_{Rz}]/q(R),\\
       M_{ab,R}(x;y,z)&=
             R^3 E[B_{ab}(Rx)\sigma_{Ry}\sigma_{Rz}]/q(R).
 \end{aligned}
$$
在各自的固定分离紧集上，函数及任意预定有限阶位置导数一致有界。证明即[伸缩稿 (8)](dilation.md)第一步对各标记分别作差，再各取互离小壳。插值用足够高的固定阶。格点共同位置伸缩对应的中心差与插值一阶导数相差 $O(1/R)$ 乘各自单位，移动有界格距也是此量级。于是[伸缩稿 (2)](dilation.md)分别应用到分子、分母，给
$$
 \begin{aligned}
        Rq'(R)/q(R)&=2\lambda_{\sigma,j}+O(h_j),\\
        \partial_{\log R}K_R&=O(h_j),\\
        \partial_{\log R}M_{ab,R}
                     &=(3+\lambda_{Z,j}) M_{ab,R}+O(h_j).
 \end{aligned}                                                       \tag{3}
$$
最后一行 $a=b$ 时 $Z=D$，否则 $Z=F$。在 $2^j\le R\le2^{j+1}$ 可用同一 $j$，端点按前稿的相邻档差。没有给 $M$ 的位置导数作额外小量假设。

## 两个线性约束

取两枚支撑互离的光滑磁窗 $f,g$，及紧支光滑速度 $v$，$\operatorname{div}v=0$，在两窗邻域分别等于常数 $a,b$。写
$$
 \begin{aligned}
       I_D(R)&=\int f(y)g(z)
             \sum_i \partial_i v_i(x) M_{ii,R}(x;y,z)\,dx\,dy\,dz,\\
       I_F(R)&=\int f(y)g(z)
             \sum_{i\ne l}\partial_i v_l(x) M_{il,R}(x;y,z)\,dx\,dy\,dz,\\
       J(R)&=-\int K_R(y,z)
            \big[(a\cdot\nabla f)(y)g(z)+f(y)(b\cdot\nabla g)(z)\big]
                                                               \,dy\,dz .
 \end{aligned}
$$
$I_D$ 中逐对角分量相乘才求和。由[多磁标 (7)](background.md)用裸磁点、$G=1$，再对两点积分，
$$
                       I_D(R)+I_F(R)=J(R)+O(R^{-\epsilon}).          \tag{4}
$$
应变避开二点，格和换积分的误差有严格幂。右边可直接先作格上分部再取插值。选窗支撑足够小时，任意指定常平移存在这样的 $v$，例如取局部线性向量势乘截断再取旋度。

由 (3) 沿 $[2^j,2^{j+1}]$ 积分，$J$ 改变至多 $C h_j$，而两份 $I$ 分别按各自系数伸缩。故设 $R=2^j$，
$$
       (2^{3+\lambda_{D,j}}-1) I_D(R)
       +(2^{3+\lambda_{F,j}}-1) I_F(R)=O(h_j).                     \tag{5}
$$
这是把 (4) 用在两个不同半径之后相减。没有对其中的离散余项直接求导。

每条实际磁切线上都可取得两组线性无关的 $(I_D,I_F)$。第一组取 $a\ne0,b=0$，使 $J$ 非零，由分离磁二点的一阶严格径向下降即可。第二组取 $v$ 支撑避开两点且两端常数均为零，故 $I_D+I_F=0$。说明为何可使 $I_D\ne0$。若对所有这类窗和速度 $I_D=0$，在切线上将两窗收成不同的点 $y,z$。在其补集上取 $v_i=\partial_l\psi,v_l=-\partial_i\psi$，其余为零，便有
$$
           \partial_i\partial_l(M_{ii}-M_{ll})=0
                                 \qquad (i\ne l).                   \tag{6}
$$
此处 $M$ 是切线的实际 $T^0XX$ 核。固定第三坐标避开两点的第三坐标，则整个二维面上 $M_{ii}-M_{ll}$ 是两个一元函数之和。沿任一变量趋于无穷，分离壳估计给衰减，故这份和恒零。以连续性恢复其余各面上的分离点。三组均成立将使无迹对角全为零。由所有点组的共同旋转协变，交叉分量也全为零，违反第一组。故第二组存在。只需选一次光滑测试，无须把点收缩带到 (5) 的一致常数中。

若 (1) 不成立，取比值无界的列，再取一枚实际切线。上述两组固定测试在这条列上的系数矩阵最终一致可逆，因为分离应力磁矩与磁二点均传到切线。按 (5) 解两元方程与系数有界性，即得矛盾。这证明 (1)。

## 对数位移的代价

对两枚 $B$ 用[伸缩 (2)](dilation.md)，再用 (1)，得 (2) 第一行。对两枚磁点取同一 $j$，写 $H(p)=E\sigma_0\sigma_p$。在紧环带有
$$
      (p\cdot\nabla-2\lambda_{\sigma,j})H(p)=O(g_R^2 h_j).
$$
连同一阶缩放位置导数亦然，由[伸缩 (8)](dilation.md)。因此先除 $H$ 再取对数径向导数，只对位置微分，不动 $\lambda_{\sigma,j}$，即得 (2) 第二行。各式在接缝处用相邻紧带即可。

用[纵横比稿](log.md)的 $P=-Q_1,\ Q=Q_2,\ D=Q_0-G,\ B_*=r^6 b(r)$，此处 $B_*$ 区别于固定格点模板。则在 $r\asymp 2^j$，
$$
 \begin{aligned}
    |\dot Q_0|+|\dot P|+|\dot Q|&\le C h_j,\\
    |B_*|+|G|&\le C h_j^2,\\
    |D-P|+|P-Q|&\le C h_j .
 \end{aligned}                                                       \tag{7}
$$
首行对 (2) 作旋转平均，径向本征投影与半径无关。第二行先用[求和 (3)](sum.md)，向轴上最近整数只差固定格距，由 $C_{\rm tr}$ 的转移单调性以 $c_k^2$ 控制。再用[纵横比 (5) 下的积分公式](log.md) 控制 $G$；取 $2\rho<3$ 并吸收原格余幂。最后一行先将原格
$$
          D(r)=3\int_0^\infty e^{-3s}(P+G)(r e^s)\,ds
                                              +O(r^{-\epsilon})
$$
与 $P(r)$ 相减。沿前向每档 $h_k\le C2^{\rho|k-j|}h_j$，第一行给差为 $O(h_j)$。再用 $\dot P=3P-D-2Q-3G+O(r^{-\epsilon})$ 得 $P-Q$ 上盖。于是
$$
      \boxed{\qquad
       |\log R_1(n)|+|\log R_\infty(n)|\le C h_{\lfloor\log_2 n\rfloor}.
      \qquad}                                                       \tag{8}
$$
独立层这一项用 (2) 第二行和[纵横比 (6)–(7)](log.md)。

## 两边的精度相合

对充分大整数 $N>M$ 有
$$
 \boxed{\quad
      c\mathcal S(M,N)-C
          \ \le\sum_{M\le n<N}\frac1n\log\frac{R_1(n)}{R_\infty(n)}
          \ \le C\mathcal S(M,N)+C.
 \quad}                                                             \tag{9}
$$
同样成立于单独的 $\log R_1$。第一侧见[纵横比 (2)](log.md)。另一侧将该稿 (5)、(7) 的**完整端点**保留。除迹项外，各非导数余项在固定倍率带至多 $C h_j^2$，由 (7)、(8) 及 $f(x)\lesssim\log^2 x$。取 (1) 的指数权后用 Cauchy，相关档的 $h_j^2$ 之和至多
$C+C\sum_{j:\,M\le 2^j<N}c_j^2$，带外两侧仅有有界几何尾。转移单调性用每个 $2^j$ 之前的半档控制 $c_j^2$，首尾改动有界。积分到格和的余量仍可和。这证明上盖。

所以在这组候选下，**无任何固定点选择输入**就有下述等价。固定足够大的 $M$，式 (9) 中间沿某个 $N\to\infty$ 序列有上盖，当且仅当 $\mathcal S(M,\infty)<\infty$。增加[速度稿第 3 项](speed.md)的候选后，两者都等价于完整 C；且 C 成立时 (8) 给出两份对数各自的 $1/n$ 加权绝对可和性。原格上的所需上盖本身仍未取得。
